#!/usr/bin/env python3
"""SUBSTITUTE EVIDENCE ONLY: NPS Text/Photos not digitized, no Mapillary in Douglas, no Commons exterior. WPA National Guard armory, Depression Era Federal Projects MPS, listed 2022, 400 W Center St, Wyoming State Fairgrounds old Armory by Gate 3. Footprint point-in rotated rectangle 42.7x55.4 m. Stage 5 (HELD mean 1.8): invented gable/brick/windows/doors/pilasters/flagpole REMOVED; neutral extrusion to Overture ML height only.
No arguments; writes candidate.gltf beside itself. No generator, no photo textures.
Stages: massing()=1, +openings()=2, +details()=3 (candidate)."""
FOOTPRINTS=[{'gersId': '11e66aab-85a8-4703-9a24-e7178a205652', 'version': 2, 'outline': [[-105.3890978, 42.7592786], [-105.3896084, 42.7591991], [-105.3894667, 42.7587086], [-105.3889561, 42.7587882], [-105.3890978, 42.7592786]]}]
import math, sys
from pathlib import Path
REF = '100007532'; NAME = 'Old Douglas Armory'
GERS = '11e66aab-85a8-4703-9a24-e7178a205652'
ANG = 11.9; EAVE = 5.94; TOTAL = 5.94
WALL = [0.62, 0.58, 0.52, 1]; ROOF = [0.36, 0.34, 0.32, 1]
ACCENT = [0.78, 0.72, 0.62, 1]; TEXTURE = 'plain'
ANCHOR = (-105.3892823, 42.7589936)
WKB = '01030000000100000005000000847c75fae6585ac0bec6890a30614540cd0f1258ef585ac089d3a46f2d61454063d8bc05ed585ac0d318085d1d6145401a4520a8e4585ac09ccbc3f81f614540847c75fae6585ac0bec6890a30614540'
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, P
from manual_lib import Builder
PANEL=[True,2.4]
install_panelization(Builder,PANEL)
PTS = footprint_from_wkb(WKB, *ANCHOR)
T, _th = uv_transform(ANG)
def new_sculptor():
    return UVSculptor(PTS, T, _th, gable_panel_step=2.4)
def massing(s):
    s.walls(-21.3,21.3,-27.7,27.7,0,EAVE)
    s.box(-21.3,21.3,-27.7,27.7,EAVE,EAVE+0.15,"roof")

def openings(s):
    pass  # no evidenced openings; none invented

def details(s):
    pass  # no evidenced features; none invented

def build():
    s = new_sculptor(); massing(s); openings(s); details(s); return s
SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL, 'PROVISIONAL neutral extrusion to Overture ML height 5.94 m; roof/openings/materials unknown. NPS not digitized; Mapillary 0 within 600m stage-5 recheck 2026-12-30.')
EXTRAS = {"stage": 5, "status": "held-pending-rejudge", "heldReason": "HELD stage3 mean 1.8 unsure-match provisional; stage5 simplified; match decision + footprintProblem + gaps in README; anchor unverified"}
if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate", stage=5, texture_from_stage=3, wall_color_from_stage=3, extras=EXTRAS))
