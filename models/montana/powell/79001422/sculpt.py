#!/usr/bin/env python3
"""MANUAL bespoke: Coleman, William E., House (79001422), Deer Lodge,
500 Missouri Ave, SE corner Missouri/Fifth.
Read Section 7 (OCR-degraded) + Photos p.1 NW corner, p.3 entry porch,
p.5 pediment detail (interiors/captions rest).
Text: detached 2.5-story Queen Anne, steeply pitched gable roof, generally
rectangular, single-story verandah wraps north + side (west), two-story
bay capped by predominant pedimented gable, two large brick pilastered
chimneys diagonally either side of ridge, tan Roman brick / reddish-brown
shingles+trim, superstructure on 55x28ft foundation, stone foundation 4ft
above grade, paneled chimneys foundation-to-roof, steep prominent gables
with Queen Anne woodwork in pediments, encircling porch w/ spindled
ornament, projecting living-room bay w/ stained transoms, cut shingles;
main entrance north off-center, double golden-oak doors w/ stained glass,
turned columns/fan brackets/spindle screen, lattice basement, enclosed
stairway added south end, rear porch enclosed SW of bay.
Photo p.1: north gable left, west facade w/ cross-gable bay, verandah
across north+west w/ small pediment over entry steps, raised lattice
basement, tall pilastered chimney, side awning entry south-west.
Footprint ML polygon 18.6x14.2 incl porch+bay merged; main sculpted
8.5x16.2m (28x53ft vs foundation 28x55) inside it, porch N+W, bay west
to polygon protrusion. Overture height 6.78 approx eave-low; eave 7.6,
ridge 12.3, chimneys 13.8 by stories/photo.
"""
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
import json, math, sys
from pathlib import Path
sys.path.insert(0, str((_REPO / 'pipeline/manual')))
from manual_common import Builder, footprint, P, render
from manual_lib import write_model, ROOT
REF,GERS="79001422","a6dc6bee-5620-4136-8f74-dbd2f8e6d530"
EAVE,TOTAL=7.6,13.8
NOTE="Manual from Sec.7+photos pp.1,3,5. ML footprint merges main+porch+bay; main 8.5x16.2m vs text foundation 28x55ft inside polygon, porch N+W, bay west. Eave 7.6/ridge 12.3/chimneys 13.8 inferred; Overture 6.78 low."
REVIEW={"iterations":2,"photoPagesViewed":[1,2,3,4,5,6,7,8,9,10,11,12],
 "renders":[f"public/data/nrhp-enrich/manual-review/{REF}-render1.png",f"public/data/nrhp-enrich/manual-review/{REF}-render2.png",f"public/data/nrhp-enrich/manual-review/{REF}-render2-north.png"],
 "evidenceQuotes":["detached 2-1/2 story Queen Anne structure with a steeply pitched gable roof [OCR]","single story projecting verandah that wraps around the north and side of the house [OCR]","two story bay capped by a predominant pedimented gable [OCR]","two large brick pilastered chimneys placed diagonally across from each other on either side of the roof ridge [OCR]","colors predominantly the tan of the Roman brick and reddish-brown of the shingles and wood trim [OCR]","superstructure rests on a 55 x 28 foot foundation [OCR]","turned columns and fan-brackets; wooden spindle screen remain on the upper section of the porch [OCR]","main entrance to the north of the house, off-center at the top of the front porch steps [OCR]"],
 "gaps":["Section 7 OCR is degraded; quotes marked [OCR], readings cross-checked against photos.","East/south elevations inferred; enclosed south stair addition simplified; spindle/fan ornament approximated.","Heights inferred from stories/photo proportions."],
 "footprintMismatch":"ML footprint (18.6x14.2m) merges main block, wraparound verandah and west bay into one polygon with no porch/bay separation. Sculpted main block 8.5x16.2m (text foundation 28x55ft = 8.5x16.8m) inside the polygon, verandah along north+west edges, two-story bay into the west protrusion; polygon outline is not a wall line."}
