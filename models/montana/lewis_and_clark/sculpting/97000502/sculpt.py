#!/usr/bin/env python3
"""Bespoke rebuild: Crum House, Helena (97000502). Evidence: index provenance only (old script has no docstring): 1.5-story Queen Anne clapboard/shingle, stone foundation, cross-gable, N octagonal bay + open porch classical columns, pedimented dormer, W side porch, c1910 rear extension; white house, steep cross gables. Footprint 7.19x16.69 x[-4.31,2.88] y[-6.68,10.01], provisional tier-B match."""
import math, subprocess, sys
from pathlib import Path
HERE=Path(__file__).resolve().parent
REPO=HERE.parents[4]
sys.path.insert(0,str(REPO/"pipeline/manual")); sys.path.insert(0,str(REPO/"pipeline"))
from manual_lib import Builder, plain_texture
import build_nrhp_models as bm

REF="97000502"; NAME="Crum, William C., House"; GERS="b1494ac2-b34c-49ee-917a-a0fd27c6ca17"
ANCHOR_LON=-112.0313346; ANCHOR_LAT=46.5857474  # sculpt origin (model-anchors.json, footprint ring vertex-mean)
PHI_DEG=0  # local +x axis angle in plan (deg CCW from east); local +y = +x rotated +90
WALL=[0.85, 0.84, 0.8, 1]; ROOF=[0.24, 0.23, 0.23, 1]; ACCENT=[0.12, 0.16, 0.2, 1]; TEXTURE="clapboard"
EAVE=4.6; TOTAL=8.3
README=r"""# 97000502 Crum, William C., House — sculpting candidate (rebuild from scratch)

535 5th Ave., Helena. Candidate only; models-by-gers/index untouched.
Provisional tier-B match (3.8 m from footprint, road/address-number evidence).

## Evidence (index.yaml provenance; old script has no docstring — none invented)
- "1.5-story Queen Anne clapboard/shingle, stone foundation, cross-gable, N octagonal
  bay + open porch w/ classical columns, pedimented dormer, W side porch, c1910 rear
  extension"; photos: "white house, N full porch, steep cross gables, rear cottage/shed
  separate".
- Complex of 3 contributing buildings: cottage 535-1/2 + shed not in this footprint,
  not modeled. Nomination: Text/Photos PDFs via NPGallery (97000502).

## Materials
White clapboard, dark steep shingle roof, cream trim, dark glass accent; stone
foundation approximated with trim band.

## Anchor / footprint
GERS b1494ac2-b34c-49ee-917a-a0fd27c6ca17, anchor (-112.0313346, 46.5857474) verified
vs footprint. Axis-aligned rectangle 7.19x16.69 m x[-4.31,2.88] y[-6.68,10.01] rooted
as main house; north porch built slightly proud (y to 10.6) and west porch proud
(x to -5.7) since rectangle does not notch for them — flagged. Heights eave 4.6 /
total 8.3 from index (ML height 4.81).

## Stages / improvements
1. Massing: main steep gable + E-W cross gable north, rear extension, north bay.
2. Openings: north open porch (4 columns), west porch, bay windows, pedimented dormer.
3. Refinement: eave band, angled bay cheeks, porch pediment, lattice apron hint, chimney.

## Gaps
Evidence is index-summary only (no docstring/quotes in index) — fenestration counts,
porch extents and rear-extension form are inference, labeled. Octagonal bay approximated.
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


MAIN=(-4.31,2.88,-2.5,7.2)    # main house, north front (+y)
REAR=(-3.9,2.5,-6.68,-2.5)    # c.1910 rear extension south
BAY=(-2.6,0.6,7.2,9.2)        # north octagonal bay (angled approx in stage 3)
def stage1():  # massing: steep cross-gables, rear extension, bay
    walls((-4.45,3.02,-2.64,7.34),0,0.55,"trim")      # stone foundation approx
    walls(MAIN,0.55,4.6)
    B.gable(MAIN[0],MAIN[1],MAIN[2],MAIN[3],4.6,8.3,axis="y",over=0.35)  # main steep gable N-S
    B.gable(MAIN[0],MAIN[1],3.2,7.2,4.6,7.6,axis="x",over=0.35)          # cross gable over north portion
    walls(REAR,0,3.6); B.gable(REAR[0],REAR[1],REAR[2],REAR[3],3.6,5.8,axis="y",over=0.3)
    walls(BAY,0,3.4); B.hip(BAY[0],BAY[1],BAY[2],BAY[3],3.4,4.6,0.9,over=0.25)
def stage2():  # openings: north open porch, west side porch, windows, dormer
    porch((-4.31,2.88,9.2,10.6),0.55,3.3,"N",posts=4,hip=True)  # open porch, classical columns (proud, flagged)
    porch((-5.7,-4.31,-0.5,3.5),0.5,3.0,"W",posts=3,hip=True)   # west side porch, proud
    D("N",MAIN,0.78,1.05,0.55,2.75)
    for t in (0.25,0.5,0.75): W("N",BAY,t,0.85,0.95,2.85)
    for t in (0.25,0.6):
        W("E",MAIN,t,0.95,1.0,2.8); W("E",MAIN,t,0.85,3.4,4.5)
        W("W",MAIN,t,0.95,1.0,2.8)
    W("W",MAIN,0.85,0.85,3.4,4.5)
    dormer("E",MAIN,0.72,1.25,4.75,6.7)               # pedimented dormer
    W("S",REAR,0.35,0.9,1.0,2.6); D("S",REAR,0.72,0.95,0.1,2.4)
    W("E",REAR,0.5,0.9,1.0,2.6); W("W",REAR,0.5,0.9,1.0,2.6)
def stage3():  # refinement: shingle gable bands, bay angle panels, porch pediment, chimney
    band(MAIN,4.35,4.6,"trim",0.09)
    # angled bay cheeks to suggest octagon
    for (x,y) in [(-2.6,9.2),(0.6,9.2)]:
        B.box("wall",x-0.45,x+0.45,y-0.45,y+0.1,0,3.4)
    B.gable(-2.2,0.2,9.0,10.75,3.95,4.9,axis="y",over=0.12)  # pediment over bay/porch
    for i in range(9):  # lattice apron hint under north porch
        x=-4.1+i*0.85; B.box("trim",x,x+0.08,10.5,10.58,0.05,0.55)
    chimney(-1.5,1.0,6.6,8.65,0.65)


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
