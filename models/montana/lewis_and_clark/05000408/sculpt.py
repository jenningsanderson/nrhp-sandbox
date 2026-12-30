#!/usr/bin/env python3
"""Bespoke rebuild: Armitage House, Helena (05000408). Two-story wood-frame, gabled north front/hipped rear, protruding gabled bays N/E/W, large porch 4 square columns 3 bays west enclosed, balcony. Footprint x[-5.09,4.79] y[-7.84,6.32]; porch not in footprint, built proud north."""
import math, subprocess, sys
from pathlib import Path
HERE=Path(__file__).resolve().parent
REPO=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(REPO/"pipeline/manual")); sys.path.insert(0,str(REPO/"pipeline"))
from sculpt_lib import rect_helpers, ModelSpec, write_model, run_rect_stages
import footprints
FOOTPRINTS=[
 {'gersId':'ab334da4-b814-4b84-8ddb-99f58ac975d3','version':2,
  'outline':[[-112.0209718,46.5844038],[-112.0210382,46.5844034],[-112.021038,46.5843945],[-112.0210717,46.5843943],[-112.021071,46.5843465],[-112.0210857,46.5843464],[-112.0210851,46.5843075],[-112.0210708,46.5843076],[-112.0210703,46.5842757],[-112.0209643,46.5842765],[-112.0209649,46.5843175],[-112.0209566,46.5843176],[-112.0209571,46.584352],[-112.020971,46.5843519],[-112.0209718,46.5844038]]},
]
footprints.use(FOOTPRINTS)
from manual_lib import Builder, plain_texture
import build_nrhp_models as bm

REF="05000408"; NAME="Armitage, Joshua and Martha, House"; GERS="ab334da4-b814-4b84-8ddb-99f58ac975d3"
ANCHOR_LON=-112.02101922; ANCHOR_LAT=46.5843466  # sculpt origin (county index.yaml anchor, footprint ring vertex-mean)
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
C, edge, walls, band, slab, W, D, stairs, cyl, porch, dormer, chimney = rect_helpers(lambda: B)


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

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL, 'See sculpting README.md; candidate rebuild, not yet published to models-by-gers/index.', photo_credit='NRHP nomination (see README.md)')
def write(stage, slug):
    return write_model(SPEC, build(stage).g, HERE, slug, stage=stage)

if __name__=="__main__":
    run_rect_stages(REF, NAME, HERE, REPO, (1,2,3), 3, write, readme=README)
