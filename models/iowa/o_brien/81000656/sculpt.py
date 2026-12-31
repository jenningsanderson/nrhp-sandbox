#!/usr/bin/env python3
"""O'Brien County Courthouse, Primghar (81000656). Evidence: Iowa Site
Inventory + Photos viewed. 1915-17 (inventory 1917), Smith & Loeffer,
granite+limestone, austere Beaux Arts, rather large windows, aluminum sash.
Photos (east front + north end): raised basement + two tall floors, five
central bays of paired windows between pilasters, single-window end bays,
heavy cornice/flat parapet, central basement-level entrance with steps.
Match: top candidate 09bb00e9 point-in-footprint, 783 m2 rectangle
22.6x34.7 m; long facade = east front. u N along east front, v W.
Anchor = ring vertex-mean, unverified.
No arguments; writes candidate.gltf beside itself. No generator, no photo textures."""
FOOTPRINTS=[
 {'gersId': '09bb00e9-0bc4-4d38-9e44-91dc3f1108a5', 'version': 4, 'outline': [[-95.6274454, 43.0866406], [-95.6274468, 43.0869537], [-95.6277232, 43.0869531], [-95.6277217, 43.08664], [-95.6274454, 43.0866406]]},
]
import math, sys
from pathlib import Path

REF = "81000656"; NAME = "O'Brien County Courthouse"
GERS = "09bb00e9-0bc4-4d38-9e44-91dc3f1108a5"
ANG = 90; EAVE = 11.2; TOTAL = 12.0
WALL = [0.72, 0.68, 0.6, 1]; ROOF = [0.3, 0.3, 0.3, 1]
ACCENT = [0.18, 0.22, 0.26, 1]; TEXTURE = "ashlar"
ANCHOR = (-95.62758428, 43.08679685)
WKB = "01030000000100000005000000a441c01028e857c0bfc0070a178b4540b67e9f1628e857c013e2804c218b454031bced9d2ce857c096647847218b4540541fa3972ce857c04243ff04178b4540a441c01028e857c0bfc0070a178b4540"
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
    s.B.c = s.T(0, 0)
    return s

def massing(s):
    s.walls(-17.35,17.35,-11.3,11.3,0,EAVE)
    s.box(-17.35,17.35,-11.3,11.3,EAVE-0.15,EAVE,"roof")
def openings(s):
    F=((-17.35,-11.3),(17.35,-11.3)); Bk=((17.35,11.3),(-17.35,11.3))
    N=((17.35,-11.3),(17.35,11.3)); S=((-17.35,11.3),(-17.35,-11.3))
    for u in (-15.2,-10.4,-5.2,0.0,5.2,10.4,15.2):          # east front bays (photo)
        t=(u+17.35)/34.7; w=1.55 if abs(u)<13 else 1.25
        s.win(F,t,w,0.6,1.9); s.win(F,t,w,2.9,6.2); s.win(F,t,w,7.2,10.4)
    s.win(F,0.5,1.9,0.0,2.5,"door"); s.steps(F,0.5,w=3.2,top=0.55,n=3)
    for u in (-13.0,-6.5,0.0,6.5,13.0):                     # west rear, regularised
        t=(17.35-u)/34.7; s.win(Bk,t,1.4,2.9,6.2); s.win(Bk,t,1.4,7.2,10.4)
    for seg in (N,S):
        for t in (0.25,0.5,0.75):
            s.win(seg,t,1.3,2.9,6.2); s.win(seg,t,1.3,7.2,10.4)
def refinement(s):
    s.band(-17.35,17.35,-11.3,11.3,0,2.3,mat="trim",off=0.09)  # granite basement
    for h in (2.3,6.6): s.band(-17.35,17.35,-11.3,11.3,h,h+0.32,off=0.1)
    s.band(-17.35,17.35,-11.3,11.3,10.65,11.2,off=0.17)     # heavy cornice
    s.band(-17.35,17.35,-11.3,11.3,EAVE,TOTAL,mat="wall",off=0.1)  # parapet
    for u in (-17.0,-12.9,-7.8,-2.6,2.6,7.8,12.9,17.0):     # east pilasters
        s.box(u-0.34,u+0.34,-11.62,-11.24,2.3,10.65,"trim")
    s.box(-2.3,2.3,-11.75,-11.24,2.5,2.85,"trim")           # entrance surround head

def build():
    s = _sculptor(); massing(s); openings(s); refinement(s); return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Limestone block 34.7 (N-S) x 22.6 m, basement+2 floors, cornice/parapet to 12.0 m, pilastered east front.')

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate", stage=3, texture_from_stage=3, wall_color_from_stage=3,
                      extras={"held": True, "stage": 3, "status": "pending-judge",
                              "heldReason": 'pending-judge; footprintProblem recorded in README (see Match decision); anchor unverified'}))
