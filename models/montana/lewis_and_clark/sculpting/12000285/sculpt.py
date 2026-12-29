#!/usr/bin/env python3
"""Bespoke rebuild: Unemployment Compensation Commission Building, Helena (12000285). TEXT-ONLY, 5-story L curtain wall + 1974 west wing + east tower. Footprint L x[-18.25,33.78] y[-14.28,14.09]. ML height 11.88 rejected vs 5-story text."""
import math, subprocess, sys
from pathlib import Path
HERE=Path(__file__).resolve().parent
REPO=HERE.parents[4]
sys.path.insert(0,str(REPO/"pipeline/manual")); sys.path.insert(0,str(REPO/"pipeline"))
from manual_lib import Builder, plain_texture
import build_nrhp_models as bm

REF="12000285"; NAME="Unemployment Compensation Commission Building"; GERS="a13e1528-10d5-4d05-9ab1-c73e9154f919"
ANCHOR_LON=-112.01721409285713; ANCHOR_LAT=46.58466535  # sculpt origin (model-anchors.json, footprint ring vertex-mean)
PHI_DEG=0  # local +x axis angle in plan (deg CCW from east); local +y = +x rotated +90
WALL=[0.62, 0.6, 0.56, 1]; ROOF=[0.3, 0.3, 0.3, 1]; ACCENT=[0.16, 0.24, 0.3, 1]; TEXTURE="ashlar"
EAVE=17.9; TOTAL=20.6
README=r"""# 12000285 Unemployment Compensation Commission Building — sculpting candidate

1315 Lockey Ave., Helena (Walt Sullivan Building). Candidate only; index untouched.
TEXT-ONLY: no Photos PDF in cache; bay counts/colours/proportions inferred from
Section 7 narrative + footprint. Provisional/low-confidence match (name agrees).

## Evidence (index.yaml + old docstring)
- "five-story L-shaped" building, originally rectangular, 1974 west wing;
  "corrugated aluminum panels, and corrugated aluminum vertical louvers";
  "concrete foundation and a flat, built-up roof".
- "heavy cornice projects above the original curtain wall building";
  "vertical tower... anchors the east end", rises ~one story above; continuous vertical
  ribbon of fixed lights near northern edge of tower east face; name lettering on tower
  north wall (blank panel modeled, lettering omitted).
- North ground central recessed; "vertical corrugated aluminum panels separate the
  three bays of ribbon windows on each floor"; "wide, solid aggregate band... separates
  each floor"; south louvers cover each floor of curtain wall; west 3 long bays +
  short bay, wide pilaster, covered SW entry projecting beyond footprint.

## Materials
Aggregate/concrete ashlar-textured wall, light aluminium trim/cornice/fins, dark
blue-grey curtain-wall glass accent, grey flat roof.

## Anchor / footprint
GERS a13e1528-10d5-4d05-9ab1-c73e9154f919, anchor (-112.0172141, 46.5846654) verified.
Axis-aligned L footprint 52.0x28.4 m x[-18.25,33.78] y[-14.28,14.09] matches text L.
Tower built slightly proud east (x to 34.6) and covered entry proud south, per text.
Heights: cornice 17.9 (5 stories), tower 20.6 (+~1 story); Overture ML 11.88 rejected
vs 5-story text, flagged. Grade slope (west/south reveal) not modeled; flat datum.

## Stages / improvements
1. Massing: east block, west wing, south projection, tower, cornice.
2. Openings: ribbon windows, spandrel bands, south glass, entries, tower ribbon/panel.
3. Refinement: corrugated fins, south louver fins, west pilaster, coping, entry canopy.

## Gaps
Text-only inference throughout; louver zigzag simplified to vertical fins; exact entry
locations inferred; OCR of Section 7 partly garbled in cache per index.
"""

B=None
def C(rect): return ((rect[0]+rect[1])/2,(rect[2]+rect[3])/2)
def edge(face,r):
    x0,x1,y0,y1=r
    return {"S":([x0,y0],[x1,y0]),"N":([x0,y1],[x1,y1]),"W":([x0,y0],[x0,y1]),"E":([x1,y0],[x1,y1])}[face]
def walls(r,h0,h1,mat="wall"):
    B.c=C(r)
    for f in "SNWE":
        a,b=edge(f,r); B.wall(a,b,h1,mat,h0)
def band(r,h0,h1,mat="trim",off=0.06):
    B.c=C(r)
    for f in "SNWE":
        a,b=edge(f,r); B.strip(a,b,h0,h1,mat,off)
