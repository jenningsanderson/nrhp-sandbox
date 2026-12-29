#!/usr/bin/env python3
"""Bespoke rebuild: Wick-Seiler House, Helena (00000873). FOOTPRINT MISMATCH: index GERS is a garage rectangle 22m south; house footprint GERS 1adbf887 not in anchor registry, so candidate rooted on index anchor with inferred square-plan dims, flagged unverified. Evidence index+docstring."""
import math, subprocess, sys
from pathlib import Path
HERE=Path(__file__).resolve().parent
REPO=HERE.parents[4]
sys.path.insert(0,str(REPO/"pipeline/manual")); sys.path.insert(0,str(REPO/"pipeline"))
from manual_lib import Builder, plain_texture
import build_nrhp_models as bm

REF="00000873"; NAME="Wick--Seiler House"; GERS="9ea0efbd-3ad6-4412-86c1-479ae23f4e7f"
ANCHOR_LON=-112.028143; ANCHOR_LAT=46.5892668  # sculpt origin (model-anchors.json, footprint ring vertex-mean)
PHI_DEG=0  # local +x axis angle in plan (deg CCW from east); local +y = +x rotated +90
WALL=[0.45, 0.52, 0.46, 1]; ROOF=[0.28, 0.25, 0.22, 1]; ACCENT=[0.13, 0.25, 0.18, 1]; TEXTURE="stucco"
EAVE=7.0; TOTAL=8.6
README=r"""# 00000873 Wick--Seiler House — sculpting candidate (rebuild from scratch)

729 11th Ave., Helena. Candidate only; models-by-gers/index untouched.

## Evidence (index.yaml + old docstring)
- "two-story, stucco-clad brick residence with a low, hipped, shake-shingled roof";
  one-story kitchen south, enclosed shed-roofed rear porch.
- "plain cornice band below the wide boxed eaves. Dentils accent the cornice";
  "primary windows are tall, arched one-over-one and double hung, both paired and singly".
- "square one-story bay with four windows on the north facade and a two-story projection
  of the south half of the east facade"; two hip-roof porches, "solid brick balustrades
  and heavy square wooden support posts", "small pediment with king's post Stick-style
  detailing"; "gray-green with sand and dark green trim"; ten-foot ceilings.
- "two-story section of the south elevation is flat and planar with no windows" (kept blank).
- 1932 garage: clapboard, gable, trifold doors east, contributing (modeled SE).

## Materials
Gray-green stucco (plain texture), sand trim, dark-green accent, dark shake roof;
brick balustrades approximated with roof material (writer limit).

## Anchor / footprint — MISMATCH, unverified
Index GERS 9ea0efbd-3ad6-4412-86c1-479ae23f4e7f is a 9.18x8.62 m garage rectangle at
516 N. Raleigh, 22 m south of the house; anchor (-112.028143, 46.5892668) is marked
verified=False in model-anchors.json. House footprint GERS 1adbf887-387f-498d-a7df-
2631feae4226 (OSM w833401334) is not in the anchor registry / local cache, so this
candidate is rooted on the index anchor with inferred square-plan dimensions
(main 10x10 m). Coordinator must rematch and re-anchor before publishing. Heights:
eave 7.0 / hip top 8.6 from ten-foot ceilings + photo ratio (ML 4.58/4.90 rejected).

## Stages / improvements
1. Massing: main hip block, north bay, east projection, kitchen leg, garage.
2. Openings: arched windows, hip porches, doors, trifold garage doors.
3. Refinement: dentil cornice, brick balustrades, king-post pediments, west chimney.

## Gaps
Dimensions inferred (no house footprint available); kitchen/porch/garage zone split
inferred; stenciled window insets and wrought-iron fence not modeled.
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


MAIN=(-5.0,5.0,-1.0,9.0)     # square-plan main block (inferred dims, see README)
NBAY=(-1.6,1.6,9.0,10.6)     # square one-story bay, north facade
EPROJ=(5.0,6.6,-1.0,4.0)     # two-story projection, south half of east facade
KITCH=(-3.5,2.5,-6.5,-1.0)   # one-story kitchen south + enclosed shed porch
GAR=(3.2,8.4,-8.6,-3.4)      # 1932 clapboard garage SE (contributing)
def stage1():  # massing
    walls(MAIN,0,7.0); B.hip(MAIN[0],MAIN[1],MAIN[2],MAIN[3],7.0,8.6,2.6,over=0.55)
    walls(NBAY,0,3.4); B.hip(NBAY[0],NBAY[1],NBAY[2],NBAY[3],3.4,4.3,0.9,over=0.3)
    walls(EPROJ,0,7.0); B.hip(EPROJ[0],EPROJ[1],EPROJ[2],EPROJ[3],7.0,8.2,1.0,over=0.4)
    walls(KITCH,0,3.2); slab((KITCH[0]-0.2,KITCH[1]+0.2,KITCH[2]-0.2,KITCH[3]+0.2),3.2,3.45,"roof")
    walls(GAR,0,2.9); B.gable(GAR[0],GAR[1],GAR[2],GAR[3],2.9,4.6,axis="x",over=0.3)
def stage2():  # openings: tall arched 1/1 windows, porches, doors
    for t in (0.25,0.75):
        W("N",MAIN,t,1.0,4.2,6.5,"arch")
    for t in (0.25,0.5,0.75): W("N",NBAY,t,0.85,0.9,2.9,"arch")  # bay: four windows (3N+side approx)
    W("E",NBAY,0.5,0.85,0.9,2.9,"arch")
    for t in (0.3,0.7):
        W("E",EPROJ,t,1.0,0.9,3.1,"arch"); W("E",EPROJ,t,1.0,4.2,6.5,"arch")
    W("E",MAIN,0.82,0.95,0.9,3.1,"arch"); W("E",MAIN,0.82,0.8,4.4,6.2,"arch")
    # south two-story wall windowless per text; west pair upper + single lower
    for t in (0.3,0.55): W("W",MAIN,t,0.95,4.2,6.5,"arch")
    W("W",MAIN,0.4,0.95,0.9,3.1,"arch"); W("W",MAIN,0.85,0.7,2.2,3.2)
    W("S",KITCH,0.35,0.9,1.0,2.5); D("S",KITCH,0.75,0.95,0.1,2.3)
    porch((-5.0,-2.6,7.2,9.0),0.5,3.5,"N",posts=2,hip=True,rail=False)   # NW hip porch recess
    porch((5.0,6.6,4.0,7.4),0.5,3.5,"E",posts=2,hip=True,rail=False)     # east hip porch recess
    D("N",MAIN,0.12,1.1,0.5,2.8); D("E",MAIN,0.62,1.1,0.5,2.8)
    for t in (0.25,0.5,0.75): W("E",GAR,t,1.3,0.1,2.4)   # trifold doors east
def stage3():  # refinement: dentil cornice band, brick balustrades, king-post pediments, chimney
    band(MAIN,6.55,7.0,"trim",0.14)
    for i in range(28):  # dentils under wide boxed eaves (north+east)
        x=-4.8+i*0.36; B.box("trim",x,x+0.16,8.98,9.14,6.35,6.55)
        y=-0.8+i*0.36
        if y<8.8: B.box("trim",4.98,5.14,y,y+0.16,6.35,6.55)
    slab((-5.0,-2.6,8.75,9.0),0.5,1.35,"roof")           # solid brick balustrade approx (roof mat)
    slab((6.35,6.6,4.0,7.4),0.5,1.35,"roof")
    B.gable(-4.6,-3.0,8.2,9.15,3.9,4.6,axis="y",over=0.1)  # king-post pediment, NW porch
    B.gable(5.6,6.75,5.0,6.4,3.9,4.6,axis="x",over=0.1)    # east porch pediment
    chimney(-5.15,4.0,0,9.0,0.75)                        # west chimney bisecting elevation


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
