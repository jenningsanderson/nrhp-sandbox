#!/usr/bin/env python3
"""Bespoke rebuild: Dorsey Grocery and Residence, Helena (100000915). TEXT-ONLY (Photos PDF is NPS Unknown Asset placeholder). Evidence: index.yaml + old docstring. Footprint axis-aligned 9.18x24.65m x[-5.51,3.67] y[-14.79,9.86]; grocery south faces 8th Ave, residence north faces west/Hoback."""
import math, subprocess, sys
from pathlib import Path
HERE=Path(__file__).resolve().parent
REPO=HERE.parents[4]
sys.path.insert(0,str(REPO/"pipeline/manual")); sys.path.insert(0,str(REPO/"pipeline"))
from manual_lib import Builder, plain_texture
import build_nrhp_models as bm

REF="100000915"; NAME="Dorsey Grocery and Residence"; GERS="923f7d11-38ad-4454-9543-973d681a7a55"
ANCHOR_LON=-112.025461; ANCHOR_LAT=46.5879568  # sculpt origin (model-anchors.json, footprint ring vertex-mean)
PHI_DEG=0  # local +x axis angle in plan (deg CCW from east); local +y = +x rotated +90
WALL=[0.72, 0.7, 0.66, 1]; ROOF=[0.25, 0.24, 0.24, 1]; ACCENT=[0.12, 0.16, 0.2, 1]; TEXTURE="clapboard"
EAVE=5.7; TOTAL=8.6
README=r"""# 100000915 Dorsey Grocery and Residence — sculpting candidate (rebuild from scratch)

401 N. Hoback St., Helena. Candidate only; models-by-gers/index untouched.
TEXT-ONLY: Photos PDF is the 1,965-byte NPS 'Unknown Asset' placeholder; no photo
viewpoint exists. Colours/heights/split are labeled inference.

## Evidence (index.yaml + old docstring)
- "one-story grocery component faces south onto 8th Avenue"; "two-story residence
  attached to its rear (north wall) faces west onto North Hoback Street".
- Grocery front-gable, false-front corners sawn off by 1975 leaving triangular gable;
  central recessed entry flanked by display windows, "eight fixed lights beneath
  four-light full-width transoms" (grid simplified).
- "Faux-brick plastic panels (red, running bond) veneer the bottom quarters of the west
  and south walls" (modeled as dark band, all grocery walls — simplification flagged).
- Residence cross-gabled, integral west porch + enclosed north porch, shed roofs,
  square post/brackets, faux-brick knee wall, exposed rafter ends, two interior brick
  chimneys, 1/1 windows with shutters. Aluminum siding over wood; asphalt shingles.
- Detached carriage-house/garage at north lot line omitted (not in GERS footprint).

## Materials
Light aluminium-siding clapboard texture, dark asphalt roof, dark glass/door accent,
cream trim. Faux-brick band uses accent (4-material writer limit).

## Anchor / footprint
GERS 923f7d11-38ad-4454-9543-973d681a7a55, anchor (-112.025461, 46.5879568) verified.
Axis-aligned footprint 9.18x24.65 m, x[-5.51,3.67] y[-14.79,9.86] used as-is;
grocery/residence split at y=-3.5 is interpretation. West porch built proud of footprint
(integral porch per text; footprint rectangle does not notch for it).

## Stages / improvements
1. Massing: grocery + residence blocks, front/cross gables.
2. Openings: storefront, porches, residence fenestration.
3. Refinement: faux-brick band, both chimneys, shutters, rafter ends, entry step.

## Gaps
Recessed entry modeled flush; display-window light count simplified; heights inferred
(grocery eave 4.3/ridge 6.9, residence 5.7/8.6; ML 5.25 blended rejected);
cross-gable topology simplified; colours inferred (text-only).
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


GR=(-5.51,3.67,-14.79,-3.5)   # one-story grocery, south, front-gable (false front sawn off)
RES=(-5.51,3.67,-3.5,9.86)    # two-story residence, north, cross-gabled
def stage1():  # massing: grocery block + residence block, roofs
    walls(GR,0,4.3); B.gable(GR[0],GR[1],GR[2],GR[3],4.3,6.9,axis="y",over=0.25)
    walls(RES,0,5.7); B.gable(RES[0],RES[1],RES[2],RES[3],5.7,8.6,axis="y",over=0.3)
    B.gable(RES[0],RES[1],1.0,6.5,5.7,8.0,axis="x",over=0.3)  # cross gable
def stage2():  # openings: storefront, residence porches/windows
    D("S",GR,0.5,1.6,0.15,2.9,double=True)                 # central recessed entry (modeled flush, labeled)
    for t in (0.2,0.8): W("S",GR,t,2.6,0.7,3.1,mull=3)     # 8-light display + transom (simplified grid)
    W("W",GR,0.85,0.9,1.2,2.6); D("W",GR,0.93,0.95,0.15,2.4)
    W("E",GR,0.9,0.8,2.4,3.4)                              # small high fixed window, east north end
    porch((-7.1,-5.51,-1.0,6.0),0.45,3.1,"W",posts=3)      # integral front (west) porch, shed roof slab
    walls((-5.51,0.5,7.6,9.86),0,2.9)                      # enclosed north side porch
    slab((-5.7,0.7,7.4,10.05),2.9,3.15,"roof")
    D("W",RES,0.25,1.05,0.45,2.7)
    for t in (0.55,0.8): W("W",RES,t,1.1,0.9,2.6)
    for t in (0.3,0.62): W("W",RES,t,1.0,3.7,5.3)
    for t in (0.3,0.65): W("E",RES,t,1.0,0.9,2.6); W("E",RES,t,1.0,3.7,5.3)
    W("N",RES,0.7,1.0,0.9,2.6); W("N",RES,0.7,1.0,3.9,5.6)
    W("N",(-5.51,0.5,7.6,9.86),0.5,1.8,1.0,2.5,mull=2)
def stage3():  # refinement: faux-brick veneer bands, chimneys, shutters, rafter ends
    band(GR,0,1.05,"accent",0.04)                           # faux-brick bottom quarter (dark red-brown accent approx)
    chimney(-3.5,-4.2,6.2,8.2,0.65); chimney(2.8,4.0,6.8,8.8,0.65)
    for t in (0.55,0.8):                                    # decorative shutters, west residence
        B.c=C(RES); a,b=edge("W",RES)
        for dt in (-0.085,0.085): B.poly(a,b,t+dt,0.42,[(-.5,0.9),(.5,0.9),(.5,2.6),(-.5,2.6)],"trim",0.06)
    for i in range(7):                                      # exposed rafter ends, enclosed porch
        x=-5.3+i*0.95; B.box("trim",x-0.05,x+0.05,9.95,10.3,2.72,2.9)
    stairs("S",GR,0.5,2.0,0.3,2)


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