def slab(r,h0,h1,mat="trim"): B.box(mat,r[0],r[1],r[2],r[3],h0,h1)
def W(face,r,t,w,h0,h1,kind="rect",mull=1):
    B.c=C(r); a,b=edge(face,r)
    if kind=="arch": B.arch(a,b,t,w,h0,h1,keystone=True)
    elif kind=="gothic": B.gothic(a,b,t,w,h0,h1)
    elif kind=="disc": B.disc(a,b,t,w,(h0+h1)/2,"accent",ring=True)
    else: B.rect(a,b,t,w,h0,h1,mullions=mull)
def D(face,r,t,w=1.1,h0=0.15,h1=2.35,double=False):
    B.c=C(r); a,b=edge(face,r); B.door(a,b,t,w,h0,h1,double=double)
def stairs(face,r,t,w=2.0,top=0.6,n=3):
    B.c=C(r); a,b=edge(face,r); B.steps(a,b,t,w,top,n)
def cyl(x,y,r,h0,h1,mat="wall",cone_h=0):
    B.g.cylinder(mat,[x,h0,-y],r,h1-h0,segments=14)
    if cone_h: B.g.cone("roof",[x,h1,-y],r*1.18,cone_h,segments=14)
def porch(r,deck,roofh,face,posts=4,hip=False,rail=True):
    slab(r,0,deck,"trim")
    if hip: B.hip(r[0],r[1],r[2],r[3],roofh,roofh+0.9,1.2,over=0.15)
    else: slab((r[0]-0.15,r[1]+0.15,r[2]-0.15,r[3]+0.15),roofh,roofh+0.18,"roof")
    a,b=edge(face,r)
    for i in range(posts):
        t=0.06+0.88*(i/(posts-1) if posts>1 else 0.5)
        B.column(a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t,deck,roofh,0.11)
    if rail:  # balustrade: top rail + balusters along front
        B.c=C(r); B.strip(a,b,deck+0.72,deck+0.85,"trim",0.02)
        for i in range(13):
            t=0.05+0.9*i/12; x=a[0]+(b[0]-a[0])*t; y=a[1]+(b[1]-a[1])*t
            B.box("trim",x-0.035,x+0.035,y-0.035,y+0.035,deck,deck+0.72)
def dormer(face,r,t,w,base,top,depth=1.1):
    a,b=edge(face,r); cx=a[0]+(b[0]-a[0])*t; cy=a[1]+(b[1]-a[1])*t
    n={"S":(0,-1),"N":(0,1),"W":(-1,0),"E":(1,0)}[face]
    # box centred slightly inside wall line, gabled cap facing out
    if face in "SN":
        d=(cx-w/2,cx+w/2,cy-depth/2 if face=="N" else cy-depth/2,cy+depth/2)
        walls(d,base,top-0.55); B.gable(d[0],d[1],d[2],d[3],top-0.55,top,axis="y",over=0.12)
        W(face,d,0.5,w*0.55,base+0.25,top-0.75)
    else:
        d=(cx-depth/2,cx+depth/2,cy-w/2,cy+w/2)
        walls(d,base,top-0.55); B.gable(d[0],d[1],d[2],d[3],top-0.55,top,axis="x",over=0.12)
        W(face,d,0.5,w*0.55,base+0.25,top-0.75)
def chimney(x,y,h0,h1,w=0.7): B.chimney(x,y,h0,h1,w)


EAST=(-1.75,33.7,-4.15,14.05)   # original block (east), north+east primary
WEST=(-18.2,-1.75,-11.2,10.65)  # 1974 west wing
PROJ=(-14.35,-1.75,-14.28,-11.2) # south projection of west wing
TOWER=(29.5,34.6,-1.0,9.0)      # east circulation tower, proud east (flagged)
FL=3.58                          # floor height, 5 stories to 17.9 cornice
def stage1():  # massing: L blocks, tower, flat roofs, heavy cornice
    walls(EAST,0,17.9); slab((EAST[0],EAST[1],EAST[2],EAST[3]),17.9,18.05,"roof")
    walls(WEST,0,17.9); slab((WEST[0],WEST[1],WEST[2],WEST[3]),17.9,18.05,"roof")
    walls(PROJ,0,14.3); slab((PROJ[0],PROJ[1],PROJ[2],PROJ[3]),14.3,14.45,"roof")
    walls(TOWER,0,20.6); slab((TOWER[0],TOWER[1],TOWER[2],TOWER[3]),20.6,20.75,"roof")
    band(EAST,17.35,17.95,"trim",0.35); band(WEST,17.35,17.95,"trim",0.35)  # heavy projecting cornice