def vol(B,x0,x1,y0,y1,h0,h1,mat="wall",top=False):
    c=[[x0,y0],[x1,y0],[x1,y1],[x0,y1]]; ref=[(x0+x1)/2,(y0+y1)/2]
    for i in range(4): B.wall(c[i],c[(i+1)%4],h1,mat,h0,0.0,ref)
    if top: B.g.quad(mat,P(c[0],h1),P(c[3],h1),P(c[2],h1),P(c[1],h1),u=3,v=2)
def build():
    pts,_=footprint(GERS); B=Builder(pts)
    X0,X1,Y0,Y1=-2.7,5.8,-9.2,7.0; ref=[1.5,-1]
    vol(B,X0,X1,Y0,Y1,0,EAVE)
    faces=[([X0,Y1],[X1,Y1]),([X1,Y1],[X1,Y0]),([X1,Y0],[X0,Y0]),([X0,Y0],[X0,Y1])]
    for a,b in faces:
        B.strip(a,b,0,1.25,"trim",0.10,ref)         # stone foundation above grade
        B.strip(a,b,0.25,0.95,"accent",0.16,ref)    # lattice basement (photo)
        B.strip(a,b,4.35,4.60,"accent",0.10,ref)    # floor band / cut-shingle course
        B.strip(a,b,7.25,EAVE,"accent",0.16,ref)    # eaves trim
    # steep main gable, ridge N-S, pedimented gable ends w/ sunburst
    B.g.quad("roof",P([X1+0.4,Y0-0.35],EAVE),P([X1+0.4,Y1+0.35],EAVE),P([1.55,Y1+0.35],12.3),P([1.55,Y0-0.35],12.3),u=5,v=3)
    B.g.quad("roof",P([X0-0.4,Y1+0.35],EAVE),P([X0-0.4,Y0-0.35],EAVE),P([1.55,Y0-0.35],12.3),P([1.55,Y1+0.35],12.3),u=5,v=3)
    for y in (Y0,Y1):
        B.g.triangle("accent",P([X0,y],EAVE),P([X1,y],EAVE),P([1.55,y],12.3))
        B.disc([X0,y],[X1,y],0.5,1.15,9.7,"trim",0.09,ref=ref)   # sunburst pediment motif
        B.window([X0,y],[X1,y],0.5,1.15,8.0,9.0,"accent",mullions=1,ref=ref)
    # windows: north front, west, east, south
    a,b=[X0,Y1],[X1,Y1]
    B.door(a,b,0.42,w=1.55,h0=1.25,h1=3.85,mat="accent",ref=ref,transom_h=0.5)
    for t in (0.14,0.76):
        B.window(a,b,t,1.15,1.9,3.9,"accent",mullions=1,ref=ref)
        B.window(a,b,t,1.15,4.9,6.9,"accent",mullions=1,ref=ref)
    B.window(a,b,0.45,1.3,4.9,6.9,"accent",mullions=1,ref=ref)
    a,b=[X0,Y0],[X0,Y1]
    for t in (0.10,0.82,0.94):
        B.window(a,b,t,1.15,1.9,3.9,"accent",mullions=1,ref=ref)
        B.window(a,b,t,1.15,4.9,6.9,"accent",mullions=1,ref=ref)
    a,b=[X1,Y1],[X1,Y0]
    for t in (0.15,0.38,0.62,0.85):
        B.window(a,b,t,1.15,1.9,3.9,"accent",mullions=1,ref=ref)
        B.window(a,b,t,1.15,4.9,6.9,"accent",mullions=1,ref=ref)
    a,b=[X1,Y0],[X0,Y0]
    for t in (0.3,0.7):
        B.window(a,b,t,1.15,1.9,3.9,"accent",mullions=1,ref=ref)
        B.window(a,b,t,1.15,4.9,6.9,"accent",mullions=1,ref=ref)
    # two-story west bay, pedimented cross gable
    bay=[[-2.7,-1.6],[-5.3,-0.6],[-5.3,2.6],[-2.7,3.6]]
    for i in range(3):
        B.wall(bay[i],bay[i+1],EAVE,"wall",0,0,ref)
        B.strip(bay[i],bay[i+1],0,1.25,"trim",0.10,ref)
        B.strip(bay[i],bay[i+1],4.35,4.60,"accent",0.10,ref)
        B.window(bay[i],bay[i+1],0.5,1.35,1.9,3.95,"accent",mullions=1,ref=ref)
        B.window(bay[i],bay[i+1],0.5,1.35,4.9,6.9,"accent",mullions=1,ref=ref)
    # cross-gable roof over bay, ridge E-W at y=1.0
    B.g.quad("roof",P([-5.7,-1.9],EAVE),P([-1.8,-1.9],EAVE),P([-1.8,1.0],10.35),P([-5.7,1.0],10.35),u=3,v=2)
    B.g.quad("roof",P([-1.8,3.9],EAVE),P([-5.7,3.9],EAVE),P([-5.7,1.0],10.35),P([-1.8,1.0],10.35),u=3,v=2)
    B.g.triangle("accent",P([-5.45,-1.6],EAVE),P([-5.45,3.6],EAVE),P([-5.45,1.0],10.35))
    B.disc([-5.45,-1.6],[-5.45,3.6],0.5,1.0,8.85,"trim",0.09,ref=ref)
    B.window([-5.45,-1.6],[-5.45,3.6],0.5,0.95,7.75,8.35,"accent",ref=ref)
    # wraparound verandah north + west (interrupted by bay): deck, solid
    # railing panel, turned columns, spindle screen band, hip/shed roof
    def porch(x0,x1,y0,y1):
        vol(B,x0,x1,y0,y1,1.02,1.25,"trim",top=True)
        vol(B,x0+0.12,x1-0.12,y0+0.12,y1-0.12,0,1.02,"accent")
    porch(-5.0,5.8,7.0,9.25); porch(-5.0,-2.7,3.6,7.0); porch(-5.0,-2.7,-5.2,-1.6)
    # outer railing panels + columns
    segs=[([-5.0,9.25],[5.8,9.25]),([-5.0,9.25],[-5.0,3.6]),([-5.0,-1.6],[-5.0,-5.2]),([5.8,9.25],[5.8,7.0])]
    for a,b in segs:
        B.strip(a,b,1.25,2.15,"trim",0.05,ref)       # solid railing (photo)
        B.strip(a,b,3.55,3.95,"accent",0.05,ref)     # spindle screen band
        n=max(2,int(math.hypot(b[0]-a[0],b[1]-a[1])/2.4))
        for i in range(n+1):
            t=i/n; x,y=a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t
            B.column([x,y],0.11,1.25,4.15,"accent",seg=10)
            B.g.box("accent",[x,3.95,-y],[0.42,0.18,0.42])  # fan bracket block
    # porch roofs sloping out
    B.g.quad("roof",P([-5.25,9.5],4.05),P([6.05,9.5],4.05),P([6.05,6.85],4.85),P([-5.25,6.85],4.85),u=5,v=2)
    B.g.quad("roof",P([-5.25,7.2],4.05),P([-5.25,3.45],4.05),P([-2.55,3.45],4.85),P([-2.55,7.2],4.85),u=3,v=2)
    B.g.quad("roof",P([-5.25,-1.45],4.05),P([-5.25,-5.45],4.05),P([-2.55,-5.45],4.85),P([-2.55,-1.45],4.85),u=3,v=2)
    # small pediment over north entry steps (photo pp.1,3,5)
    ex=0.85
    B.g.triangle("accent",P([ex-1.35,9.55],4.15),P([ex+1.35,9.55],4.15),P([ex,9.55],5.35))
    B.disc([ex-1.35,9.55],[ex+1.35,9.55],0.5,0.75,4.65,"trim",0.09,ref=[ex,7])
    B.g.quad("roof",P([ex-1.5,9.7],4.15),P([ex-1.5,7.6],4.15),P([ex,7.6],5.35),P([ex,9.7],5.35),u=2,v=2)
    B.g.quad("roof",P([ex+1.5,7.6],4.15),P([ex+1.5,9.7],4.15),P([ex,9.7],5.35),P([ex,7.6],5.35),u=2,v=2)
    B.steps([5.8,9.25],[-5.0,9.25],(5.8-ex)/10.8,w=2.3,top=1.25,nsteps=5,ref=ref)
    # side awning entry, south-west porch end (photo far right equivalent)
    B.g.quad("roof",P([-5.6,-5.2],3.3),P([-2.6,-5.2],3.3),P([-2.6,-4.2],3.75),P([-5.6,-4.2],3.75),u=2,v=1)
    B.door([-2.7,-5.2],[-2.7,-1.6],0.18,w=1.0,h0=1.25,h1=3.5,mat="accent",ref=ref)
    # enclosed south stair addition
    vol(B,0.2,4.2,-10.55,Y0,0,5.2)
    B.g.quad("roof",P([-0.05,-10.8],5.2),P([4.45,-10.8],5.2),P([4.45,-9.0],6.1),P([-0.05,-9.0],6.1),u=3,v=2)
    B.window([4.2,-10.55],[0.2,-10.55],0.5,1.1,2.6,4.4,"accent",ref=ref)
    # two large pilastered chimneys, diagonal either side of ridge
    for x,y in ((-0.9,4.6),(4.0,-4.4)):
        vol(B,x-0.55,x+0.55,y-0.55,y+0.55,8.5,13.45)
        for dx in (-0.35,0,0.35):
            B.rect([x-0.55,y+0.55],[x+0.55,y+0.55],0.5+dx/1.1,0.16,9.0,13.2,"accent",0.08,[x,y])
        vol(B,x-0.72,x+0.72,y-0.72,y+0.72,13.1,13.45,"accent")
        vol(B,x-0.60,x+0.60,y-0.60,y+0.60,13.45,TOTAL,"trim",top=True)
    return B
