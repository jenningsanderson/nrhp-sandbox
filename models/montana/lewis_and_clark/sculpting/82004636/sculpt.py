#!/usr/bin/env python3
"""Bespoke rebuild from scratch: Morris Silverman House, Helena (82004636). Evidence: index.yaml + old manual script docstring only (1980 appearance; 1935-lost chimneys/cresting not restored). Local x=east/front, y=north, frame -31.3deg to Rodney St; footprint local x[-10.85,5.08] y[-5.45,8.35] incl. porch/turret; main block 12.2x9.2m = text approx 40x30ft. Anchor: model-anchors sculpt origin."""
import math, subprocess, sys
from pathlib import Path
HERE=Path(__file__).resolve().parent
REPO=HERE.parents[4]
sys.path.insert(0,str(REPO/"pipeline/manual")); sys.path.insert(0,str(REPO/"pipeline"))
from manual_lib import Builder, plain_texture
import build_nrhp_models as bm

REF="82004636"; NAME="Silverman, Morris, House"; GERS="900044ba-8465-4e32-a152-5e3bde05721c"
ANCHOR_LON=-112.03241681428571; ANCHOR_LAT=46.58877834285715  # sculpt origin (model-anchors.json, footprint ring vertex-mean)
PHI_DEG=-31.3  # local +x axis angle in plan (deg CCW from east); local +y = +x rotated +90
WALL=[0.55, 0.27, 0.2, 1]; ROOF=[0.16, 0.15, 0.16, 1]; ACCENT=[0.1, 0.14, 0.18, 1]; TEXTURE="brick"
EAVE=7.0; TOTAL=11.2
README=r"""# 82004636 Silverman, Morris, House — sculpting candidate (rebuild from scratch)

412 N. Rodney St., Helena. Candidate only: `models-by-gers/` and county `index.yaml` untouched.

## Evidence (index.yaml + old manual script docstring only)
- "three-storied dwelling of brick and frame construction"; "approximately thirty feet wide
  and forty feet long, and faces east"; "three-storied turret occupies the southeast corner".
- "first two stories are made of brick, while the third floor, with a steeply pitched gabled
  roof, has wooden dormers on the north, east and south sides".
- Porch across east front, around turret, halfway back on south; "pairs of thick round
  pillars and fan-shaped brackets"; fan-shaped pediment above front steps; second-floor
  porch over entry topped by third-floor porch.
- "north side has only five windows, while the east and south sides have a total of
  twenty-seven" (modeled approximately; north kept sparse).
- 1980 appearance: 1935-lost tall paneled chimneys, cresting, finials, turret ornament
  NOT restored (ca.1890 photo is an earlier epoch).
- Sources: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82004636.pdf and Photos PDF.

## Materials / palette
Red brick lower two stories (brick texture), dark shingle steep roof + turret cone,
granite/cream trim, dark accent glass/porch wood. No photo textures.

## Anchor / footprint
GERS 900044ba-8465-4e32-a152-5e3bde05721c. Sculpt origin = model-anchors.json anchor
(-112.0324168, 46.5887783), verified. Local frame x=east/front at -31.3 deg in plan;
footprint local x[-10.85,5.08] y[-5.45,8.35] incl. porch/turret. Main block inset to
12.2x9.2 m (text 40x30 ft); porch/turret account for excess, labeled. North footprint
tail (y to 8.35) not built as mass — unexplained by evidence, flagged.

## Stages / improvements
1. Massing: brick block, steep gable, SE turret+cone, porch decks.
2. Openings/features: wrap porches, stacked entry porches, dormers N/E/S, door+steps,
   window rhythm (sparse north).
3. Refinement: granite bands, fan pediment disc, paired round pillars, turret stained-
   glass panels, lattice-base band, chimney.

## Gaps
Heights photo-estimated (cornice 7.0, ridge 10.9, turret cap 11.2; Overture 6.13 below
two brick stories). Stained glass flat panels; stick-and-ball/fan brackets simplified;
east+south window count approximate vs text 27; dormer cheeks simplified.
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


MAIN=(-9.6,2.6,-4.6,4.6)   # 12.2 x 9.2 m, text approx 40x30 ft, faces east (+x)
TUR=(3.1,-4.1)             # three-story turret, southeast corner
def stage1():  # massing: brick 2 stories, steep gabled third floor, turret, wrap porch volume
    walls(MAIN,0,7.0)
    B.gable(MAIN[0],MAIN[1],MAIN[2],MAIN[3],7.0,10.9,axis="x",over=0.35)
    cyl(TUR[0],TUR[1],1.65,0,8.6,"wall",cone_h=2.6)
    slab((2.6,5.0,-4.6,4.6),0,0.55,"trim")          # east porch deck
    slab((-3.0,2.6,-6.1,-4.6),0,0.55,"trim")        # south wrap, halfway back
def stage2():  # openings/features: porches, stacked entry porches, dormers, windows (N sparse, E/S many)
    porch((2.6,5.0,-4.6,4.6),0.55,3.55,"E",posts=6,rail=False)
    porch((-3.0,2.6,-6.1,-4.6),0.55,3.55,"S",posts=5,rail=False)
    slab((2.6,4.6,-1.3,1.3),3.7,3.85,"trim")        # second-floor porch over entry
    for y in (-1.1,1.1): B.column(4.4,y,3.85,6.5,0.10)
    slab((2.6,4.6,-1.3,1.3),6.5,6.65,"roof")
    B.gable(2.6,4.6,-1.3,1.3,6.65,8.2,axis="x",over=0.15)  # third-floor porch gable
    D("E",MAIN,0.5,1.3,0.55,2.9,double=True); stairs("E",(2.6,5.0,-4.6,4.6),0.5,2.2,0.55,3)
    for t in (0.18,0.82):
        W("E",MAIN,t,1.0,0.9,2.9); W("E",MAIN,t,1.0,4.1,6.1)
    for t in (0.15,0.38,0.62,0.85):
        W("S",MAIN,t,1.0,0.9,2.9); W("S",MAIN,t,1.0,4.1,6.1)
    for t in (0.25,0.55,0.85): W("N",MAIN,t,0.9,4.1,6.1)   # north: only five total
    for t in (0.4,0.7): W("N",MAIN,t,0.9,0.9,2.9)
    for t in (0.2,0.5,0.8): W("W",MAIN,t,0.9,1.2,2.9); W("W",MAIN,t,0.9,4.1,6.1)
    dormer("E",MAIN,0.5,1.3,7.1,9.3); dormer("N",MAIN,0.35,1.3,7.1,9.3)
    dormer("N",MAIN,0.7,1.3,7.1,9.3); dormer("S",MAIN,0.5,1.3,7.1,9.3)
def stage3():  # refinement: granite lintel bands, fan pediment, paired pillars, stained glass, lattice base
    band(MAIN,3.35,3.55,"trim",0.05); band(MAIN,6.75,7.0,"trim",0.09)
    B.disc("E",MAIN,0.5,1.15,5.2,"accent",ring=True) if False else None
    # fan-shaped pediment above front steps (half-disc panel on porch roof edge)
    B.c=C(MAIN); a,b=edge("E",(2.6,5.0,-4.6,4.6)); B.disc(a,b,0.5,1.9,3.95,"trim",off=0.10,seg=14)
    for y in (-4.2,-1.6,1.6,4.2):  # paired thick round pillars
        B.column(4.85,y-0.22,0.55,3.55,0.14); B.column(4.85,y+0.22,0.55,3.55,0.14)
    for x in (-2.6,0.2,2.4):
        B.column(x-0.22,-5.95,0.55,3.55,0.14); B.column(x+0.22,-5.95,0.55,3.55,0.14)
    # turret stained-glass ellipse (east) / diamond (south), flat panels labeled in README
    cyl(TUR[0]+1.62,TUR[1],0.28,4.4,5.9,"accent"); cyl(TUR[0],TUR[1]-1.62,0.28,4.4,5.9,"accent")
    for lvl in (1.0,4.2):
        cyl(TUR[0]+1.60,TUR[1],0.34,lvl,lvl+1.7,"accent")
        cyl(TUR[0]+1.13,TUR[1]-1.13,0.34,lvl,lvl+1.7,"accent")
    band((2.6,5.0,-4.6,4.6),0.08,0.5,"accent",0.03)  # latticed porch base (dark band)
    chimney(-6.5,0,9.2,11.0,0.8)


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
