#!/usr/bin/env python3
"""Bespoke rebuild: Kluge House, Helena (70000358). Silesian hewn-log + half-timber brick infill, wood-shake gable. Evidence index+docstring. Footprint 10.53x6.28 rotated 33.9deg, local x(NE)[-4.2,6.33] y(NW)[-2.49,3.78]; PROVISIONAL low-confidence match; NE lean-to excluded from footprint, built proud."""
import math, subprocess, sys
from pathlib import Path
HERE=Path(__file__).resolve().parent
REPO=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(REPO/"pipeline/manual")); sys.path.insert(0,str(REPO/"pipeline"))
from sculpt_lib import rect_helpers, ModelSpec, write_model, run_rect_stages
import footprints
FOOTPRINTS=[
 {'gersId':'95eeca2a-095b-43b9-9284-6133eba8870c','version':1,
  'outline':[[-112.048,46.581013],[-112.047886,46.581066],[-112.047932,46.581112],[-112.048046,46.58106],[-112.048,46.581013]]},
]
footprints.use(FOOTPRINTS)
from manual_lib import Builder, plain_texture
import build_nrhp_models as bm

REF="70000358"; NAME="Kluge House"; GERS="95eeca2a-095b-43b9-9284-6133eba8870c"
ANCHOR_LON=-112.0479728; ANCHOR_LAT=46.5810528  # sculpt origin (county index.yaml anchor, footprint ring vertex-mean)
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
C, edge, walls, band, slab, W, D, stairs, cyl, porch, dormer, chimney = rect_helpers(lambda: B)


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

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL, 'See sculpting README.md; candidate rebuild, not yet published to models-by-gers/index.', photo_credit='NRHP nomination (see README.md)')
def write(stage, slug):
    return write_model(SPEC, build(stage).g, HERE, slug, stage=stage)

if __name__=="__main__":
    run_rect_stages(REF, NAME, HERE, REPO, (1,2,3), 3, write, readme=README)
