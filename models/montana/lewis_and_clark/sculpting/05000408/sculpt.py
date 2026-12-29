#!/usr/bin/env python3
"""Bespoke rebuild: Armitage House, Helena (05000408). Two-story wood-frame, gabled north front/hipped rear, protruding gabled bays N/E/W, large porch 4 square columns 3 bays west enclosed, balcony. Footprint x[-5.09,4.79] y[-7.84,6.32]; porch not in footprint, built proud north."""
import math, subprocess, sys
from pathlib import Path
HERE=Path(__file__).resolve().parent
REPO=HERE.parents[4]
sys.path.insert(0,str(REPO/"pipeline/manual")); sys.path.insert(0,str(REPO/"pipeline"))
from manual_lib import Builder, plain_texture
import build_nrhp_models as bm

REF="05000408"; NAME="Armitage, Joshua and Martha, House"; GERS="ab334da4-b814-4b84-8ddb-99f58ac975d3"
ANCHOR_LON=-112.02101922; ANCHOR_LAT=46.5843466  # sculpt origin (model-anchors.json, footprint ring vertex-mean)
PHI_DEG=0  # local +x axis angle in plan (deg CCW from east); local +y = +x rotated +90
WALL=[0.62, 0.58, 0.52, 1]; ROOF=[0.2, 0.2, 0.21, 1]; ACCENT=[0.12, 0.16, 0.2, 1]; TEXTURE="clapboard"
EAVE=6.35; TOTAL=8.9
README=r"""# 05000408 Armitage, Joshua and Martha, House — sculpting candidate (rebuild)

1117 East Broadway, Helena. Candidate only; models-by-gers/index untouched.

## Evidence (index.yaml + old docstring)
- "two-story rectangular wood-frame house"; "roofline is gabled toward the facade
  (north) and hipped at the rear (south) with protruding, gabled bays on the north,
  east, and west sides"; north bay "more than half the width of the house".
- Porch: "Four, square, wooden columns support its deck (flattopped, hipped) roof and
  effectively divide the porch into three bays"; west bay enclosed, pair of nine-light
  fixed windows north + single west; balustrade circles deck roof = balcony.
- "single, large picture window is centered in the bay at the first story level, and
  features a full-width transom above"; east elevation three bays; rear centered
  enclosed shed-roofed porch; pedimented gables, boxed eaves, Neoclassical influence.

## Materials
Warm-grey clapboard (hue not in text, B/W photos — labeled inference), white/cream
trim, dark asphalt roof, dark glass accent.

## Anchor / footprint
GERS ab334da4-b814-4b84-8ddb-99f58ac975d3, anchor (-112.0210192, 46.5843466) verified.
Axis-aligned footprint x[-5.09,4.79] y[-7.84,6.32]; main/bays inside it. Porch absent
from OSM footprint, built proud north to y=8.9 (depth inferred from photos, flagged);
rear porch proud south likewise. Heights eave 6.35/ridge 8.9 inferred (ML 4.64 below
two-story eave, rejected).

## Stages / improvements
1. Massing: main gable-north/hip-south, N/E/W gabled bays, rear porch.
2. Openings: 4-column porch, enclosed west bay 9-light windows, picture window, door.
3. Refinement: balcony balustrade, boxed-eave bands, transom, chimney, steps.

## Gaps
Door position within north bay inferred; terrace/retaining wall not modeled;
foundation height simplified; nine-light grids simplified to mullions.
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


MAIN=(-3.7,3.95,-7.39,5.72)
NBAY=(-1.19,3.89,5.72,6.77)   # north bay, eastern two-thirds, >half width
EBAY=(3.95,5.05,-3.22,0.6); WBAY=(-4.83,-3.7,-4.32,-0.02)
PORCH=(-3.9,4.1,6.77,8.9)     # proud of footprint (flagged)
def stage1():  # massing
    walls(MAIN,0,6.35)
    B.gable(MAIN[0],MAIN[1],-2.0,5.72,6.35,8.9,axis="y",over=0.35)   # gabled toward facade (north)
    B.hip(MAIN[0],MAIN[1],-7.39,-1.0,6.35,8.55,2.2,over=0.35)        # hipped rear (south)
    walls(NBAY,0,6.35); B.gable(NBAY[0],NBAY[1],NBAY[2],NBAY[3]+0.6,6.35,7.9,axis="y",over=0.3)
    walls(EBAY,0,6.35); B.gable(EBAY[0]-0.6,EBAY[1],EBAY[2],EBAY[3],6.35,7.7,axis="x",over=0.3)
    walls(WBAY,0,6.35); B.gable(WBAY[0],WBAY[1]+0.6,WBAY[2],WBAY[3],6.35,7.7,axis="x",over=0.3)
    walls((-1.8,1.8,-8.6,-7.39),0,2.8)  # rear enclosed shed porch, proud south
    slab((-2.0,2.0,-8.8,-7.3),2.8,3.05,"roof")
def stage2():  # openings: porch, picture window, door, bay windows
    slab(PORCH,0,0.55,"trim")
    slab((PORCH[0]-0.2,PORCH[1]+0.2,PORCH[2]-0.1,PORCH[3]+0.2),3.35,3.6,"roof")  # flat/hipped deck roof
    for x in (-3.6,-1.2,1.2,3.8): B.column(x,8.65,0.55,3.35,0.16,square=True)    # 4 square columns, 3 bays
    walls((-3.9,-1.2,6.77,8.9),0.55,3.35)  # west porch bay enclosed
    W("N",(-3.9,-1.2,6.77,8.9),0.3,0.95,1.1,2.7,mull=2); W("N",(-3.9,-1.2,6.77,8.9),0.72,0.95,1.1,2.7,mull=2)
    W("W",(-3.9,-1.2,6.77,8.9),0.5,0.95,1.1,2.7,mull=2)
    W("N",NBAY,0.55,2.2,0.95,2.9,mull=2)   # large picture window + transom (band stage 3)
    D("N",NBAY,0.12,1.05,0.55,2.75)        # Eastlake door (position inferred)
    W("N",NBAY,0.3,1.0,3.9,5.7); D("N",NBAY,0.75,1.0,3.6,5.8)  # balcony door + 1/1
    for t in (0.3,0.7): W("E",EBAY,t,1.0,0.95,2.7); W("E",EBAY,t,1.0,3.9,5.7)
    W("E",MAIN,0.85,0.95,0.95,2.7); W("E",MAIN,0.85,0.95,3.9,5.7)
    W("W",WBAY,0.5,1.0,0.95,2.7); W("W",WBAY,0.5,1.0,3.9,5.7)
    W("W",MAIN,0.15,0.95,0.95,2.7); W("W",MAIN,0.15,0.95,3.9,5.7)
    W("S",MAIN,0.3,0.95,3.9,5.7); W("S",MAIN,0.7,0.95,3.9,5.7)
    W("S",(-1.8,1.8,-8.6,-7.39),0.5,1.4,1.0,2.4,mull=2)
def stage3():  # refinement: balcony balustrade, boxed eaves/pediments, transom, chimney
    B.c=C(PORCH); a,b=edge("N",PORCH)
    B.strip(a,b,4.35,4.5,"trim",0.0)
    for i in range(17):
        x=-3.8+i*0.49; B.box("trim",x,x+0.07,8.82,8.9,3.6,4.35)
    band(MAIN,5.95,6.35,"trim",0.12); band(NBAY,5.95,6.35,"trim",0.12)  # boxed eaves/sleek cornice
    B.c=C(NBAY); a,b=edge("N",NBAY); B.strip(a,b,2.95,3.3,"accent",0.08)  # full-width transom
    chimney(4.35,-5.2,4.5,8.2,0.65)        # cinder-block chimney east
    stairs("N",PORCH,0.55,2.0,0.55,3)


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
