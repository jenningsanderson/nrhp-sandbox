#!/usr/bin/env python3
"""West Side School, 100 South 3rd St, Worland (100007002).
Evidence: NPS Text+Photos PDFs NOT digitized (1965-byte placeholders).
Substitute evidence: Living New Deal / Wikipedia - 1936 PWA/WPA Art Deco
brick school by Leon Goodrich, grades 1-4; Mapillary pano 1258018521989336
(creator rking, CC BY-SA) viewed from NE: two-storey red-brick flat-roof
block, stepped parapet, paired tall windows with light sills on east
facade, entrance at north end, lower west wing. Match: point-in candidate
6c5f14ac (220.7 m2, 11.9 x 23.6 m, notched NW) accepted; published coords
44.016484,-107.965465 fall in it; larger 640 m2 block to south rejected
(later/commercial mass, not the 1936 school). u=east, v=north.
No arguments; writes candidate.gltf beside itself. No generator."""
FOOTPRINTS=[
 {'gersId': '6c5f14ac-7371-45c2-b535-80d2d9010a62', 'version': 4, 'outline': [[-107.9655438, 44.0166331], [-107.9655427, 44.0165791], [-107.965599, 44.0165785], [-107.9655968, 44.0164724], [-107.9655405, 44.016473], [-107.9655394, 44.0164209], [-107.9654509, 44.0164219], [-107.9654553, 44.016634], [-107.9655438, 44.0166331]]},
]
import math, sys
from pathlib import Path

REF = "100007002"; NAME = "West Side School"
GERS = "6c5f14ac-7371-45c2-b535-80d2d9010a62"
ANG = 0; EAVE = 7.4; TOTAL = 8.5
WALL = [0.56, 0.34, 0.26, 1]; ROOF = [0.34, 0.30, 0.28, 1]
ACCENT = [0.16, 0.18, 0.2, 1]; TEXTURE = "brick"
ANCHOR = (-107.9655346888889, 44.01653844444444)
WKB = "01030000000100000009000000c2f63878cbfd5ac0fb438e08210246400fd99b73cbfd5ac0082692431f0246403883bf5fccfd5ac08ba8893e1f024640d3478556ccfd5ac0b0a481c41b024640aa9d616acbfd5ac02d228ac91b024640f77fc465cbfd5ac0463c7e141a024640335992f2c9fd5ac016b8e11c1a024640fecf0605cafd5ac037001b1021024640c2f63878cbfd5ac0fb438e0821024640"
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, P
from manual_lib import Builder
PANEL=[True,2.4]
install_panelization(Builder,PANEL)

PTS = footprint_from_wkb(WKB, *ANCHOR)
T, _th = uv_transform(ANG)

