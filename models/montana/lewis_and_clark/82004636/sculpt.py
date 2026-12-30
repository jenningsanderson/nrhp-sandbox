#!/usr/bin/env python3
"""Bespoke rebuild from scratch: Morris Silverman House, Helena (82004636). Evidence: index.yaml + old manual script docstring only (1980 appearance; 1935-lost chimneys/cresting not restored). Local x=east/front, y=north, frame -31.3deg to Rodney St; footprint local x[-10.85,5.08] y[-5.45,8.35] incl. porch/turret; main block 12.2x9.2m = text approx 40x30ft. Anchor: county-index anchor sculpt origin."""
import math, subprocess, sys
from pathlib import Path
HERE=Path(__file__).resolve().parent
REPO=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(REPO/"pipeline/manual")); sys.path.insert(0,str(REPO/"pipeline"))
from sculpt_lib import rect_helpers, ModelSpec, write_model, run_rect_stages
import footprints
FOOTPRINTS=[
 {'gersId':'900044ba-8465-4e32-a152-5e3bde05721c','version':2,
  'outline':[[-112.032485,46.5888897],[-112.0325702,46.5887927],[-112.0324546,46.5887473],[-112.0324511,46.5887365],[-112.0324354,46.5887285],[-112.0324225,46.5887261],[-112.0324068,46.5887285],[-112.0323951,46.5887365],[-112.0323753,46.5887606],[-112.0323589,46.5887558],[-112.0323332,46.5887874],[-112.0323443,46.5887923],[-112.032318,46.5888252],[-112.032485,46.5888897]]},
]
footprints.use(FOOTPRINTS)
from manual_lib import Builder, plain_texture
import build_nrhp_models as bm

REF="82004636"; NAME="Silverman, Morris, House"; GERS="900044ba-8465-4e32-a152-5e3bde05721c"
ANCHOR_LON=-112.03241681428571; ANCHOR_LAT=46.58877834285715  # sculpt origin (county index.yaml anchor, footprint ring vertex-mean)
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
GERS 900044ba-8465-4e32-a152-5e3bde05721c. Sculpt origin = county index.yaml anchor anchor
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
C, edge, walls, band, slab, W, D, stairs, cyl, porch, dormer, chimney = rect_helpers(lambda: B)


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

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL, 'See sculpting README.md; candidate rebuild, not yet published to models-by-gers/index.', photo_credit='NRHP nomination (see README.md)')
def write(stage, slug):
    return write_model(SPEC, build(stage).g, HERE, slug, stage=stage)

if __name__=="__main__":
    run_rect_stages(REF, NAME, HERE, REPO, (1,2,3), 3, write, readme=README)
