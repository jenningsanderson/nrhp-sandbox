#!/usr/bin/env python3
"""Bespoke rebuild from scratch: Cuthbert, D. H., House (95000536), 602 N. Ewing.
Written 2026-12-29 for tranche A; NOT copied from pipeline/manual/95000536.py
(old script read only as evidence docstring, plus index.yaml evidence and
nomination text/photos fetched sequentially to .cache-nrhp-text/photos).
Cuthbert House: 2.5-story Queen Anne red brick, slate foundation, hipped main + gable rear wing, full 2-story octagonal south bay, east porch spans front wraps SE to bay with pedimented entry gable, oval window angled NE corner, projecting gable dormer/balconet, angled front corners. Photos east/south/NE/west viewed.
Anchor (sculpt origin, county index.yaml anchor footprint ring vertex-mean):
lon -112.03236554285715, lat 46.59104094285714; GERS 301834de-2657-4572-9031-9a15a055e085;
verified=True. Footprint pts below are metres
east/north of that anchor. Stage: 1=massing/roof, 2=+openings/features/
materials, 3=+sculptor refinement. Candidate only: models-by-gers and
index.yaml untouched (judge/coordinator promotes)."""

REF="95000536"; NAME='Cuthbert, D. H., House'; GERS="301834de-2657-4572-9031-9a15a055e085"
ANCHOR_LON=-112.03236554285715; ANCHOR_LAT=46.59104094285714
PHI=60.2; OFF=(5.17, -9.0)
FOOTPRINT=[[10.66, 0.57], [-5.7, 9.82], [-10.21, 1.95], [-5.54, -0.69], [-5.05, -3.22], [5.17, -9.0]]
WALL=[0.5, 0.24, 0.18, 1]; ROOF=[0.36, 0.3, 0.26, 1]; ACCENT=[0.16, 0.24, 0.3, 1]; TEXTURE="brick"
EAVE=7.0; TOTAL=11.0
HEIGHT_NOTE='Eave 7.0/ridge 11.0 photo+10ft ceilings; ML 6.48/8.99 rejected. Local u along east front SSW-NNE, v to rear WNW; footprint uv front 0..11, rear wing to v18.8.'

def massing(s):

    s.block(0.4,10.6,0.0,11.7,7.0,("hip",11.0,4.0))             # main block (angled corners approx)
    s.block(1.88,10.92,11.7,18.79,6.2,("gable_v",9.2))          # rear wing, gable west
    s.foundation(0.35,10.65,-0.05,11.7,0.6)                  # slate foundation
    # octagonal south bay (u<0 end), two stories
    import math as _m
    bay=[(-1.9+1.9*_m.cos(_m.radians(a)),5.8+2.6*_m.sin(_m.radians(a))) for a in (90,45,0,-45,-90,-135,180,135)]
    s.poly_block(bay,7.0,roof_top=8.6)
    s.porch(0.0,11.03,-2.1,0.0,0.6,3.6,"S",[(0.7,-1.85),(3.2,-1.85),(5.8,-1.85),(8.4,-1.85),(10.6,-1.85)])  # front porch (v<0)
    s.porch(-2.1,0.4,0.0,5.8,0.6,3.6,"W",[(-1.85,0.7),(-1.85,3.0),(-1.85,5.2)])  # wrap to bay
    s.dormer(5.5,0.7,(0,-1),2.2,7.4,10.2,depth=2.4)             # projecting gable dormer/balconet front