def build():
    s = UVSculptor(PTS, T, _th, gable_panel_step=2.4)
    s.B.c = s.T(0.5, -1.0)
    # Massing: east main block + lower west wing. Stage-5 largest
    # discrepancy: Art Deco identity -- stepped parapet with multiple
    # setbacks centred over the north entrance, parapet rim instead of
    # an overhanging roof-slab lid, legible entrance tower.
    s.walls(-0.5, 6.6, -12.9, 10.5, 0, EAVE)              # main 7.1 x 23.4 m
    s.box(-0.3, 6.4, -12.7, 10.3, EAVE - 0.08, EAVE + 0.1, "roof")  # flat roof, inset behind parapet
    for _a, _b, _c, _d in ((-0.5, 6.6, 10.25, 10.5), (-0.5, 6.6, -12.9, -12.65),
                           (6.35, 6.6, -12.9, 10.5), (-0.5, -0.25, -12.9, 10.5)):
        s.box(_a, _b, _c, _d, EAVE, EAVE + 0.38, "wall")  # parapet rim, main block
    s.box(-0.58, 6.68, 10.18, 10.58, EAVE + 0.38, EAVE + 0.5, "trim")  # stone coping, north
    s.box(6.28, 6.68, -12.98, 10.58, EAVE + 0.38, EAVE + 0.5, "trim")  # stone coping, east
    s.walls(-5.0, -0.5, -7.2, 4.4, 0, 6.6)                # west wing, lower
    s.box(-4.8, -0.7, -7.0, 4.2, 6.52, 6.7, "roof")
    for _a, _b, _c, _d in ((-5.0, -0.5, 4.15, 4.4), (-5.0, -0.5, -7.2, -6.95),
                           (-5.0, -4.75, -7.2, 4.4)):
        s.box(_a, _b, _c, _d, 6.6, 6.92, "wall")           # parapet rim, west wing
    s.walls(-5.0, -0.5, 4.4, 7.6, 0, 7.8, sides="WN")      # entrance tower face (NW)
    s.box(-5.0, -0.5, 4.4, 7.6, 7.8, 8.05, "wall")         # stepped parapet, setback 1
    s.box(-4.55, -0.95, 4.85, 7.6, 8.05, 8.28, "wall")     # setback 2
    s.box(-4.1, -1.4, 5.3, 7.6, 8.28, TOTAL, "wall")       # setback 3, centred over entrance
    s.box(-4.2, -1.3, 7.45, 7.68, TOTAL, TOTAL + 0.12, "trim")  # coping cap
    # Openings: paired tall windows east (6 bays x 2 floors) -- each bay
    # is a PAIR of narrow sash with shared light sill/lintel, per panorama.
    for _v in (-10.6, -7.1, -3.6, -0.1, 3.4, 6.9):
        for _h0, _h1 in ((1.1, 3.4), (4.3, 6.6)):
            for _dv in (-0.48, 0.48):
                s.win(((6.6, _v + _dv - 0.9), (6.6, _v + _dv + 0.9)), 0.5, 0.68, _h0, _h1)
            s.box(6.6, 6.78, _v - 0.95, _v + 0.95, _h0 - 0.16, _h0 - 0.02, "trim")  # light sill
            s.box(6.6, 6.74, _v - 0.95, _v + 0.95, _h1 + 0.02, _h1 + 0.16, "trim")  # lintel
    for _u in (1.2, 3.05, 4.9):  # north facade paired windows
        for _h0, _h1 in ((1.1, 3.4), (4.3, 6.6)):
            for _du in (-0.42, 0.42):
                s.win(((_u + _du - 0.8, 10.5), (_u + _du + 0.8, 10.5)), 0.5, 0.62, _h0, _h1)
            s.box(_u - 0.85, _u + 0.85, 10.5, 10.68, _h0 - 0.16, _h0 - 0.02, "trim")
    for t in (0.2, 0.5, 0.8):
        s.win(((-5.0, -7.2), (-5.0, 4.4)), t, 1.4, 3.9, 5.9)
        s.win(((-5.0, -7.2), (-5.0, 4.4)), t, 1.4, 1.0, 3.0)
    for t in (0.3, 0.7):
        s.win(((6.6, -12.9), (-0.5, -12.9)), t, 1.5, 4.3, 6.6)
    s.win(((-5.0, 7.6), (-0.5, 7.6)), 0.5, 1.6, 0, 2.7, "door")   # north entrance
    s.win(((-5.0, 7.6), (-0.5, 7.6)), 0.5, 1.2, 4.6, 6.8)         # tower window
    # Art Deco entrance surround: stepped stone pilasters + vertical fin
    for _u in (-3.85, -1.65):
        s.box(_u - 0.22, _u + 0.22, 7.6, 7.92, 0, 3.6, "trim")
        s.box(_u - 0.14, _u + 0.14, 7.6, 7.84, 3.6, 4.35, "trim")
    s.box(-3.95, -1.55, 7.6, 7.9, 3.35, 3.62, "trim")     # entrance lintel band
    s.box(-2.92, -2.58, 7.6, 7.8, 3.62, 7.8, "trim")      # vertical Deco fin to parapet
    # Materials/refinement: light stone sill/string bands, steps.
    s.band(-0.5, 6.6, -12.9, 10.5, 3.55, 3.8, mat="trim", off=0.07)
    s.band(-0.5, 6.6, -12.9, 10.5, 6.85, 7.1, mat="trim", off=0.07)
    s.band(-5.0, -0.5, -7.2, 4.4, 3.25, 3.45, mat="trim", off=0.07)
    s.band(-0.5, 6.6, -12.9, 10.5, 0, 0.5, mat="trim", off=0.06)
    s.steps(((-5.0, 7.6), (-0.5, 7.6)), 0.5, w=2.8, top=0.45, n=3)
    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 "Two-storey brick school: eave/parapet 7.4 m, stepped parapet to 8.5 m, from Mapillary pano proportion (no digitized nomination).")

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate", stage=5, texture_from_stage=3, wall_color_from_stage=3,
                      extras={"held": True, "heldReason": "pending-rejudge after stage-5 fix round; nomination not digitized, form from Mapillary pano 1258018521989336 (rking, CC BY-SA) + secondary sources; identity point-in footprint"}))
