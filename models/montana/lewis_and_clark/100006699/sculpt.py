#!/usr/bin/env python3
"""Bespoke rebuild from scratch: Shaw’s Best Factory (100006699), 426 ½ Harrison Ave..
Written 2026-12-29 for tranche A; NOT copied from pipeline/manual/100006699.py
(old script read only as evidence docstring, plus index.yaml evidence and
nomination text/photos fetched sequentially to .cache-nrhp-text/photos).
Shaw's Best Factory: NPS text/photos placeholders; Historic Montana summary + nomination north alley photo + historic south/east view (index evidence): 1890 stone carriage house, rough coursed rubble, steep hip, north centered carriage door segmental-arch 5-pane transom no other north openings, side tall upper windows, east arched doorway, dormer+chimney historic.
Anchor (sculpt origin, county index.yaml anchor footprint ring vertex-mean):
lon -112.0462869, lat 46.59122522; GERS 3dbac2eb-a25f-4d3d-9518-2f5090855789;
verified=True. Footprint pts below are metres
east/north of that anchor. Stage: 1=massing/roof, 2=+openings/features/
materials, 3=+sculptor refinement. Candidate only: models-by-gers and
index.yaml untouched (judge/coordinator promotes)."""

REF="100006699"; NAME='Shaw’s Best Factory'; GERS="3dbac2eb-a25f-4d3d-9518-2f5090855789"
ANCHOR_LON=-112.0462869; ANCHOR_LAT=46.59122522
PHI=0; OFF=(0, 0)
FOOTPRINT=[[3.72, 3.65], [-5.68, 3.54], [-5.58, -5.46], [3.82, -5.36]]
WALL=[0.55, 0.5, 0.44, 1]; ROOF=[0.4, 0.4, 0.42, 1]; ACCENT=[0.14, 0.3, 0.22, 1]; TEXTURE="stone"
EAVE=3.5; TOTAL=7.5
HEIGHT_NOTE='Eave 3.5, hip ridge 7.3, chimney 7.5 photo pitch; manifest total 4.76 rejected. NPS PDFs not digitized.'

def massing(s):

    s.block(-5.68,3.82,-5.46,3.65,3.5,("hip",7.3,3.6))
    s.foundation(-5.71,3.85,-5.49,3.68,0.4)
    s.dormer(-0.9,1.9,(0,1),1.3,4.2,5.9,depth=1.5)              # small roof dormer (historic view)

def openings(s):

    s.opening(fN(-5.68,3.82,3.65),0.5,2.6,0.15,2.85,mat="accent")   # north carriage door, dark green
    s.opening(fN(-5.68,3.82,3.65),0.5,2.6,2.9,3.35,kind="arch")     # segmental-arch 5-pane transom
    s.wins(fS(-5.68,3.82,-5.46),[0.3,0.7],0.9,1.9,3.2)              # south tall upper windows
    s.opening(fS(-5.68,3.82,-5.46),0.5,0.7,0.7,1.5)                 # small lower
    s.opening(fE(3.82,-5.46,3.65),0.5,1.1,0.15,2.5,kind="arch")     # east arched doorway
    s.wins(fW(-5.68,-5.46,3.65),[0.5],0.85,1.9,3.1)                 # west inferred (unseen, labeled)

def refinement(s):

    s.chimney(1.8,-2.5,6.2,7.5,0.65)
    s.band(fN(-5.68,3.82,3.65),3.3,3.5,mat="accent")            # dark-green fascia/eaves
    s.band(fS(-5.68,3.82,-5.46),3.3,3.5,mat="accent")
    s.box(-2.4,0.6,3.65,4.35,0,0.18,"trim")                      # concrete step north
    for i in range(5):                                           # transom panes
        s.opening(fN(-5.68,3.82,3.65),0.5+(i-2)*0.055,0.07,2.95,3.3,mat="trim",trim=False)


def judge_stage4(s):
    """Independent judge (did not sculpt) stage-4 largest-discrepancy fix.
    Common: wall material gets baseColorFactor=WALL4 with a light pattern
    texture (see main), so brick/bluestone/log/stone colour reads in the
    preview renderer and multiplies correctly in texture viewers; iter-3
    rendered every wall beige. Per-building overlay below."""

    s.box(-3.32,-2.42,-5.62,-5.44,1.9,3.2,"accent"); s.box(0.52,1.42,-5.62,-5.44,1.9,3.2,"accent")  # south tall uppers
    s.wins(fW(-5.68,-5.46,3.65),[0.24,0.76],0.85,1.9,3.1)  # west tall uppers (was single)
    for cu,cv in [(-5.68,-5.46),(3.82,-5.46),(-5.68,3.65),(3.82,3.65)]:
        s.box(cu-0.2,cu+0.2,cv-0.2,cv+0.2,0,3.5,"trim")  # stone quoins
    s.box(-1.65,-0.15,1.72,1.92,4.55,5.55,"accent")  # dormer glazing N slope