def main():
    result=write_model(REF,"Coleman, William E., House",GERS,build(),[0.72,0.55,0.38,1],[0.45,0.28,0.20,1],[0.38,0.22,0.16,1],EAVE,TOTAL,NOTE,texture="brick")
    cols={"wall":(0.72,0.55,0.38),"roof":(0.45,0.28,0.20),"trim":(0.88,0.83,0.72),"accent":(0.38,0.22,0.16)}
    render(ROOT/f"public/models/montana/{REF}.gltf",ROOT/REVIEW["renders"][1],-135,12,48,target=(0,4.5,0),colors=cols)
    render(ROOT/f"public/models/montana/{REF}.gltf",ROOT/REVIEW["renders"][2],-90,12,48,target=(0,4.5,0),colors=cols)
    out={"ref":REF,"name":"Coleman, William E., House","manual":True,"method":"manual-bespoke","script":f"models/montana/powell/79001422/sculpt.py","model":f"public/models/montana/{REF}.gltf","bytes":result["bytes"],"triangles":result["triangles"],"eaveHeightM":EAVE,"totalHeightM":TOTAL,"iterations":REVIEW["iterations"],"gaps":REVIEW["gaps"],"review":f"public/data/nrhp-enrich/manual-review/{REF}-REVIEW.md","renders":REVIEW["renders"],"footprintMismatch":REVIEW["footprintMismatch"],
     "materials":{"npsTextPdfUrl":f"https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/{REF}.pdf","npsPhotosPdfUrl":f"https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/{REF}.pdf","nrhpAssetUrl":f"https://npgallery.nps.gov/AssetDetail/NRIS/{REF}","textCache":f".cache-nrhp-text/{REF}.txt","photosCache":f".cache-nrhp-photos/{REF}.pdf","photoPagesViewed":REVIEW["photoPagesViewed"],"evidenceQuotes":REVIEW["evidenceQuotes"],"gersId":GERS,"overtureRelease":"2026-11-18.0"}}
    (ROOT/f"public/data/nrhp-enrich/manual-review/{REF}-result.json").write_text(json.dumps(out,indent=1))
    print(REF,result)
if __name__=="__main__": main()