def openings(s):

    s.door(fS(0.4,10.6,0.0),0.62,1.3,0.6,3.1)                   # wide doorway sidelights/transom approx
    s.wins(fS(0.4,10.6,0.0),[0.18,0.4,0.85],0.95,1.3,3.4)
    s.wins(fS(0.4,10.6,0.0),[0.25,0.5,0.75],0.9,4.3,6.4)
    s.opening(fS(0.4,10.6,0.0),0.5,1.5,4.3,6.4)                 # paired center upper
    s.opening(fE(10.6,0.0,11.7),0.12,0.75,2.2,3.1,kind="disc")  # oval window NE angled corner
    s.wins(fE(10.6,0.0,11.7),[0.45,0.75],0.9,1.3,3.4)
    s.wins(fE(10.6,0.0,11.7),[0.45,0.75],0.9,4.3,6.4)
    s.opening(fW(-3.8,3.2,8.4),0.5,1.0,1.3,3.4)                 # bay south windows (approx face)
    s.opening(fW(-3.8,3.2,8.4),0.5,1.0,4.3,6.4)
    s.wins(fN(1.88,10.92,18.79),[0.3,0.7],0.9,1.3,3.2)
    s.door(fN(1.88,10.92,18.79),0.5,1.05,0.6,2.9)               # west rear entrance
    s.wins(fW(0.4,0.0,11.7),[0.78,0.92],0.85,1.3,3.4)

def refinement(s):

    s.steps(fS(0.0,11.03,-2.1),0.62,2.0,0.6,3)
    s.box(4.9,6.9,-2.35,-1.7,3.6,4.15,"wall")                   # pedimented porch entry gable mass
    s.tri("roof",[(4.8,-2.4,4.15),(7.0,-2.4,4.15),(5.9,-2.4,4.95)])
    s.band(fS(0.4,10.6,0.0),3.65,3.9); s.band(fS(0.4,10.6,0.0),6.7,7.0)
    s.chimney(8.6,8.5,9.6,11.6,0.8)
    s.opening(fE(10.6,0.0,11.7),0.12,0.65,4.6,5.6)              # fixed square above oval


def judge_stage4(s):
    """Independent judge (did not sculpt) stage-4 largest-discrepancy fix.
    Common: wall material gets baseColorFactor=WALL4 with a light pattern
    texture (see main), so brick/bluestone/log/stone colour reads in the
    preview renderer and multiplies correctly in texture viewers; iter-3
    rendered every wall beige. Per-building overlay below."""

    s.box(-3.92,-3.7,4.75,6.85,1.3,3.4,"accent"); s.box(-3.92,-3.7,4.75,6.85,4.3,6.4,"accent")  # octagonal bay glazing
    s.box(4.65,6.35,-0.42,-0.05,4.18,4.36,"trim")  # balconet rail, front upper centre
    for cu in (4.8,5.5,6.2): s.box(cu-0.05,cu+0.05,-0.4,-0.08,3.65,4.2,"trim")
    s.opening(fE(10.6,0.0,11.7),0.12,1.05,2.05,3.25,kind="disc",mat="trim")  # oval window ring NE corner

WALL4=WALL

import argparse, math, sys
from pathlib import Path
HERE=Path(__file__).resolve().parent
REPO=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(REPO/"pipeline/manual")); sys.path.insert(0,str(REPO/"pipeline")); sys.path.insert(0,str(REPO/"pipeline"))
from sculpt_lib import FaceSculptor, face_transform, face_e, face_w, face_n, face_s, ModelSpec, cli_main
import footprints
FOOTPRINTS=[
 {'gersId':'301834de-2657-4572-9031-9a15a055e085','version':2,
  'outline':[[-112.0322262,46.5910461],[-112.03244,46.5911298],[-112.032499,46.5910586],[-112.0324379,46.5910347],[-112.0324315,46.5910118],[-112.032298,46.5909595],[-112.0322262,46.5910461]]},
]
footprints.use(FOOTPRINTS)
from manual_lib import Builder, plain_texture
import build_nrhp_models as bm

# faces: (a_uv, b_uv, outward_uv)
fE, fW, fN, fS = face_e, face_w, face_n, face_s
T, P3 = face_transform(PHI, OFF)


def build(stage):
    s=FaceSculptor(stage, FOOTPRINT, PHI, OFF)
    massing(s)
    if stage>=2: openings(s)
    if stage>=3: refinement(s)
    if stage>=4: judge_stage4(s)
    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL, HEIGHT_NOTE, photo_credit='NRHP nomination Photos PDF')
def main():
    cli_main(SPEC, build, HERE, choices=[1,2,3,4], description=__doc__,
             texture_from_stage=4, wall_color_from_stage=4,
             wall_color=WALL4, compact=False, catch_value_error=True, final_stage=4)
if __name__=="__main__": main()
