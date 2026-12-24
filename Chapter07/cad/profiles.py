"""Neutral profiles for Project 01. Run with --out NEW_DIRECTORY to regenerate.
Dimensions in mm. Analytic half-cylinders preserve circular faces for mates.
"""
from pathlib import Path
from math import hypot, pi

# x0, y0, x1, y1. Without a rectangle, the first disk is the outside.
# Each circle is (x, y, radius). A solid cylinder models the post envelope.
PARTS = {
    "Frame": ((-20, -20, 170, 220), [(0, 0, 4), (150, 200, 4)], 6),
    "Link": ((-10, -15, 310, 15), [(0, 0, 4), (150, 0, 4), (300, 0, 4)], 6),
    "Post": (None, [(0, 0, 8)], 10),
}


def volume(box, circles, t):
    a = 0 if box is None else (box[2]-box[0])*(box[3]-box[1])
    for i, (_, _, r) in enumerate(circles):
        a += pi*r*r*(1 if not box and not i else -1)
    return a*t


def rectangle(box):
    x,y,X,Y = box
    return [(x,y),(X,y),(X,Y),(x,Y)]


def pairs(points):
    return zip(points,points[1:]+points[:1])


def dxf(box, circles, t):
    # R12 geometry only. Choose mm in the import wizard.
    lines = [0,"SECTION",2,"HEADER",9,"$ACADVER",1,"AC1009",0,"ENDSEC",
             0,"SECTION",2,"ENTITIES"]
    if box:
        for (x,y),(u,v) in pairs(rectangle(box)):
            lines += [0,"LINE",8,0,10,x,20,y,30,0,11,u,21,v,31,0]
    for x,y,r in circles:
        lines += [0,"CIRCLE",8,0,10,x,20,y,30,0,40,r]
    return "\n".join(map(str,lines+[0,"ENDSEC",0,"EOF"]))+"\n"


