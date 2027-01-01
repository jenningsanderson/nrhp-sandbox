#!/usr/bin/env python3
"""Wabash Combination Depot--Shenandoah, Shenandoah (90001298). Evidence: NPS nomination Text + Photos read/viewed
(cache-first, paced). Section 7: 1903 one-story frame combination depot, 88 ft wide x 20 ft deep, 6x2 bays, island depot; Stick/Queen Anne mixed siding (board-and-batten main band, drop siding above windows, shingled gable panels with station sign and Queen Anne peak window), gabled roof wide overhanging eaves on spindled braces, rolled asphalt, two brick chimneys on rear slope; cross-gabled bays front (angled, 14'3" x 3') and rear (rectangular, 2'), 2/2 sash, waiting-room doors flanking front bay, freight room long north end, moved to Sportsman's Park. Photos: boarded openings, long low gabled block, central cross-gable bay.
Match: Top candidate 9569a333 point-in-footprint score 90, 304 m2, long axis NE-SW (u at 53 deg). Outline wider/longer than documented building, so documented dimensions modelled inside it.
footprintProblem: too-big. Anchor = footprint ring vertex-mean, unverified.
No arguments; writes candidate.gltf beside itself. No generator, no photo textures."""
FOOTPRINTS=[
 {'gersId': '9569a333-6a82-4b66-9eb6-c99cfd35b4b5', 'version': 2, 'outline': [[-95.370701, 40.772105], [-95.370478, 40.77233], [-95.370565, 40.772379], [-95.370726, 40.772217], [-95.370745, 40.772228], [-95.370807, 40.772165], [-95.370701, 40.772105]]},
]
import math, sys
from pathlib import Path

REF = "90001298"; NAME = 'Wabash Combination Depot--Shenandoah'
GERS = "9569a333-6a82-4b66-9eb6-c99cfd35b4b5"
ANG = 53; EAVE = 3.6; TOTAL = 7.0
WALL = [0.74, 0.63, 0.47, 1]; ROOF = [0.3, 0.28, 0.27, 1]
ACCENT = [0.42, 0.27, 0.2, 1]  # brick chimneys / dark sash against Stick siding
TEXTURE = "clapboard"
ANCHOR = (-95.37067471, 40.77221843)
WKB = "010300000001000000070000000ce6af90b9d757c0ff092e56d4624440cd785be9b5d757c01edc9db5db624440b4024356b7d757c0008fa850dd624440b9718bf9b9d757c02635b401d8624440f4893c49bad757c01a87fa5dd86244402f88484dbbd757c0d40e7f4dd66244400ce6af90b9d757c0ff092e56d4624440"
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, P
from manual_lib import Builder
PANEL=[True,2.4]
install_panelization(Builder,PANEL)

PTS = footprint_from_wkb(WKB, *ANCHOR)
_T0, _th = uv_transform(ANG)
def T(u, v): return _T0(u, v)

def _sculptor():
    s = UVSculptor(PTS, T, _th, gable_panel_step=2.4)
    s.B.c = s.T(4.2, -0.2)
    return s

def massing(s):
    s.walls(-9.2,17.6,-3.25,2.85,0,EAVE)                         # 88x20 ft one-story frame depot, u NE
    s.roof_gable(-9.2,17.6,-3.25,2.85,EAVE,6.85,axis="u",over=0.8,gable="roof")  # steep roof, shingled gable panels
    s.prism([(1.9,-3.25),(2.65,-4.65),(5.55,-4.65),(6.3,-3.25)],0,3.75,"wall")  # angled front bay, 14'3" wide
    s.roof_gable(1.9,6.3,-4.85,-1.7,3.75,6.45,axis="v",over=0.4,gable="roof")  # prominent cross gable
    s.walls(2.2,6.0,2.85,3.65,0,3.3)                             # rear bay
    s.roof_gable(2.2,6.0,2.0,3.65,3.3,5.35,axis="v",over=0.3,gable="roof")
    s.chimney(0.5,1.6,5.6,7.45,w=0.85,mat="accent"); s.chimney(13.5,1.6,5.6,7.45,w=0.85,mat="accent")  # rear-slope brick pair
def openings(s):
    F=((-9.2,-3.25),(17.6,-3.25)); R=((17.6,2.85),(-9.2,2.85))
    for u in (-7.0,-4.2,9.8,12.2): s.win(F,(u+9.2)/26.8,0.85,1.05,2.85)  # tall regular 2/2 sash
    s.win(F,(0.6+9.2)/26.8,1.05,0.15,2.6,"door"); s.win(F,(7.6+9.2)/26.8,1.05,0.15,2.6,"door")  # waiting doors flank bay
    s.win(F,(15.2+9.2)/26.8,1.8,0.15,2.9,"door")                 # freight door, north end (not oversized)
    for u in (-6.5,-2.5,10.0,14.5): s.win(R,(17.6-u)/26.8,0.85,1.05,2.85)
    s.win(((2.65,-4.65),(5.55,-4.65)),0.5,1.6,1.05,2.9)          # bay front window
    s.win(((5.55,-4.65),(6.3,-3.25)),0.5,0.75,1.05,2.9); s.win(((1.9,-3.25),(2.65,-4.65)),0.5,0.75,1.05,2.9)  # angled bay sash
    s.win(((6.0,3.6),(2.2,3.6)),0.5,1.3,1.1,2.8)
    s.win(((-9.2,2.85),(-9.2,-3.25)),0.5,0.85,4.6,5.9,"disc")    # Queen Anne peak window, S shingled gable
    s.win(((17.6,-3.25),(17.6,2.85)),0.5,0.85,4.6,5.9,"disc")    # N gable peak
    s.box(-9.38,-9.24,-1.6,1.2,3.85,4.35,"trim"); s.box(17.64,17.78,-1.6,1.2,3.85,4.35,"trim")  # documented station-sign boards (blank)
    s.win(((17.6,-3.25),(17.6,2.85)),0.5,2.0,0.15,2.9,"door")    # infilled N freight door
def refinement(s):
    s.band(-9.2,17.6,-3.25,2.85,0,0.5,mat="trim",off=0.09)       # concrete block foundation
    s.band(-9.2,17.6,-3.25,2.85,0.95,1.12,mat="trim",off=0.07)   # siding-change moulding under sills
    s.band(-9.2,17.6,-3.25,2.85,3.25,3.62,mat="trim",off=0.1)    # bedmold / drop-siding band
    s.band(-9.2,17.6,-3.25,2.85,1.85,2.0,mat="accent",off=0.06)  # Stick siding contrast band
    s.brackets(F:=((-9.2,-3.25),(17.6,-3.25)),3.58,n=22)         # spindled eave braces (front)
    s.brackets(((17.6,2.85),(-9.2,2.85)),3.58,n=22)

def build():
    s = _sculptor(); massing(s); openings(s); refinement(s); return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave 3.6 m, total 7.0 m; stage-5 fix: steeper roof, angled cross-gabled bay, shingled gables/sign boards, spindled braces, brick chimneys, Stick contrast; held: Footprint is 31.2x11.2 m in depot frame (304 m2) vs documented 88x20 ft (26.8x6.1 m) building; outline likely includes platform/bays. Documented size modelled centred in outline, anchor unverified.')

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate", stage=5, texture_from_stage=3, wall_color_from_stage=3,
                      extras={"held": True, "stage": 5, "status": "held-pending-re-judge"}))
