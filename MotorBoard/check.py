"""Check the unbuilt Motor Lab R0 study. Add --cad for KiCad 10 ERC, DRC and XML.

The basic check reads the supplied flat schematic and the PCB pad assignments.
Only KiCad checks copper connectivity. No check authorizes fabrication or motion.
"""
import argparse
import csv
from decimal import Decimal
import json
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
import xml.etree.ElementTree as ET

HERE = Path(__file__).resolve().parent
DRIVER = HERE / "Driver"

# An independent expectation, in pin-number order. Never regenerate this from
# the files under test. ENABLE and SLEEP_N must remain separate across J4.
CONTRACT = {
    "J1": "VM GND",
    "J2": "M1 M2",
    "J3": "ENC_A ENC_B 3V3 FAULT_N GND ENABLE HELD START PWM",
    "J4": "SLEEP_N ENABLE HELD GND START",
    "J5": "GND 3V3 ENC_B ENC_A",
    "U1": "SLEEP_N M1 SHUNT M2 NC SENSE_B NC FAULT_N GND GND VCP VM GND VINT GND PWM",
    "R1": "SLEEP_N GND", "R2": "3V3 FAULT_N", "R3": "PWM GND",
    "R4": "SHUNT GND", "R5": "SENSE_B GND",
    "C1": "VM GND", "C2": "VCP VM", "C3": "VINT GND", "C4": "VM GND",
    "TP1": "SHUNT", "TP2": "GND", "TP3": "SLEEP_N", "TP4": "PWM", "TP5": "FAULT_N",
}
EXPECTED = {(ref, str(i)): net for ref, nets in CONTRACT.items()
            for i, net in enumerate(nets.split(), 1)}
VALUES = {
    "U1": "DRV8833PWR", "R1": "10k", "R2": "10k", "R3": "10k",
    "R4": "0R2 / 1%", "R5": "0R2 / 1%", "C1": "22u / 16V",
    "C2": "10n / 25V", "C3": "2u2 / 10V", "C4": "47u / 16V",
}


def require(ok, message):
    if not ok:
        raise ValueError(message)


def unique(table, key, value):
    require(key not in table, f"Repeated entry {key}")
    table[key] = value


def compare(label, parts, pins):
    require(set(parts) == set(CONTRACT), f"{label} component mismatch {set(parts) ^ set(CONTRACT)}")
    for ref, value in VALUES.items():
        require(parts[ref][0] == value, f"{label} {ref} expected {value}")
    require(parts["U1"][1] == "Package_SO:TSSOP-16_4.4x5mm_P0.65mm", f"{label} U1 package")
    for pin, expected in EXPECTED.items():
        actual = pins.get(pin)
        require(actual == expected, f"{label} {pin[0]}.{pin[1]} expected {expected}, got {actual}")
    require(len(pins) == len(EXPECTED), f"{label} extra pins {pins.keys() - EXPECTED.keys()}")


def sexpr(path, kind):
    """Read the quoted strings and lists used by these two R0 drawings."""
    stack = [[]]
    for word in re.findall(r'"(?:\\.|[^"\\])*"|[()]|[^\s()"]+', path.read_text(encoding="utf-8")):
        if word == "(":
            stack.append([])
        elif word == ")":
            require(len(stack) >= 2, f"Extra parenthesis in {path.name}")
            item = stack.pop()
            stack[-1].append(item)
        else:
            stack[-1].append(word[1:-1] if word.startswith('"') else word)
    require(len(stack) == 1 and len(stack[0]) == 1 and stack[0][0][0] == kind, path.name)
    return stack[0][0]


def children(node, kind):
    return [x for x in node if isinstance(x, list) and x and x[0] == kind]


def one(node, kind):
    matches = children(node, kind)
    require(len(matches) == 1, f"Expected one {kind} in {node[0]}")
    return matches[0]


def props(node):
    return {p[1]: p[2] for p in children(node, "property")}


def board():
    pcb = sexpr(DRIVER / "Driver.kicad_pcb", "kicad_pcb")
    parts, pins = {}, {}
    for footprint in children(pcb, "footprint"):
        p = props(footprint)
        ref = p["Reference"]
        unique(parts, ref, (p["Value"], footprint[1]))
        for pad in children(footprint, "pad"):
            net = one(pad, "net")[-1]
            if net.startswith("unconnected-"):
                require(net.endswith(f"-Pad{pad[1]})"), f"Wrong open pad {ref}.{pad[1]}")
                net = "NC"
            unique(pins, (ref, pad[1]), net.removeprefix("/"))
    compare("PCB", parts, pins)
    require(children(pcb, "segment") and children(pcb, "zone"), "Missing tracks or copper zone")
    return parts


