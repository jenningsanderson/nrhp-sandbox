#!/usr/bin/env python3
"""Bespoke rebuild: Quinn's Garage, Augusta (100005163). NPS PDFs not digitized; Historic Montana text + 2019 facade photos per docstring/index. 75x100ft cast concrete block, oversized wooden swinging doors west. Local x=depth east(-32.9deg) x[-12.16,18.18], y=facade x[-13.65,9.11]; west facade at x=-12.16."""
import math, subprocess, sys
from pathlib import Path
HERE=Path(__file__).resolve().parent
REPO=HERE.parents[4]
sys.path.insert(0,str(REPO/"pipeline/manual")); sys.path.insert(0,str(REPO/"pipeline"))
from manual_lib import Builder, plain_texture
import build_nrhp_models as bm

REF="100005163"; NAME="Quinn's Garage"; GERS="b40365db-31a6-4744-ae17-12da8232b6df"
ANCHOR_LON=-112.39237454; ANCHOR_LAT=47.49263952  # sculpt origin (model-anchors.json, footprint ring vertex-mean)
PHI_DEG=-32.9  # local +x axis angle in plan (deg CCW from east); local +y = +x rotated +90
WALL=[0.68, 0.67, 0.64, 1]; ROOF=[0.32, 0.32, 0.32, 1]; ACCENT=[0.14, 0.16, 0.18, 1]; TEXTURE="ashlar"
EAVE=5.32; TOTAL=5.32
README=r"""# 100005163 Quinn's Garage — sculpting candidate (rebuild from scratch)

206 Main St., Augusta. Candidate only; models-by-gers/index untouched.
NPS NOT DIGITIZED: Text and Photos PDFs are 'Unknown Asset' placeholders (listed 2020).

## Evidence (index.yaml + old docstring; Historic Montana + 2019 facade photos)
- "seventy-five-by-one-hundred-foot garage"; "cast concrete block";
  "oversized wooden swinging doors on the west elevation"; tall interior roof trusses.
- Photos (Pete Brown, June 2019, per docstring): 1-story light-gray concrete block,
  flat parapet roof, west facade large paired wooden doors at north end, 2 small grid
  windows, orange pedestrian door, 4 large plate-glass windows with one boarded panel
  between, boarded windows on north long side.

## Materials
Light-gray cast concrete block (ashlar texture), grey flat roof, cream trim,
dark glass/door accent. Orange pedestrian door modeled dark (4-material limit).

## Anchor / footprint
GERS b40365db-31a6-4744-ae17-12da8232b6df, anchor (-112.3923745, 47.4926395) verified.
ML diamond 22.73x30.23 m matches documented 75x100 ft (22.86x30.48 m). Local frame
x=depth toward ESE (-32.9 deg) x[-12.16,18.18], y=along west facade y[-13.65,9.11];
west short edge is principal facade. Height 5.32 m retained (Overture, photo agrees).

## Stages / improvements
1. Massing: block box, flat parapet roof + cap.
2. Openings: swinging doors, plate glass + boarded panel, pedestrian door, boarded
   north windows, inferred south/east windows.
3. Refinement: block coursing bands, blank sign panel, door stiles, facade pilasters.

## Gaps
Sign lettering omitted (blank panel); south/rear elevations inferred; roof form behind
parapet undocumented (flat slab; tall trusses are interior); small grid windows merged
into plate-glass rhythm.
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


MAIN=(-12.16,18.18,-13.65,9.11)  # 30.34 x 22.76 m = 100 x 75 ft
def stage1():  # massing: concrete-block box, flat parapet roof
    walls(MAIN,0,5.32)
    slab((MAIN[0],MAIN[1],MAIN[2],MAIN[3]),5.05,5.32,"roof")
    band(MAIN,4.85,5.32,"trim",0.12)   # parapet cap
def stage2():  # openings: west facade swinging doors, plate glass, pedestrian door, north boarded windows
    # oversized paired wooden swinging doors, north end of west facade (y high end)
    W("W",MAIN,0.86,4.6,0.05,3.9,mull=1)
    D("W",MAIN,0.62,1.0,0.05,2.3)     # pedestrian door (orange in photo; dark, 4-material limit)
    for t in (0.12,0.26,0.40,0.52):   # four large plate-glass windows
        W("W",MAIN,t,2.5,0.85,3.3,mull=2)
    W("W",MAIN,0.33,1.6,0.85,3.3)     # boarded panel between (dark accent)
    for t in (0.18,0.42,0.66,0.88):   # boarded windows, north long side
        W("N",MAIN,t,1.7,1.6,3.4)
    for t in (0.3,0.7):                # south/rear inferred small windows
        W("S",MAIN,t,1.4,1.8,3.2); W("E",MAIN,t,1.4,1.8,3.2)
def stage3():  # refinement: block coursing bands, sign panel, door cross-bracing, pilasters
    for h in (1.3,2.6,3.9): band(MAIN,h,h+0.09,"trim",0.03)
    B.c=C(MAIN); a,b=edge("W",MAIN)
    B.strip(a,b,4.15,4.8,"trim",0.06)  # blank sign panel (lettering omitted)
    for dt in (-0.045,0.045):          # swinging-door stiles
        B.poly(a,b,0.86+dt,0.18,[(-.5,0.05),(.5,0.05),(.5,3.9),(-.5,3.9)],"trim",0.10)
    for y in (-13.65,-6.0,2.0,9.11):  # facade pilasters
        B.box("wall",-12.45,-12.05,y-0.3,y+0.3,0,5.32)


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
