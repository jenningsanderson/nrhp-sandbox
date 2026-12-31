#!/usr/bin/env python3
"""Nelson Round Barn, County Road J46, Allerton vicinity (86003189).
Evidence: Iowa Site Inventory / thematic nomination Section 7 equivalent read;
nomination Photos PDF not digitized (placeholder page only), small inventory
photo (view to NE) seen in Text PDF. 1912 true-round dairy barn, 50 ft
(15.24 m) diameter, dimension plank framing, vertical board siding, well
preserved roofline, cupola intact, original cladding; boundary a 90 ft
diameter circle centred on the barn. Secondary check: white vertical siding,
conical roof, aerator (Wikipedia summary of nomination-era description).
Match: NO Overture footprint is this barn. Top candidate 411cfffe is a
6.1x7.2 m rectangle (41.2 m2) west of the NRHP point; no round/15 m footprint
exists within 300 m in the wave-1 Overture fetch (next: 95 m2 at 68 m,
174 m2 rectangle at 84 m). footprintProblem: wrong/absent footprint; model
is the documented 50 ft round barn centred on the NRHP locator point, i.e.
offset (+10.4, +4.1) m from the footprint-ring vertex-mean anchor, GERS link
provisional only. Mapillary: no coverage. u east, v north.
No arguments; writes candidate.gltf beside itself. No generator, no photo textures."""
FOOTPRINTS=[
 {'gersId': '411cfffe-6b07-4988-be10-361a38b01957', 'version': 4, 'outline': [[-93.3457946, 40.7066585], [-93.3457974, 40.7065955], [-93.3457278, 40.7065937], [-93.3457249, 40.7066567], [-93.3457946, 40.7066585]]},
]
import math, sys
from pathlib import Path

REF = "86003189"; NAME = "Nelson Round Barn"
GERS = "411cfffe-6b07-4988-be10-361a38b01957"
ANG = 0; EAVE = 5.2; TOTAL = 11.7
WALL = [0.92, 0.90, 0.85, 1]; ROOF = [0.42, 0.38, 0.34, 1]
ACCENT = [0.25, 0.24, 0.22, 1]; TEXTURE = "clapboard"
ANCHOR = (-93.34576118, 40.70662610)
WKB = "010300000001000000050000008a88ac7f215657c0607825c9735a4440ad026b8b215657c01900aab8715a44405b947e67205657c0a28790a9715a44406cba545b205657c0e9ff0bba735a44408a88ac7f215657c0607825c9735a4440"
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
CU, CV, R = 10.4, 4.1, 7.62   # barn centre at NRHP point; 50 ft diameter

def _sculptor():
    s = UVSculptor(PTS, T, _th, gable_panel_step=2.4)
    s.B.c = s.T(CU, CV)
    return s

def _pt(deg, r=R):
    a = math.radians(deg); return (CU + r * math.cos(a), CV + r * math.sin(a))

def massing(s):
    s.cyl(CU, CV, R + 0.18, 0, 0.45, mat="trim", seg=28)       # foundation ring
    s.cyl(CU, CV, R, 0, EAVE, mat="wall", seg=28)              # true-round wall
    s.cone(CU, CV, R + 0.45, EAVE, 10.0, mat="roof", seg=28)   # conical roof, eaves overhang
    s.cyl(CU, CV, 0.95, 9.85, 10.95, mat="wall", seg=12)       # cupola
    s.cone(CU, CV, 1.25, 10.95, 11.7, mat="roof", seg=12)      # cupola cap / aerator

def openings(s):
    # large sliding barn door on the south (road) face, flanking small windows;
    # regular small stable windows around the perimeter (inventory photo scale)
    s.win((_pt(255), _pt(285)), 0.5, 3.4, 0.1, 3.9, "door")
    s.seg(_pt(252, R + 0.06), _pt(288, R + 0.06), 4.05, 4.25, "trim", 0.04)  # door track
    for deg in (225, 315, 0, 45, 90, 135, 180):
        s.win((_pt(deg - 7), _pt(deg + 7)), 0.5, 0.85, 2.5, 3.9)
    for deg in (20, 70, 110, 160, 200, 340):                   # loft-level small openings
        s.win((_pt(deg - 5), _pt(deg + 5)), 0.5, 0.65, 4.35, 5.0)
    for deg in range(0, 360, 45):                              # cupola louvres
        s.win((_pt(deg - 18, 0.95), _pt(deg + 18, 0.95)), 0.5, 0.55, 10.15, 10.75)

def refinement(s):
    # stage 5: solid white board siding -- the stage-3 trim batten strips read
    # as open framing in render, so they are removed; only a low skirt band
    # and the eaves plate articulate the drum.
    s.cyl(CU, CV, R + 0.05, 0.45, 0.85, mat="trim", seg=28)    # siding skirt band
    s.cyl(CU, CV, R + 0.07, EAVE - 0.28, EAVE, mat="trim", seg=28)  # eaves plate band
    s.cyl(CU, CV, 1.05, 10.8, 10.98, mat="trim", seg=12)       # cupola cornice
    s.box(CU - 0.09, CU + 0.09, CV - 0.09, CV + 0.09, 11.55, TOTAL, "accent")  # aerator stem

def build():
    s = _sculptor(); massing(s); openings(s); refinement(s); return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 "True-round barn 50 ft (15.24 m) diameter documented; wall eave 5.2 m, conical roof 10.0 m, cupola/aerator 11.7 m (inventory photo proportion).")

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate", stage=5, texture_from_stage=3, wall_color_from_stage=3,
                      extras={"held": True, "stage": 5, "status": "held-pending-re-judge",
                              "heldReason": "stage-5 fix: solid white board siding (batten framing strips removed); footprintProblem: missing -- no Overture footprint is this barn, retained GERS is a wrong 41 m2 rectangle, not verified; model centred on NRHP point offset from anchor; photos not digitized; held pending re-judge / coordinator rematch"}))
