#!/usr/bin/env python3
"""Bespoke rebuild: Temple Emanu-El, Helena (02000724). Granite west front, buttressed square towers (onion domes removed, flat caps), keyhole+rose windows, 5-bay sides, hipped roof clipped gable east, stucco addition/garage east. Frame -29.7deg, footprint x[-22.57,10.2] y[-7.15,6.68]."""
import math, subprocess, sys
from pathlib import Path
HERE=Path(__file__).resolve().parent
REPO=HERE.parents[4]
sys.path.insert(0,str(REPO/"pipeline/manual")); sys.path.insert(0,str(REPO/"pipeline"))
from manual_lib import Builder, plain_texture
import build_nrhp_models as bm

REF="02000724"; NAME="Temple Emanu-El"; GERS="a1bba443-eab6-4fcb-8560-0017c169fe9c"
ANCHOR_LON=-112.03236787777777; ANCHOR_LAT=46.58981124444445  # sculpt origin (model-anchors.json, footprint ring vertex-mean)
PHI_DEG=-29.7  # local +x axis angle in plan (deg CCW from east); local +y = +x rotated +90
WALL=[0.55, 0.5, 0.44, 1]; ROOF=[0.2, 0.2, 0.22, 1]; ACCENT=[0.35, 0.2, 0.14, 1]; TEXTURE="stone"
EAVE=9.45; TOTAL=12.4
README=r"""# 02000724 Temple Emanu-El — sculpting candidate (rebuild from scratch)

515 N. Ewing St., Helena. Candidate only; models-by-gers/index untouched.

## Evidence (index.yaml + old docstring)
- "imposing rectangular structure eighty-five feet by forty feet";
  "distinctive keyhole windows and a subtly pointed arch over the entry";
  "original sanctuary rose to a height of thirty feet".
- "facade is of locally quarried granite trimmed in gray and red sandstone. The sides
  are of porphyry and gray sandstone" (single wall material; trim banding suggests it).
- "asphalt-shingled, hipped roof features a clipped gable end at the rear (east)";
  west front "large, arched entry flanked by buttressed square towers", each tower
  keyhole + rose window on front and outer side.
- Copper onion domes to 70 ft "removed during the historic period" — deliberately NOT
  modeled; flat tower caps as in nomination photos.
- "north and south elevations each contain five bays, separated by squared, decorative
  buttresses"; east concrete-block addition + garage, stuccoed, pre-1953.

## Materials
Granite/porphyry stone texture, sandstone trim, red-brown stained-glass accent,
dark asphalt roof.

## Anchor / footprint
GERS a1bba443-eab6-4fcb-8560-0017c169fe9c, anchor (-112.0323679, 46.5898112) verified.
Frame -29.7 deg (long axis WNW-ESE); footprint local x[-22.57,10.2] y[-7.15,6.68].
Main block + towers west, addition/garage east inside footprint. Heights inferred:
eave 9.45, ridge 12.4, towers 11.9 (30-ft sanctuary + photo proportions; ML 5.88
rejected as eave, flagged).

## Stages / improvements
1. Massing: sanctuary hip roof + clipped gable, twin towers flat caps, east addition.
2. Openings: arched entry/window, keyhole+rose on towers, 5-bay sides x3 levels, dormer.
3. Refinement: side buttresses, sandstone banding/cornices, tower corner buttresses, steps.

## Gaps
Keyhole profile approximated with arch; stained glass flat; Hebrew inscription
(removed 1930s) and cornerstone date not modeled; addition/garage split approximate;
metal rear stair simplified.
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


MAIN=(-19.5,4.9,-6.1,6.1)     # sanctuary block (text 85x40ft=25.9x12.2)
TW1=(-22.5,-19.5,3.4,6.7); TW2=(-22.5,-19.5,-6.7,-3.4)  # buttressed square towers, west front
ADD=(4.9,10.2,-4.6,1.8)       # east stucco addition + garage (merged footprint)
def stage1():  # massing
    walls(MAIN,0,9.45)
    B.hip(MAIN[0],MAIN[1],MAIN[2],MAIN[3],9.45,12.4,4.5,over=0.4)
    B.gable(1.5,5.1,-6.1,6.1,9.45,12.0,axis="x",over=0.3)  # clipped gable rear (east) approx
    for tw in (TW1,TW2):
        walls(tw,0,11.9); slab((tw[0]-0.2,tw[1]+0.2,tw[2]-0.2,tw[3]+0.2),11.9,12.15,"roof")  # flat caps, domes removed
    walls(ADD,0,4.6); slab((ADD[0]-0.15,ADD[1]+0.15,ADD[2]-0.15,ADD[3]+0.15),4.6,4.85,"roof")
def stage2():  # openings: pointed-arch entry, keyhole+rose towers, 5-bay sides
    D("W",MAIN,0.5,2.0,0.4,4.6,double=True)
    W("W",MAIN,0.5,2.6,4.8,7.8,"arch")            # large arched window above entry
    for tw,side in ((TW1,"N"),(TW2,"S")):
        W("W",tw,0.5,1.15,4.6,8.2,"arch")         # keyhole window (arch approx)
        W("W",tw,0.5,1.35,8.9,10.25,"disc")       # rose above
        W(side,tw,0.5,1.15,4.6,8.2,"arch"); W(side,tw,0.5,1.35,8.9,10.25,"disc")
        W("W",tw,0.5,0.8,1.0,3.2,"arch")
    for face in "NS":                              # five bays each side
        for i in range(5):
            t=0.12+i*0.19
            W(face,MAIN,t,1.25,4.4,8.3,"arch")    # arched second level
            W(face,MAIN,t,1.05,1.2,3.6,"arch")    # first level
            W(face,MAIN,t,0.9,0.25,1.0)           # basement
    dormer("W",MAIN,0.5,1.5,9.5,11.6)             # pediment dormer between towers (approx)
    W("E",ADD,0.3,1.0,1.2,3.2); W("S",ADD,0.5,2.4,0.1,3.0)  # garage opening approx
    D("N",ADD,0.6,1.0,0.1,2.4)
def stage3():  # refinement: buttresses, sandstone banding, tower corner buttresses
    for face in "NS":
        for i in range(6):                         # squared decorative buttresses between bays
            x=MAIN[0]+(MAIN[1]-MAIN[0])*(0.025+i*0.19)
            y=MAIN[3] if face=="N" else MAIN[2]
            B.box("wall",x-0.32,x+0.32,y-0.35,y+0.35,0,8.6)
    band(MAIN,3.85,4.15,"trim",0.08); band(MAIN,8.9,9.45,"trim",0.12)  # sandstone bands/cornice
    for tw in (TW1,TW2):
        band(tw,3.85,4.15,"trim",0.08); band(tw,11.2,11.9,"trim",0.14)
        for (x,y) in [(tw[0],tw[2]),(tw[0],tw[3])]:  # west corner buttresses
            B.box("wall",x-0.45,x+0.25,y-0.35,y+0.35,0,9.5)
    stairs("W",MAIN,0.5,2.6,0.4,3)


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