def xy(item):
    return Decimal(item[1]), Decimal(item[2])


def schematic():
    """R0 uses unrotated symbols and one labeled wire per connected pin."""
    sch = sexpr(DRIVER / "Driver.kicad_sch", "kicad_sch")
    lib = {s[1]: s for s in children(one(sch, "lib_symbols"), "symbol")}
    labels, endpoints, parts, pins = {}, {}, {}, {}
    for label in children(sch, "label"):
        unique(labels, xy(one(label, "at")), label[1])
    for wire in children(sch, "wire"):
        a, b = map(xy, children(one(wire, "pts"), "xy"))
        if a in labels:
            a, b = b, a
        require(b in labels, f"Expected a labeled R0 wire at {a}")
        unique(endpoints, a, labels.pop(b))
    require(not labels, "Unpaired schematic labels")
    for nc in children(sch, "no_connect"):
        unique(endpoints, xy(one(nc, "at")), "NC")
    for symbol in children(sch, "symbol"):
        p = props(symbol)
        ref = p["Reference"]
        if not ref.startswith("#"):
            unique(parts, ref, (p["Value"], p["Footprint"]))
        origin = one(symbol, "at")
        require(Decimal(origin[3]) == 0 and not children(symbol, "mirror"), f"Unexpected pose {ref}")
        x, y = xy(origin)
        for unit in children(lib[one(symbol, "lib_id")[1]], "symbol"):
            for pin in children(unit, "pin"):
                dx, dy = xy(one(pin, "at"))
                pos = x + dx, y - dy
                require(pos in endpoints, f"Missing wire or no-connect on {ref} at {pos}")
                net = endpoints.pop(pos)
                if not ref.startswith("#"):
                    unique(pins, (ref, one(pin, "number")[1]), net)
    require(not endpoints, "Unpaired schematic endpoints")
    compare("Schematic", parts, pins)
    return parts


def exported(path):
    """Require the actual XML netlist to match the contract, including both open outputs."""
    xml = ET.parse(path)
    parts, pins, names = {}, {}, set()
    for part in xml.findall("components/comp"):
        unique(parts, part.attrib["ref"], (part.findtext("value"), part.findtext("footprint")))
    for net in xml.findall("nets/net"):
        name = net.attrib["name"]
        nodes = net.findall("node")
        require(nodes and name not in names, f"Empty or duplicate exported net {name}")
        names.add(name)
        for node in nodes:
            key = node.attrib["ref"], node.attrib["pin"]
            if name.startswith("unconnected-"):
                require(len(nodes) == 1 and "no_connect" in node.attrib["pintype"],
                        f"Expected one explicitly unconnected pin on {name}")
                unique(pins, key, "NC")
            else:
                require(name.startswith("/") and len(nodes) >= 2, f"Unexpected net {name}")
                unique(pins, key, name[1:])
    compare("KiCad XML", parts, pins)
    return parts


def ledger():
    result = {}
    with (DRIVER / "Parts.csv").open(encoding="utf-8", newline="") as source:
        for row in csv.DictReader(source):
            ref = row["ref"]
            process = ("COPPER" if ref.startswith("TP") else
                       "HAND" if ref.startswith("J") else "SMT")
            require(row["process"] == process, f"Check assembly process for {ref}")
            require(row["qty"] == ("0" if process == "COPPER" else "1"),
                    f"Check purchasing quantity for {ref}")
            unique(result, ref, process)
    require(set(result) == set(CONTRACT), "Design ledger reference mismatch")
    return {ref for ref in result if result[ref] == "SMT"}


