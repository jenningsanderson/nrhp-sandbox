#!/usr/bin/env python3
"""Bespoke rebuild from scratch: Olsen House (91000333), 516 N. Park.
Written 2026-12-29 for tranche A; NOT copied from pipeline/manual/91000333.py
(old script read only as evidence docstring, plus index.yaml evidence and
nomination text/photos fetched sequentially to .cache-nrhp-text/photos).
Olsen House: front east 1908-09 2-story Italianate bluestone broken-face ashlar, low hip deep bracketed eaves, full-width east porch Tuscan columns groups 2/3 stone piers central pediment, oval window between paired upper, Palladian dormer east slope; rear west 1884-85 2.5-story gabled stone wing 2-over-2 arched brick lintels, chimneys N/S, 1959 laundry+deck west. Photos east/west/south/north viewed.
Anchor (sculpt origin, county index.yaml anchor footprint ring vertex-mean):
lon -112.04059304545454, lat 46.59245614545455; GERS 47ba322d-a181-4887-b4e3-c09b0ec0b99a;
verified=True. Footprint pts below are metres
east/north of that anchor. Stage: 1=massing/roof, 2=+openings/features/
materials, 3=+sculptor refinement. Candidate only: models-by-gers and
index.yaml untouched (judge/coordinator promotes)."""

REF="91000333"; NAME='Olsen House'; GERS="47ba322d-a181-4887-b4e3-c09b0ec0b99a"
ANCHOR_LON=-112.04059304545454; ANCHOR_LAT=46.59245614545455
PHI=0; OFF=(0, 0)
FOOTPRINT=[[6.2, -5.74], [6.0, 3.83], [4.51, 3.8], [4.49, 4.69], [-1.67, 4.57], [-1.66, 3.9], [-9.71, 3.73], [-9.56, -3.63], [-2.43, -3.49], [-2.38, -5.92]]
WALL=[0.42, 0.48, 0.55, 1]; ROOF=[0.36, 0.34, 0.32, 1]; ACCENT=[0.16, 0.24, 0.3, 1]; TEXTURE="ashlar"
EAVE=6.8; TOTAL=9.58
HEIGHT_NOTE='Front eave 6.8 photo proportion, ridge 9.58 index total; ML eave 5.85 rejected.'

def massing(s):

    s.block(-1.67,6.2,-5.92,4.69,6.8,("hip",9.58,3.8))          # front Italianate block
    s.block(-9.71,-1.67,-3.63,3.9,5.9,("gable_u",8.9))          # rear gabled stone wing
    s.porch(6.2,8.3,-5.74,3.83,0.55,3.7,"E",[(8.0,-5.2),(8.0,-4.7),(8.0,-1.6),(8.0,-0.6),(8.0,2.2),(8.0,2.7),(8.0,3.4)])  # east porch groups
    s.block(-12.3,-9.71,-3.2,3.2,2.9,("flat",))                 # 1959 laundry west (beyond fp)
    s.dormer(6.9,-0.95,(1,0),1.9,7.3,9.1,depth=1.8)             # Palladian dormer east slope

def openings(s):

    s.door(fE(6.2,-5.74,3.83),0.72,1.25,0.55,3.0)               # entrance offset north, sidelights approx
    s.opening(fE(6.2,-5.74,3.83),0.3,1.5,1.15,3.3)              # cottage window south
    s.wins(fE(6.2,-5.74,3.83),[0.12,0.48],0.65,1.15,3.3)        # narrow flankers
    s.wins(fE(6.2,-5.74,3.83),[0.28,0.72],1.15,4.35,6.35)       # paired upper
    s.opening(fE(6.2,-5.74,3.83),0.5,0.8,4.9,5.9,kind="disc")   # oval window between
    s.wins(fS(-9.71,-1.67,-3.63),[0.2,0.4,0.6,0.8],0.9,1.1,2.9,kind="arch")
    s.wins(fS(-9.71,-1.67,-3.63),[0.2,0.4,0.6,0.8],0.85,3.9,5.5,kind="arch")
    s.wins(fN(-9.71,-1.67,3.9),[0.2,0.4,0.6,0.8],0.9,1.1,2.9,kind="arch")
    s.wins(fN(-9.71,-1.67,3.9),[0.2,0.4,0.6,0.8],0.85,3.9,5.5,kind="arch")
    s.door(fS(-9.71,-1.67,-3.63),0.5,1.05,0.15,2.7)             # rear south door
    s.opening(fW(-9.71,-3.63,3.9),0.5,0.85,4.6,6.1)             # west gable attic
    s.wins(fS(-12.3,-9.71,-3.2),[0.5],0.9,1.0,2.4)

def refinement(s):

    s.band(fE(6.2,-5.74,3.83),6.45,6.8); s.band(fS(-1.67,6.2,-5.92),6.45,6.8)  # bracketed eaves band
    s.tri("roof",[(8.35,-0.4,3.95),(8.35,2.9,3.95),(8.35,1.25,4.85)])          # porch pediment
    s.box(6.2,8.3,-5.74,3.83,3.7,3.88,"trim")
    s.chimney(-5.5,-3.85,0,7.6,0.85); s.chimney(-5.5,4.1,0,7.6,0.85)            # random-ashlar chimneys N/S
    s.box(-12.3,-9.71,-3.2,3.2,2.9,3.08,"trim")                 # laundry roof deck
    s.steps(fE(8.3,-5.74,3.83),0.72,2.0,0.55,3)


def judge_stage4(s):
    """Independent judge (did not sculpt) stage-4 largest-discrepancy fix.
    Common: wall material gets baseColorFactor=WALL4 with a light pattern
    texture (see main), so brick/bluestone/log/stone colour reads in the
    preview renderer and multiplies correctly in texture viewers; iter-3
    rendered every wall beige. Per-building overlay below."""

    for cv in (-5.2,-3.9,-2.6,-1.3,0.0,1.3,2.6,3.9):  # bracketed eaves E
        s.box(6.2,6.52,cv-0.14,cv+0.14,6.05,6.48,"trim")
    for cu in (-1.0,0.6,2.2,3.8,5.4): s.box(cu-0.14,cu+0.14,-6.24,-5.92,6.05,6.48,"trim")
    for cv in (-5.2,-4.7,-1.6,-0.6,2.2,2.7,3.4):  # stone porch piers under Tuscan groups
        s.box(7.72,8.28,cv-0.26,cv+0.26,0,0.95,"trim")
    s.opening(fE(6.2,-5.74,3.83),0.5,1.1,4.78,5.98,kind="disc",mat="trim")  # oval ring

WALL4=WALL

import argparse, math, sys
from pathlib import Path
HERE=Path(__file__).resolve().parent
REPO=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(REPO/"pipeline/manual")); sys.path.insert(0,str(REPO/"pipeline")); sys.path.insert(0,str(REPO/"pipeline"))
from sculpt_lib import FaceSculptor, face_transform, face_e, face_w, face_n, face_s, ModelSpec, cli_main
import footprints
FOOTPRINTS=[
 {'gersId':'47ba322d-a181-4887-b4e3-c09b0ec0b99a','version':2,
  'outline':[[-112.040512,46.5924042],[-112.0405146,46.5924908],[-112.0405341,46.5924905],[-112.0405343,46.5924986],[-112.0406149,46.5924975],[-112.0406147,46.5924914],[-112.04072,46.5924899],[-112.040718,46.5924233],[-112.0406248,46.5924246],[-112.0406241,46.5924026],[-112.040512,46.5924042]]},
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
