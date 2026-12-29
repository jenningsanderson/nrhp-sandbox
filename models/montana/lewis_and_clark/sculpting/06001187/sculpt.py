#!/usr/bin/env python3
"""Bespoke rebuild: Spalding-Gunn House, Helena (06001187). TEXT ONLY (Photos placeholder). Queen Anne brick/granite 1st, channel siding 2nd, hipped central roof, pedimented gabled bays N/E/W, NE hipped bay tower, front porch 4 turned columns. Frame -7.9deg, footprint x[-5.57,5.14] y[-9.19,11.17] merges house/porch/rear addition/likely NW garage (omitted)."""
import math, subprocess, sys
from pathlib import Path
HERE=Path(__file__).resolve().parent
REPO=HERE.parents[4]
sys.path.insert(0,str(REPO/"pipeline/manual")); sys.path.insert(0,str(REPO/"pipeline"))
from manual_lib import Builder, plain_texture
import build_nrhp_models as bm

REF="06001187"; NAME="Spalding--Gunn House"; GERS="b494e79f-556e-48d7-9cb5-3283f9978dca"
ANCHOR_LON=-112.04475221; ANCHOR_LAT=46.58943023  # sculpt origin (model-anchors.json, footprint ring vertex-mean)
PHI_DEG=-7.9  # local +x axis angle in plan (deg CCW from east); local +y = +x rotated +90
WALL=[0.56, 0.38, 0.32, 1]; ROOF=[0.2, 0.2, 0.22, 1]; ACCENT=[0.14, 0.18, 0.22, 1]; TEXTURE="brick"
EAVE=6.6; TOTAL=9.0
README=r"""# 06001187 Spalding--Gunn House — sculpting candidate (rebuild from scratch)

433 Clarke St., Helena. Candidate only; models-by-gers/index untouched.
TEXT ONLY: Photos PDF is NPS not-yet-digitized placeholder; colours inferred.

## Evidence (index.yaml + old docstring)
- "two-story (not including unfinished attic) asymmetrical structure composed of brick
  and granite on the first story and v-groove channel siding on the second story"
  (single wall texture; granite strip/water table modeled, siding not separable).
- "roofline is a hipped central roof and protruding, pedimented gabled bays on the
  north, east and west sides"; "hipped roof bay 'tower' extends diagonally to the
  northeast adjacent to the front porch" (axis-aligned approx, flagged).
- "one-story front porch, four turned wooden columns", sawn brackets, 15 steps
  (simplified flight); Craftsman beveled-glass window right of front door.
- "eastern bay and the tower bay each have a center picture window topped by a
  full-width stained glass transom"; "Three pedimented gables, each with a trio of
  Gothic-style windows and fish scale shingles".
- Rear two-story shed addition; 1946 concrete-block garage west front omitted
  (non-contributing).

## Materials
Painted soft-brick texture, granite/cream trim, dark roof + fishscale pediments,
dark stained-glass accent. Colours inferred, no photo evidence.

## Anchor / footprint
GERS b494e79f-556e-48d7-9cb5-3283f9978dca, anchor (-112.0447522, 46.5894302) verified.
Frame -7.9 deg; footprint 10.7x21.6 m local x[-5.57,5.14] y[-9.19,11.17] merges house,
porch, rear addition and likely NW garage — model is house+porch+tower+rear addition
inside it, garage omitted. Heights eave 6.6/total 9.0 inferred (ML eave 2.71 rejected).

## Stages / improvements
1. Massing: hipped main, east gabled bay, NE tower bay, rear addition, porch deck.
2. Openings: 4-column porch, picture windows, Gothic trios, doors, rear windows.
3. Refinement: granite bands, stained transoms, fishscale pediments, brackets, chimney.

## Gaps
Text-only; bay/porch dimensions interpreted; diagonal tower axis-aligned; second-story
siding vs first-story brick not separable in one wall material.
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


MAIN=(-3.6,3.2,-5.5,7.7)      # main block inside merged footprint
EBAY=(3.2,5.14,-1.5,3.5)      # eastern two-story bay
TOWER=(2.4,5.0,5.2,9.4)       # NE hipped-roof bay tower, diagonal approx axis-aligned
PORCH=(-3.6,2.4,7.7,10.3)     # one-story front porch north
REAR=(-2.68,5.14,-9.19,-5.5)  # two-story shed-roofed rear addition
def stage1():  # massing
    walls(MAIN,0,6.6); B.hip(MAIN[0],MAIN[1],MAIN[2],MAIN[3],6.6,9.0,2.4,over=0.4)
    walls(EBAY,0,6.6); B.gable(EBAY[0]-0.8,EBAY[1],EBAY[2],EBAY[3],6.6,8.6,axis="x",over=0.3)
    walls(TOWER,0,6.2); B.hip(TOWER[0],TOWER[1],TOWER[2],TOWER[3],6.2,8.2,1.1,over=0.35)
    walls(REAR,0,5.6); slab((REAR[0]-0.2,REAR[1]+0.2,REAR[2]-0.2,REAR[3]+0.2),5.6,5.9,"roof")
    slab(PORCH,0,0.7,"trim")
def stage2():  # openings: porch, picture windows+transoms, gabled-bay trios, doors
    porch(PORCH,0.7,3.7,"N",posts=4,hip=True)   # 4 turned columns (round approx), hipped porch roof
    D("N",MAIN,0.42,1.25,0.7,3.1)              # wide 3/4-glazed front door
    W("N",MAIN,0.62,0.55,1.6,2.6)              # small Craftsman beveled-glass window right of door
    W("E",EBAY,0.5,1.9,1.0,2.9,mull=2)         # center picture window, east bay
    W("N",TOWER,0.5,1.7,1.0,2.9,mull=2)        # tower picture window
    W("E",TOWER,0.5,1.4,1.0,2.9,mull=2)
    for face,r in (("N",MAIN),("E",EBAY),("W",MAIN)):  # pedimented gable trios, Gothic style
        for dt in (-0.14,0,0.14):
            W(face,r,0.5+dt,0.62,4.3,6.1,"gothic")
    W("W",MAIN,0.2,0.7,4.4,5.4); W("W",MAIN,0.45,1.3,1.0,2.9); W("W",MAIN,0.75,0.95,3.9,5.7)
    for t in (0.3,0.65): W("S",REAR,t,1.3,1.0,2.7,mull=2); W("S",REAR,t,1.3,3.6,5.2,mull=2)
    W("E",REAR,0.5,1.6,3.6,5.2,mull=2)         # sleeping-porch multi-pane wrap approx
    stairs("N",PORCH,0.42,2.0,0.7,4)           # 15 steps in text, simplified flight
def stage3():  # refinement: granite strip/water table, stained transoms, fishscale pediments, brackets, chimney
    band(MAIN,3.25,3.5,"trim",0.07)            # granite strip between stories
    band(MAIN,0.15,0.65,"trim",0.08)           # granite water table
    band(MAIN,6.3,6.6,"trim",0.11)
    for face,r in (("E",EBAY),("N",TOWER)):    # full-width stained-glass transoms
        B.c=C(r); a,b=edge(face,r); B.strip(a,b,2.95,3.35,"accent",0.08)
    for face,r in (("N",MAIN),("E",EBAY),("W",MAIN)):  # fish-scale pediment panels
        B.c=C(r); a,b=edge(face,r)
        B.poly(a,b,0.5,2.2,[(-.5,6.15),(.5,6.15),(0,7.35)],"roof",0.09)
    for x in (-3.3,-1.4,0.5,2.1):              # sawn brackets at porch columns
        B.box("trim",x-0.28,x+0.28,10.05,10.32,3.25,3.65)
    chimney(5.3,1.0,0,8.8,0.7)                 # exterior chimney, north side of east bay (approx)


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
