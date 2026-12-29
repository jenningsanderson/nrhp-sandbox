#!/usr/bin/env python3
"""Bespoke rebuild: Kluge House, Helena (70000358). Silesian hewn-log + half-timber brick infill, wood-shake gable. Evidence index+docstring. Footprint 10.53x6.28 rotated 33.9deg, local x(NE)[-4.2,6.33] y(NW)[-2.49,3.78]; PROVISIONAL low-confidence match; NE lean-to excluded from footprint, built proud."""
import math, subprocess, sys
from pathlib import Path
HERE=Path(__file__).resolve().parent
REPO=HERE.parents[4]
sys.path.insert(0,str(REPO/"pipeline/manual")); sys.path.insert(0,str(REPO/"pipeline"))
from manual_lib import Builder, plain_texture
import build_nrhp_models as bm

REF="70000358"; NAME="Kluge House"; GERS="95eeca2a-095b-43b9-9284-6133eba8870c"
ANCHOR_LON=-112.0479728; ANCHOR_LAT=46.5810528  # sculpt origin (model-anchors.json, footprint ring vertex-mean)
PHI_DEG=33.9  # local +x axis angle in plan (deg CCW from east); local +y = +x rotated +90
WALL=[0.52, 0.3, 0.24, 1]; ROOF=[0.3, 0.24, 0.18, 1]; ACCENT=[0.14, 0.1, 0.08, 1]; TEXTURE="brick"
EAVE=5.3; TOTAL=8.3
README=r"""# 70000358 Kluge House — sculpting candidate (rebuild from scratch)

540 W. Main St., Helena. Candidate only; models-by-gers/index untouched.
PROVISIONAL match, low confidence — footprint identity needs coordinator review.

## Evidence (index.yaml + old docstring)
- "small rectangular building consists of hewn-log construction having halved cornering
  on the first floor"; "foundation of native stone, topped by a second floor having an
  open timber frame with a system of cross-bracing with brick infilling";
  "gable roof made of wood shakes"; Silesian half-timber construction.
- Photos (per docstring): steep shingle gable, wide eaves, single tall upper window
  centered in each gable end, dark X-bracing, boarded openings (abandoned/fire-gutted
  at nomination), small brick chimney near ridge, one-story shed lean-to across base of
  north (NE) gable end.

## Materials
Brick-infill wall texture, dark timber/log accent strips, brown shake roof, cream trim
(stone foundation approximated with trim — writer material limit).

## Anchor / footprint
GERS 95eeca2a-095b-43b9-9284-6133eba8870c, anchor (-112.0479728, 46.5810528) verified
against footprint, but match itself provisional. Frame rotated 33.9 deg (long axis NE);
footprint 10.53x6.28 m local x[-4.2,6.33] y[-2.49,3.78]. FOOTPRINT MISMATCH: rectangle
excludes NE lean-to; lean-to built proud to x=8.1, flagged.

## Stages / improvements
1. Massing: foundation, two stories, steep gable, lean-to.
2. Openings: gable-end tall windows, upper windows, boarded log openings, lean-to door.
3. Refinement: log strips, halved-cornering log ends, X-brace panels, timber bands, chimney.

## Gaps
Heights photo-proportioned (eave 5.3, ridge 8.3; no Overture height). Long-side window
counts partly inferred from oblique photos. X-braces are flat panels, not framed members.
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


MAIN=(-4.2,6.33,-2.49,3.78)  # long axis NE (+x), gable ends NE/SW
def stage1():  # massing: stone foundation, log story, half-timber story, steep shake gable, lean-to
    walls((-4.35,6.48,-2.64,3.93),0,0.55,"trim")     # native-stone foundation (trim approx)
    walls(MAIN,0.55,2.95)                              # hewn-log first floor (strips in stage 3)
    walls(MAIN,2.95,5.3)                               # half-timber brick-infill second floor
    B.gable(MAIN[0],MAIN[1],MAIN[2],MAIN[3],5.3,8.3,axis="x",over=0.45)
    walls((6.33,8.1,-2.2,3.5),0,2.3)                  # NE lean-to, proud of footprint (flagged)
    slab((6.2,8.3,-2.4,3.7),2.3,2.55,"roof")
def stage2():  # openings: tall gable windows, boarded log openings, lean-to door
    W("E",MAIN,0.5,0.95,5.9,7.6); W("W",MAIN,0.5,0.95,5.9,7.6)   # tall upper window each gable end
    for t in (0.2,0.5,0.8):
        W("S",MAIN,t,0.9,3.6,5.0); W("N",MAIN,t,0.9,3.6,5.0)
        W("S",MAIN,t,0.95,1.1,2.6); W("N",MAIN,t,0.95,1.1,2.6)   # boarded/fire-gutted: dark accent
    D("E",(6.33,8.1,-2.2,3.5),0.5,0.95,0.1,2.1)
    W("S",(6.33,8.1,-2.2,3.5),0.5,0.8,1.0,2.0)
def stage3():  # refinement: log strips, halved cornering, X-braced timber frame, chimney
    for i in range(6):                                 # horizontal hewn-log strips
        band(MAIN,0.75+i*0.38,0.88+i*0.38,"accent",0.045)
    for (x,y) in [(-4.2,-2.49),(-4.2,3.78),(6.33,-2.49),(6.33,3.78)]:  # halved cornering log ends
        for i in range(4):
            B.box("accent",x-0.28,x+0.28,y-0.16,y+0.16,0.8+i*0.55,1.05+i*0.55)
    for face in "SN":                                  # X-bracing panels, long sides
        B.c=C(MAIN); a,b=edge(face,MAIN)
        for t in (0.2,0.5,0.8):
            for sgn in (-1,1):
                B.poly(a,b,t,1.5,[(-.5,3.15),( .5,5.15)] if sgn>0 else [(-.5,5.15),(.5,3.15)],"accent",0.07)
            B.poly(a,b,t,0.16,[(-.5,3.0),(.5,3.0),(.5,5.3),(-.5,5.3)],"accent",0.075)
    band(MAIN,2.95,3.15,"accent",0.06); band(MAIN,5.1,5.3,"accent",0.06)
    chimney(2.5,0.65,7.4,8.75,0.6)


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