def step(name, box, circles, t):
    """AP214, one closed solid. Use a separate face for each half bore."""
    data = []
    def add(entity):
        ref = "#"+str(len(data)+1)
        data.append(ref+"="+entity+";")
        return ref
    def seq(items):
        return "("+",".join(items)+")"
    def xyz(vec):
        return seq(f"{x:.8f}" for x in vec)
    def direction(v):
        return add("DIRECTION('',"+xyz(v)+")")
    def point(v):
        return add("CARTESIAN_POINT('',"+xyz(v)+")")
    def axis(p,n=(0,0,1),u=(1,0,0)):
        return add(f"AXIS2_PLACEMENT_3D('',{point(p)},{direction(n)},{direction(u)})")
    def plane(p,n=(0,0,1),u=(1,0,0)):
        return add(f"PLANE('',{axis(p,n,u)})")
    def vertex(v):
        return add(f"VERTEX_POINT('',{point(v)})")
    def edge(a,b,geom,same=True):
        return add(f"EDGE_CURVE('',{a},{b},{geom},"+(".T." if same else ".F.")+")")
    def line(p,u):
        vec = add(f"VECTOR('',{direction(u)},1.)")
        return add(f"LINE('',{point(p)},{vec})")
    def rev(edges):
        return [(e,not flag) for e,flag in reversed(edges)]
    def bound(edges,outer=True):
        oes = [add(f"ORIENTED_EDGE('',*,*,{e},"+(".T." if f else ".F.")+")") for e,f in edges]
        loop = add("EDGE_LOOP('',"+seq(oes)+")")
        kind = "FACE_OUTER_BOUND" if outer else "FACE_BOUND"
        return add(f"{kind}('',{loop},.T.)")
    faces,lo,hi = [],[],[]
    def face(bounds,geom,same=True):
        faces.append(add("ADVANCED_FACE('',"+seq(bounds)+","+geom+","+
                         (".T." if same else ".F.")+")"))
    def ring(xy,outer,circle=None):
        count=len(xy)
        vs = [[vertex((x,y,z)) for x,y in xy] for z in (0,t)]
        up=[edge(vs[0][i],vs[1][i],line((x,y,0),(0,0,1))) for i,(x,y) in enumerate(xy)]
        rims=[[],[]]
        for i,((x,y),(X,Y)) in enumerate(pairs(xy)):
            j=(i+1)%count
            mag=hypot(X-x,Y-y)
            u=((X-x)/mag,(Y-y)/mag,0)
            if circle:
                cx,cy,r=circle
                geom=add(f"CYLINDRICAL_SURFACE('',{axis((cx,cy,0))},{r:.8f})")
            else:
                geom=plane((x,y,0),(u[1],-u[0],0),u)
            for side,z in enumerate((0,t)):
                curve=(add(f"CIRCLE('',{axis((cx,cy,z))},{r:.8f})") if circle
                       else line((x,y,z),u))
                rims[side].append((edge(vs[side][i],vs[side][j],curve,outer),True))
            face([bound([rims[0][-1],(up[j],True),*rev([rims[1][-1]]),(up[i],False)])],
                 geom,outer)
        lo.append(bound(rev(rims[0]),outer))
        hi.append(bound(rims[1],outer))
    origin=axis((0,0,0))
    if box:
        ring(rectangle(box),True)
    for index,c in enumerate(circles):
        x,y,r=c
        ring([(x+r,y),(x-r,y)],not box and index==0,c)
    face(lo,plane((0,0,0),(0,0,-1)))
    face(hi,plane((0,0,t)))
    shell=add("CLOSED_SHELL('',"+seq(faces)+")")
    solid=add(f"MANIFOLD_SOLID_BREP('{name}',{shell})")
    mm=add("(LENGTH_UNIT() NAMED_UNIT(*) SI_UNIT(.MILLI.,.METRE.))")
    rad=add("(NAMED_UNIT(*) PLANE_ANGLE_UNIT() SI_UNIT($,.RADIAN.))")
    sr=add("(NAMED_UNIT(*) SI_UNIT($,.STERADIAN.) SOLID_ANGLE_UNIT())")
    eps=add(f"UNCERTAINTY_MEASURE_WITH_UNIT(LENGTH_MEASURE(1.E-06),{mm},'distance_accuracy_value','')")
    ctx=add(f"(GEOMETRIC_REPRESENTATION_CONTEXT(3) GLOBAL_UNCERTAINTY_ASSIGNED_CONTEXT(({eps})) "
            f"GLOBAL_UNIT_ASSIGNED_CONTEXT(({mm},{rad},{sr})) REPRESENTATION_CONTEXT('','3D'))")
    rep=add(f"ADVANCED_BREP_SHAPE_REPRESENTATION('{name}',({origin},{solid}),{ctx})")
    app=add("APPLICATION_CONTEXT('core data for automotive mechanical design processes')")
    add(f"APPLICATION_PROTOCOL_DEFINITION('international standard','automotive_design',2000,{app})")
    pc=add(f"PRODUCT_CONTEXT('',{app},'mechanical')")
    product=add(f"PRODUCT('{name}','{name}','',({pc}))")
    add(f"PRODUCT_RELATED_PRODUCT_CATEGORY('part',$,({product}))")
    form=add(f"PRODUCT_DEFINITION_FORMATION('01','',{product})")
    dc=add(f"PRODUCT_DEFINITION_CONTEXT('part definition',{app},'design')")
    pd=add(f"PRODUCT_DEFINITION('design','',{form},{dc})")
    shape=add(f"PRODUCT_DEFINITION_SHAPE('','',{pd})")
    add(f"SHAPE_DEFINITION_REPRESENTATION({shape},{rep})")
    return "\n".join(["ISO-10303-21;","HEADER;","FILE_DESCRIPTION(('Project 01 geometry'),'2;1');",
       f"FILE_NAME('{name}.step','2026-12-24T00:00:00',('Hardware Systems'),('Course'),'profiles.py','Project 01','');",
       "FILE_SCHEMA(('AUTOMOTIVE_DESIGN'));","ENDSEC;","DATA;",*data,"ENDSEC;","END-ISO-10303-21;",""])


if __name__=="__main__":
    import argparse
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--out",type=Path,required=True)
    out=p.parse_args().out
    out.mkdir(parents=True,exist_ok=False)
    for name,spec in PARTS.items():
        for ext,source in (("step",step(name,*spec)),("dxf",dxf(*spec))):
            (out/(name+"."+ext)).write_bytes(source.encode("ascii"))
        print(name,round(volume(*spec),3),"mm^3")
