from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import base64,hashlib,re,io,os,sys,subprocess,fitz
from PIL import Image, ImageDraw
decks=[p for p in sorted(Path('.').glob('Chapter*/*.tex')) if '{beamer}' in p.read_text()]
assert len(decks)==23
def build(p):
    pdf=p.with_suffix(".pdf")
    orig=fitz.open(pdf)
    pages=len(orig)
    orig.close()
    if int(p.parent.name[-2:]) in (2,3,5,8,10,14,16,20):
        for run in range(2):
            r=subprocess.run(['xelatex','-no-shell-escape','-interaction=nonstopmode','-file-line-error','-halt-on-error',p.name],cwd=p.parent,capture_output=True,timeout=100)
            if r.returncode:
                print("FAILED",p,r.stdout.decode(errors='replace')[-1300:])
                return False
        for l in p.with_suffix('.log').read_text(errors='replace').splitlines():
            if re.search(r"Overfull|Missing character|undefined references|destination with the same",l):
                print("REVIEW",p,l)
    doc=fitz.open(pdf)
    if len(doc)!=pages:
        print('PAGE COUNT',p,len(doc),pages)
        return False
    doc.close()
    return True
if 'build' in sys.argv:
    with ThreadPoolExecutor(max_workers=3) as ex:
        ok=list(ex.map(build,decks))
    assert all(ok),ok
    subprocess.run([sys.executable,"tools/check_course.py"],check=True)
pictures=[]
hashes={}
total=0
for p in decks:
    doc=fitz.open(p.with_suffix('.pdf'))
    total+=len(doc)
    sources=re.findall(r'\{([^{}:]+\.(?:jpg|png))\}',re.sub(r'\\href\{[^}]+\}','',p.read_text()))
    sources=[s for s in sources if (p.parent/s).is_file()]
    names=[]
    for ix,page in enumerate(doc):
        images=page.get_image_info(hashes=True)
        if not images: continue
        assert len(images)==1,(p,ix,len(images))
        key=images[0]["digest"].hex()
        if key in hashes:print("REPEAT",hashes[key],p,ix+1)
        hashes[key]=(p.name,ix+1)
        names.append(ix+1)
        zoom=530/page.rect.width
        pix=page.get_pixmap(matrix=fitz.Matrix(zoom,zoom),alpha=False)
        pictures.append(("%s p.%d"%(p.parent.name,ix+1),Image.frombytes("RGB",[pix.width,pix.height],pix.samples)))
        for b in page.get_text('blocks'):
            if b[0]<-1 or b[2]>page.rect.width+1 or b[1]<-1 or b[3]>page.rect.height+1:
                print('OUTSIDE',p,ix+1,b[:4])
    print('SLIDES',p,len(doc),list(zip(names,sources)))
    assert len(names)==len(sources),(p,names,sources)
    doc.close()
print('AUDIT',len(decks),total,len(pictures),len(hashes))
assert len(pictures)==len(hashes)==59
expected=[[0,1,"assembly.jpg"],[0,4,"bracket.jpg"],[0,7,"imu.jpg"],[0,8,"motor.png"],[1,1,"rotary.jpg"],[1,6,"contact.jpg"],[1,19,"redboard.jpg"],[2,1,"module.jpg"],[3,2,"traces.jpg"],[3,9,"indicator.jpg"],[4,1,"gallop.jpg"],[4,2,"strobe.jpg"],[5,1,"mug.jpg"],[5,2,"reach.png"],[5,4,"porcelain.png"],[6,1,"lamp.jpg"],[6,32,"base.png"],[6,33,"joint.jpg"],[7,1,"adjustment.jpg"],[7,25,"head.jpg"],[8,1,"balance.jpg"],[8,14,"cardboard.jpg"],[9,1,"bridge.jpg"],[9,23,"photogate.jpg"],[10,1,"flywheel.jpg"],[10,30,"rim.jpg"],[11,1,"scope.jpg"],[11,10,"slider.jpg"],[12,1,"drawing.jpg"],[12,31,"gyro.jpg"],[13,1,"release.jpg"],[13,2,"plotter.jpg"],[14,1,"washer.jpg"],[14,9,"orbiter.jpg"],[14,12,"vernier.jpg"],[15,1,"uno.jpg"],[15,6,"mcu.jpg"],[15,21,"lander.jpg"],[16,1,"pins.jpg"],[16,5,"serial.png"],[16,34,"analyzer.jpg"],[17,1,"servo.jpg"],[17,4,"governor.png"],[18,1,"load-cell.jpg"],[18,7,"gearbox.jpg"],[18,13,"cylinder.jpg"],[19,1,"button.png"],[19,3,"cockpit.jpg"],[19,7,"gripper.jpg"],[20,1,"probes.jpg"],[20,6,"controller.png"],[20,7,"mirror.png"],[21,1,"orion.png"],[21,3,"grip.jpg"],[21,6,"valve.jpg"],[22,1,"hubble.png"],[22,3,"stack.jpg"],[22,12,"encoder.jpg"],[22,34,"access.jpg"]]
assert [id for id,_ in pictures]==["Chapter%02d p.%d"%(n,page) for n,page,file in expected]
for n,page,file in expected:
    path=Path("Chapter%02d"%n)
    notes=(path/"README.md").read_text()
    lines=[line for line in notes.splitlines() if "]("+file+")" in line]
    assert len(lines)==1 and ('slide %d'%page) in lines[0].lower() and 'https://' in lines[0],(n,page,file)
print('Check complete: every embedded image has a local file, a matching page reference and a source URL.')
pictures=[v for v in pictures if v[0] in ["Chapter02 p.1","Chapter03 p.2","Chapter03 p.9","Chapter05 p.2","Chapter08 p.14","Chapter10 p.30","Chapter14 p.12","Chapter16 p.1","Chapter16 p.34","Chapter20 p.1","Chapter20 p.6","Chapter19 p.7","Chapter20 p.7","Chapter21 p.1","Chapter21 p.3"]]
for i in range(0,len(pictures),6):
    subset=pictures[i:i+6]
    sheet=Image.new('RGB',(1076,323*((len(subset)+1)//2)),"#d5e2ec")
    for k,(s,im) in enumerate(subset):
        x,y=5+538*(k%2),323*(k//2)
        ImageDraw.Draw(sheet).text((x,y+2),s,fill="#0c2840")
        sheet.paste(im,(x,y+19))
    b=io.BytesIO()
    sheet.save(b,"JPEG",quality=82,optimize=True)
    preview=base64.b64encode(b.getvalue()).decode()
    for j in range(0,len(preview),2048):
        print("SHEET",i//6,preview[j:j+2048])
