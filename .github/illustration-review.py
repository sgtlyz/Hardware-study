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
    if p.parent.name!='Chapter00':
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
for i in range(0,len(pictures),6):
    subset=pictures[i:i+6]
    sheet=Image.new('RGB',(1076,323*((len(subset)+1)//2)),"#d5e2ec")
    for k,(s,im) in enumerate(subset):
        x,y=5+538*(k%2),323*(k//2)
        ImageDraw.Draw(sheet).text((x,y+2),s,fill="#0c2840")
        sheet.paste(im,(x,y+19))
    b=io.BytesIO()
    sheet.save(b,"JPEG",quality=84,optimize=True)
    preview=base64.b64encode(b.getvalue()).decode()
    for j in range(0,len(preview),4096):
        print("SHEET",i//6,preview[j:j+4096])