def ribbon(face,r,t0,t1,floors=range(5)):
    for f in floors:
        W(face,r,(t0+t1)/2,(t1-t0)*abs((r[1]-r[0]) if face in "SN" else (r[3]-r[2])),
          f*FL+1.15,f*FL+2.75,mull=4)
def stage2():  # openings: ribbon windows, aggregate bands, louvers south, entries, tower ribbon
    for f in range(5):  # aggregate spandrel bands between floors
        band(EAST,f*FL+2.85,f*FL+3.58,"trim",0.05); band(WEST,f*FL+2.85,f*FL+3.58,"trim",0.05)
    ribbon("N",EAST,0.06,0.82); ribbon("N",WEST,0.08,0.92)
    ribbon("W",WEST,0.15,0.9); ribbon("E",PROJ,0.15,0.85,floors=range(4))
    for f in range(1,5):  # south curtain wall behind vertical louvers (upper 4)
        W("S",EAST,0.45,26.0,f*FL+1.15,f*FL+2.75,mull=8)
    D("N",WEST,0.5,2.2,0.1,3.4,double=True)     # 1974 wing entry, full-height glass
    D("N",EAST,0.35,2.0,0.1,3.0,double=True)    # recessed north ground entry (flush approx)
    D("S",PROJ,0.5,1.8,0.1,2.9,double=True)     # covered SW entry
    W("E",TOWER,0.82,1.1,0.6,19.6,mull=1)       # continuous vertical ribbon, tower east near north edge
    slab((TOWER[0],TOWER[1],TOWER[3],TOWER[3]+0.12),16.5,19.5,"trim")  # blank name panel, north tower wall
def stage3():  # refinement: corrugated panel fins, south louvers, pilasters, coping
    for i in range(15):  # vertical corrugated panels separating north ribbon bays
        x=-17.5+i*3.4
        if x<32: B.box("trim",x,x+0.28,10.6,10.85,0,17.35) if x<-1.75 else B.box("trim",x,x+0.28,14.0,14.25,0,17.35)
    for i in range(30):  # south vertical aluminum louvers (zigzag simplified to fins)
        x=0.5+i*1.05; B.box("trim",x,x+0.16,-4.55,-4.18,FL,17.35)
    B.box("trim",-18.45,-18.2,-2.0,2.0,0,17.9)  # wide solid pilaster, west
    band(PROJ,13.8,14.35,"trim",0.25)           # cornice extension + coping, south projection
    slab((-15.6,-11.2,-15.4,-14.28),3.3,3.5,"roof")  # covered entry corrugated roof, proud (text)


def build(stage):
    global B
    B=Builder([[-1,-1],[1,-1],[1,1],[-1,1]])
    stage1()
    if stage>=2: stage2()
    if stage>=3: stage3()
    # rotate local frame into plan (glTF x=east, z=-north), origin = anchor
    th=math.radians(PHI_DEG); c,s=math.cos(th),math.sin(th)
    for bucket in B.g.materials.values():
        p=bucket["positions"]; n=bucket["normals"]
        for i in range(0,len(p),3):
            u,v=p[i],-p[i+2]; p[i]=u*c-v*s; p[i+2]=-(u*s+v*c)
            nu,nv=n[i],-n[i+2]; n[i]=nu*c-nv*s; n[i+2]=-(nu*s+nv*c)
    return B

def write(stage,slug):
    b=build(stage)
    bm.facade_texture=plain_texture(TEXTURE); bm.OUT=HERE
    model={"slug":slug,"name":NAME,"nrhpRef":REF,"buildingId":GERS,"photoTitle":"",
      "photoCredit":"NRHP nomination (see README.md)","photoPage":"","photoPdfPage":1,
      "wallColor":WALL,"roofColor":ROOF,"accentColor":ACCENT,
      "eaveHeightM":EAVE,"totalHeightM":TOTAL,
      "heightNote":"See sculpting README.md; candidate rebuild, not yet published to models-by-gers/index."}
    return bm.write_gltf(model,b.g,b"")

if __name__=="__main__":
    for st in (1,2,3):
        res=write(st,f"iteration-{st}")
        subprocess.run([sys.executable,str(REPO/"pipeline/render_gltf_png.py"),
            str(HERE/f"iteration-{st}.gltf"),str(HERE/f"iteration-{st}.png"),
            f"{REF} {NAME} stage {st}"],check=True)
        (HERE/f"iteration-{st}.gltf").unlink()
        print("stage",st,res)
    print("candidate",write(3,"candidate"))
    (HERE/"README.md").write_text(README)
