#!/usr/bin/env python3
"""Bespoke rebuild from scratch: Murphy, John T., House (84002495), 418 N. Benton Ave..
Written 2026-12-29 for tranche A; NOT copied from pipeline/manual/84002495.py
(old script read only as evidence docstring, plus index.yaml evidence and
nomination text/photos fetched sequentially to .cache-nrhp-text/photos).
Murphy House: 1.5-story intersecting-gable front (east), full 2-story rear west, wrap porch east+south paired Doric columns, rubble foundation, shed dormer south slope, south fixed-glass bay, hipped kitchen addition + exterior chimney west. Photos east/north/south/west viewed.
Anchor (sculpt origin, county index.yaml anchor footprint ring vertex-mean):
lon -112.0416742, lat 46.591055788888895; GERS 1fabe462-4751-414e-9a25-9f5a03c8ddca;
verified=True. Footprint pts below are metres
east/north of that anchor. Stage: 1=massing/roof, 2=+openings/features/
materials, 3=+sculptor refinement. Candidate only: models-by-gers and
index.yaml untouched (judge/coordinator promotes)."""

REF="84002495"; NAME='Murphy, John T., House'; GERS="1fabe462-4751-414e-9a25-9f5a03c8ddca"
ANCHOR_LON=-112.0416742; ANCHOR_LAT=46.591055788888895
PHI=0; OFF=(0, 0)
FOOTPRINT=[[-8.07, 0.96], [-13.55, 0.95], [-13.53, -7.32], [11.3, -7.27], [11.29, -2.18], [14.37, -2.17], [14.35, 8.05], [-8.09, 8.0]]
WALL=[0.86, 0.83, 0.74, 1]; ROOF=[0.3, 0.27, 0.24, 1]; ACCENT=[0.16, 0.24, 0.3, 1]; TEXTURE="clapboard"
EAVE=4.2; TOTAL=7.4
HEIGHT_NOTE='Front ridge 7.4m (index total 7.39); rear flattened ridge 7.1m; 1.5+2 stories, photo proportion.'

def massing(s):

    s.block(-13.53,0.5,-7.32,0.95,5.6,("gable_u",7.1))          # rear 2-story west
    s.block(0.5,12.2,-7.27,8.05,4.2,("gable_u",7.4))            # front 1.5-story
    s.roof(7.5,12.2,-1.0,8.05,4.2,("gable_v",7.0))              # cross gable north-east
    s.foundation(-13.53,12.2,-7.35,8.08,0.55)                 # rubble foundation
    s.porch(12.2,14.37,-2.17,8.05,0.55,3.1,"E",[(14.05,-1.6),(14.05,0.6),(14.05,0.95),(14.05,3.4),(14.05,3.75),(14.05,6.2),(14.05,7.6)])
    s.porch(2.0,14.37,-7.27,-5.1,0.55,3.0,"S",[(3.0,-6.95),(6.0,-6.95),(9.0,-6.95),(12.0,-6.95),(14.05,-6.95)])
    s.block(-15.2,-13.53,-5.5,0.5,3.4,("hip",5.0,1.6))          # kitchen addition west (beyond fp, text)
    s.dormer(6.0,-4.6,(0,-1),3.4,4.7,6.3,depth=1.8,kind="shed") # 1940s shed dormer south slope

def openings(s):

    s.door(fE(12.2,-2.17,8.05),0.32,1.5,0.55,2.75,double=True)  # main double door east
    s.door(fS(2.0,12.2,-5.1),0.85,1.0,0.55,2.6)                 # second front entry south
    s.wins(fE(12.2,-2.17,8.05),[0.62,0.85],0.95,1.15,2.95)
    s.wins(fS(0.5,12.2,-7.27),[0.18,0.42,0.66],0.95,1.15,2.95) # south 2/2 sash (bay below in refinement)
    s.wins(fN(0.5,12.2,8.05),[0.2,0.45,0.7,0.9],0.95,1.15,2.95)
    s.wins(fN(-13.53,0.5,0.95),[0.25,0.55,0.85],0.9,3.9,5.3)   # rear upper north
    s.wins(fS(-13.53,0.5,-7.32),[0.2,0.5,0.8],0.95,1.1,2.8)
    s.wins(fS(-13.53,0.5,-7.32),[0.2,0.5,0.8],0.9,3.9,5.3)
    s.wins(fW(-13.53,-7.32,0.95),[0.35,0.7],0.9,1.2,2.8)
    s.door(fW(-15.2,-5.5,0.5),0.5,1.0,0.15,2.4)                 # back door west
    s.opening(fE(12.2,-2.17,8.05),0.32,1.1,4.6,6.1)             # east gable paired attic (single wide)
    s.wins(fN(7.5,12.2,8.05),[0.35,0.65],0.8,4.5,5.8)

def refinement(s):

    s.steps(fE(14.37,-2.17,8.05),0.32,2.2,0.55,3)               # wide wooden stairs east
    s.box(4.2,7.4,-7.9,-7.27,0.55,3.1,"wall")                   # south fixed-glass bay
    s.opening(fS(4.2,7.4,-7.9),0.5,2.4,1.0,2.8)
    s.chimney(-15.55,-2.5,0,6.2,0.8)                            # exterior chimney west wall
    s.chimney(-4.0,-3.2,6.2,8.0,0.65)
    s.band(fE(12.2,-2.17,8.05),3.95,4.2); s.band(fS(0.5,12.2,-7.27),3.95,4.2)
    s.box(10.6,12.2,6.4,8.05,3.15,3.3,"trim")                    # north balcony slab


def judge_stage4(s):
    """Independent judge (did not sculpt) stage-4 largest-discrepancy fix.
    Common: wall material gets baseColorFactor=WALL4 with a light pattern
    texture (see main), so brick/bluestone/log/stone colour reads in the
    preview renderer and multiplies correctly in texture viewers; iter-3
    rendered every wall beige. Per-building overlay below."""

    # ridge caps separate intersecting gables that merged into one slab in iter-3
    s.box(0.5,12.2,0.24,0.54,7.32,7.52,"trim"); s.box(-13.53,0.5,-3.34,-3.04,7.02,7.22,"trim")
    s.box(9.7,10.0,-1.0,8.05,6.92,7.12,"trim")
    s.wins(fE(12.2,-2.17,8.05),[0.27,0.37],0.55,4.6,6.1)  # paired attic, was single wide
    s.box(5.35,6.65,-4.78,-4.58,5.0,6.0,"accent")  # shed-dormer glazing south slope

WALL4=WALL

import argparse, math, sys
from pathlib import Path
HERE=Path(__file__).resolve().parent
REPO=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(REPO/"pipeline/manual")); sys.path.insert(0,str(REPO/"pipeline")); sys.path.insert(0,str(REPO/"pipeline"))
from sculpt_lib import FaceSculptor, face_transform, face_e, face_w, face_n, face_s, ModelSpec, cli_main
import footprints
FOOTPRINTS=[
 {'gersId':'1fabe462-4751-414e-9a25-9f5a03c8ddca','version':2,
  'outline':[[-112.0417797,46.5910645],[-112.0418513,46.5910644],[-112.0418511,46.5909896],[-112.0415265,46.59099],[-112.0415266,46.5910361],[-112.0414864,46.5910362],[-112.0414866,46.5911286],[-112.0417799,46.5911282],[-112.0417797,46.5910645]]},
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
