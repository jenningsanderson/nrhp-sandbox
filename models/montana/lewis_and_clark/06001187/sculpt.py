#!/usr/bin/env python3
"""Bespoke rebuild: Spalding-Gunn House, Helena (06001187). TEXT ONLY (Photos placeholder). Queen Anne brick/granite 1st, channel siding 2nd, hipped central roof, pedimented gabled bays N/E/W, NE hipped bay tower, front porch 4 turned columns. Frame -7.9deg, footprint x[-5.57,5.14] y[-9.19,11.17] merges house/porch/rear addition/likely NW garage (omitted)."""
import math, subprocess, sys
from pathlib import Path
HERE=Path(__file__).resolve().parent
REPO=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(REPO/"pipeline/manual")); sys.path.insert(0,str(REPO/"pipeline"))
from sculpt_lib import rect_helpers, ModelSpec, write_model, run_rect_stages
import footprints
FOOTPRINTS=[
 {'gersId':'b494e79f-556e-48d7-9cb5-3283f9978dca','version':2,
  'outline':[[-112.0447332,46.5895304],[-112.0448043,46.5895372],[-112.0448351,46.5893837],[-112.0447976,46.5893801],[-112.0448034,46.5893512],[-112.0447022,46.5893416],[-112.0446955,46.589375],[-112.0447206,46.5893773],[-112.044697,46.5894954],[-112.0447332,46.5895304]]},
]
footprints.use(FOOTPRINTS)
from manual_lib import Builder, plain_texture
import build_nrhp_models as bm

REF="06001187"; NAME="Spalding--Gunn House"; GERS="b494e79f-556e-48d7-9cb5-3283f9978dca"
ANCHOR_LON=-112.04475221; ANCHOR_LAT=46.58943023  # sculpt origin (county index.yaml anchor, footprint ring vertex-mean)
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
C, edge, walls, band, slab, W, D, stairs, cyl, porch, dormer, chimney = rect_helpers(lambda: B)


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

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL, 'See sculpting README.md; candidate rebuild, not yet published to models-by-gers/index.', photo_credit='NRHP nomination (see README.md)')
def write(stage, slug):
    return write_model(SPEC, build(stage).g, HERE, slug, stage=stage)

if __name__=="__main__":
    run_rect_stages(REF, NAME, HERE, REPO, (1,2,3), 3, write, readme=README)