def review_exports(work, run):
    # These temporary local plots are for review only. The raw schematic bill
    # includes pads and hand placements. It is deliberately not a vendor order.
    run("sch", "export", "bom", "-o", "raw.csv", "Driver.kicad_sch")
    run("pcb", "export", "pos", "--format", "csv", "--units", "mm",
        "--side", "front", "--smd-only", "-o", "front.csv", "Driver.kicad_pcb")
    with (work / "raw.csv").open(encoding="utf-8-sig", newline="") as f:
        raw = {}
        for row in csv.DictReader(f):
            require(row["Qty"] == "1" and not row["DNP"], "Unexpected grouped or omitted item")
            unique(raw, row["Refs"], row)
    require(set(raw) == set(CONTRACT), "Raw BOM mismatch")
    placements = {}
    with (work / "front.csv").open(encoding="utf-8-sig", newline="") as f:
        for row in csv.DictReader(f):
            ref = row["Ref"]
            unique(placements, ref, row)
            require(ref in raw and raw[ref]["Value"] == row["Val"] and
                    raw[ref]["Footprint"].split(":")[-1] == row["Package"],
                    f"Part disagreement for {ref}")
            require(row["Side"] == "top", f"Unexpected face for {ref}")
            require(100 < Decimal(row["PosX"]) < 164 and -108 < Decimal(row["PosY"]) < -60,
                    f"Center outside R0 outline for {ref}")
    require(set(placements) == ledger(), "Assembly placement list mismatch")
    run("pcb", "export", "gerbers", "--layers",
        "F.Cu,B.Cu,F.Mask,B.Mask,F.Paste,F.Silkscreen,B.Silkscreen,Edge.Cuts",
        "-o", "plots/", "Driver.kicad_pcb")
    run("pcb", "export", "drill", "-o", "plots/", "Driver.kicad_pcb")
    plots = list((work / "plots").glob("*"))
    require({p.suffix for p in plots if p.stat().st_size > 0} >=
            {".gtl", ".gbl", ".gts", ".gbs", ".gtp", ".gto", ".gbo", ".gm1", ".drl"},
            "Missing R0 plot or drill data")
    print("R0 / 20 design records, 10 top placements, eight plot layers and drill export.")
    print("Temporary files only. Check orientation and inspect the plots independently.")



def cad(parts):
    cli = shutil.which("kicad-cli")
    require(cli, "Add KiCad 10 with its symbol and footprint libraries to PATH for --cad")
    with tempfile.TemporaryDirectory(prefix="motor-r0-") as tmp:
        work = Path(tmp)
        for suffix in ("pro", "pcb", "sch"):
            shutil.copyfile(DRIVER / f"Driver.kicad_{suffix}", work / f"Driver.kicad_{suffix}")

        def run(*args):
            subprocess.run([cli, *args], cwd=work, check=True, timeout=180)

        flags = ["--format", "json", "--severity-all", "--exit-code-violations"]
        run("sch", "erc", *flags, "-o", "erc.json", "Driver.kicad_sch")
        run("pcb", "drc", "--refill-zones", "--schematic-parity", *flags,
            "-o", "drc.json", "Driver.kicad_pcb")
        erc, drc = [json.loads((work / name).read_text(encoding="utf-8"))
                    for name in ("erc.json", "drc.json")]
        for report in (erc, drc):
            require({"warning", "error"} <= set(report["included_severities"]), "Missing severities")
        require(erc["sheets"] and all(s["violations"] == [] for s in erc["sheets"]), "ERC findings")
        for key in ("violations", "unconnected_items", "schematic_parity"):
            require(drc[key] == [], f"DRC reported {key}")
        run("sch", "export", "netlist", "--format", "kicadxml", "-o", "nets.xml", "Driver.kicad_sch")
        require(exported(work / "nets.xml") == parts, "XML values or footprints differ")
        review_exports(work, run)
        print(f"KiCad {drc['kicad_version']} / ERC, DRC, connectivity, parity and fresh XML passed.")


def check(with_cad=False):
    for name in ("Bench.md", "Release/README.md", "Fit/fit.md", "Fit/fit.scad"):
        require((HERE / name).read_text(encoding="utf-8").strip(), f"Missing content in {name}")
    pdf = (DRIVER / "Circuit.pdf").read_bytes()
    require(pdf.startswith(b"%PDF-") and b"%%EOF" in pdf[-1024:], "Incomplete circuit PDF")
    project = json.loads((DRIVER / "Driver.kicad_pro").read_text(encoding="utf-8"))
    require(not project["board"]["design_settings"]["drc_exclusions"], "Review DRC exclusions")
    ledger()
    parts = board()
    require(schematic() == parts, "Values or footprints disagree between drawings")
    for script, options in [("Release/audit.py", ["--self-test"]), ("Fit/fit_checks.py", [])]:
        subprocess.run([sys.executable, "-B", str(HERE / script), *options], check=True)
    print(f"Motor Lab R0 / {len(parts)} positions and {len(EXPECTED)} pins match the study contract.")
    if with_cad:
        cad(parts)
    else:
        print("KiCad checks skipped. Add --cad for electrical and copper checks.")
    print("Unbuilt study only. No physical tests or release approval.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cad", action="store_true", help="check a temporary copy using KiCad 10")
    try:
        check(parser.parse_args().cad)
    except (ValueError, KeyError, IndexError, OSError, ET.ParseError, subprocess.SubprocessError) as exc:
        parser.exit(1, f"HOLD / {exc}\n")