def sculptor_stage5(s):
    """Round 5 (sculptor, not judge): principal north carriage facade was
    hidden/blank in render; make carriage door + segmental arch + stone
    coursing read. Sparse-evidence label remains."""
    s.box(-2.35,0.49,3.58,3.78,0.12,2.9,"accent")               # north carriage door, proud
    for cu in (-1.72,-0.93,-0.14): s.box(cu-0.07,cu+0.07,3.72,3.86,0.12,2.9,"trim")  # door leaves
    s.box(-2.35,0.49,3.72,3.86,1.42,1.58,"trim")
    s.opening(fN(-5.68,3.82,3.65),0.5,3.15,2.82,3.48,kind="arch",mat="trim")  # segmental arch ring
    s.opening(fN(-5.68,3.82,3.65),0.5,2.6,2.9,3.38,kind="arch",mat="accent")  # 5-pane transom
    for h in (0.85,1.7,2.55):                                   # coursed-rubble bands S/W/E
        s.band(fS(-5.68,3.82,-5.46),h,h+0.14,mat="trim",off=0.08)
        s.band(fW(-5.68,-5.46,3.65),h,h+0.14,mat="trim",off=0.08)
        s.band(fE(3.82,-5.46,3.65),h,h+0.14,mat="trim",off=0.08)
    for cu,cv in [(-5.68,-5.46),(3.82,-5.46),(-5.68,3.65),(3.82,3.65)]:
        s.box(cu-0.3,cu+0.3,cv-0.3,cv+0.3,0,3.5,"trim")         # quoins, larger
    s.box(-1.85,-0.0,3.55,3.78,0.0,0.2,"trim")                  # carriage threshold/step N
    s.opening(fE(3.82,-5.46,3.65),0.5,1.25,0.12,2.65,kind="arch",mat="accent")  # east arched door

def sculptor_stage6(s):
    """Round 6: visible S/W tall windows + lintels proud of coursing;
    principal north carriage facade verified via opposite-view panel in
    iteration-6. Sparse-evidence label remains."""
    for cu in (-2.87,0.97):
        s.box(cu-0.55,cu+0.55,-5.68,-5.5,1.85,3.25,"accent")   # south tall uppers, proud
        s.box(cu-0.68,cu+0.68,-5.7,-5.48,3.22,3.42,"trim")     # stone lintels
        s.box(cu-0.05,cu+0.05,-5.72,-5.54,1.9,3.2,"trim")      # mullion
    for cv in (-3.2,0.9):
        s.box(-5.86,-5.68,cv-0.45,cv+0.45,1.85,3.15,"accent")   # west tall uppers, proud
        s.box(-5.88,-5.66,cv-0.58,cv+0.58,3.12,3.32,"trim")
    s.band(fE(3.82,-5.46,3.65),3.3,3.5,mat="accent"); s.band(fW(-5.68,-5.46,3.65),3.3,3.5,mat="accent")

WALL4=WALL

import argparse, math, sys
from pathlib import Path
HERE=Path(__file__).resolve().parent
REPO=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(REPO/"pipeline/manual")); sys.path.insert(0,str(REPO/"pipeline")); sys.path.insert(0,str(REPO/"pipeline"))
from sculpt_lib import FaceSculptor, face_transform, face_e, face_w, face_n, face_s, ModelSpec, cli_main
import footprints
FOOTPRINTS=[
 {'gersId':'3dbac2eb-a25f-4d3d-9518-2f5090855789','version':2,
  'outline':[[-112.0462383,46.5912582],[-112.0463611,46.5912572],[-112.0463598,46.5911758],[-112.046237,46.5911767],[-112.0462383,46.5912582]]},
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
    if stage>=5: sculptor_stage5(s)
    if stage>=6: sculptor_stage6(s)
    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL, HEIGHT_NOTE, photo_credit='NRHP nomination Photos PDF')
def main():
    cli_main(SPEC, build, HERE, choices=[1,2,3,4,5,6], description=__doc__,
             texture_from_stage=4, wall_color_from_stage=4,
             wall_color=WALL4, compact=False, catch_value_error=True, final_stage=6)
if __name__=="__main__": main()
