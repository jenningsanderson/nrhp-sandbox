#!/usr/bin/env python3
"""Tedford, W. H., House, 312 S. West St, Corydon (79000947).
Evidence: nomination Section 7 + Photos 1-6 viewed. 1887 bracketed Italianate,
brick, stone water table; two-storey main block + rear kitchen wing; north
two-storey rectangular bay 16 ft wide; south single-storey polygonal bay with
bracketted pentroof; porch full east front wrapping NE corner to the bay,
slender chamfered posts, spindle balustrade, pendant brackets, perforated
frieze, north porch screened; east front three bays, entrance right of centre,
segmentally arched openings, moulded metal keystone hoods, narrow sills;
hipped roof with deck + wrought-iron balustrade, paired pendant brackets,
modillions, white-painted brick cornice frieze; small blind triangular roof
dormers east+north with incised panels; 1918 two-storey frame SW addition,
narrow clapboards, flat roof wide eaves, band of five windows below eaves,
entrance flanked by paired sash. Match: top candidate 69807a95 point-in-
footprint score 90, 291.5 m2 complex polygon merging main+bay+porch+wing+
1918 addition, with an unexplained SE lobe (footprintProblem, README).
u east, v north. Anchor = footprint ring vertex-mean, unverified.
No arguments; writes candidate.gltf beside itself. No generator, no photo textures."""
FOOTPRINTS=[
 {'gersId': '69807a95-9ba8-453f-8dcd-c9716d31ec15', 'version': 4, 'outline': [[-93.3235628, 40.756811], [-93.3235135, 40.7568115], [-93.3235155, 40.7569334], [-93.3236533, 40.7569321], [-93.3236514, 40.7568163], [-93.3237641, 40.7568152], [-93.3237628, 40.7567401], [-93.3236717, 40.7567409], [-93.3236722, 40.7567765], [-93.3236497, 40.7567767], [-93.323649, 40.7567351], [-93.3235616, 40.7567359], [-93.3235628, 40.756811]]},
]
import math, sys
from pathlib import Path

REF = "79000947"; NAME = "Tedford, W. H., House"
GERS = "69807a95-9ba8-453f-8dcd-c9716d31ec15"
ANG = 0; EAVE = 7.6; TOTAL = 10.2
WALL = [0.52, 0.30, 0.22, 1]; ROOF = [0.30, 0.29, 0.28, 1]
ACCENT = [0.16, 0.20, 0.24, 1]; TEXTURE = "brick"
ANCHOR = (-93.32363563, 40.75680206)
WKB = "0103000000010000000d000000f10cbf40b55457c06420cf2edf6044402194f771b45457c04cde0033df604440f10f5b7ab45457c003209331e360444085af54bcb65457c07465ab26e36044407f935cb4b65457c034ca445bdf6044409c470f8db85457c0cf8e0a52df604440546a9b87b85457c030890edcdc60444002898109b75457c0d685c4e2dc604440f6679a0bb75457c0d0f0660dde6044400e373badb65457c0fa6f140fde60444085984baab65457c01e1e1db2dc604440748fb63bb55457c0c51ad3b8dc604440f10cbf40b55457c06420cf2edf604440"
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
    # main block: east wall x=8 behind porch (porch roof to outline x=10.2),
    # front width N-S y=-1..12.5; north bay to outline y=14.4
    s.walls(-1.4, 8.0, -1.0, 12.5, 0, EAVE)
    s.roof_hip(-1.4, 8.0, -1.0, 12.5, EAVE, 9.9, 3.2, over=0.55)
    s.box(1.2, 5.4, 2.2, 9.3, 9.75, 9.95, "roof")            # roof deck
    s.walls(1.0, 5.9, 12.5, 14.4, 0, EAVE)                   # north 2-storey bay, 16 ft wide
    s.roof_hip(1.0, 5.9, 12.5, 14.4, EAVE, 8.9, 1.4, over=0.4)
    s.walls(-6.2, -1.4, 2.0, 8.2, 0, 6.9)                    # rear kitchen wing, 2 storeys
    s.roof_hip(-6.2, -1.4, 2.0, 8.2, 6.9, 8.7, 1.8, over=0.4)
    # south polygonal bay, single storey, bracketted pentroof
    bay = [(2.2, -1.0), (5.6, -1.0), (6.1, -2.6), (5.2, -4.1), (2.7, -4.1), (1.8, -2.6)]
    s.prism(bay, 0, 3.5, mat="wall")
    s.pyramid(3.95, -2.55, 2.35, 1.75, 3.5, 4.35)
    # 1918 SW frame addition: LIGHT clapboard (trim material, not brick wall),
    # unmistakably FLAT roof -- thin wide-eaved slab, no hip/pyramid (stage 5)
    s.walls(-10.7, -3.2, -6.8, 0.5, 0, 6.3, mat="trim")
    s.box(-11.35, -2.55, -7.45, 1.15, 6.18, 6.42, "trim")   # wide eaves / fascia
    s.box(-11.35, -2.55, -7.45, 1.15, 6.42, 6.58, "roof")   # flat roof slab, flush with eaves
    # east porch + NE wrap to bay: deck, posts, shed/hip porch roofs
    s.box(8.0, 10.25, -1.2, 12.7, 0, 0.45, "trim")
    s.box(5.9, 10.25, 12.5, 14.55, 0, 0.45, "trim")
    s.roof_shed_u(8.0, 10.35, -1.3, 12.8, 4.15, 3.55, over=0.15)
    s.roof_shed_v(5.9, 10.35, 12.5, 14.65, 4.15, 3.55, over=0.15)
    for v in (-0.6, 2.2, 5.0, 7.8, 10.6, 12.4):
        s.column(10.05, v, 0.45, 3.55, r=0.09)
    for u in (6.6, 8.4, 10.05):
        s.column(u, 14.35, 0.45, 3.55, r=0.09)
    s.chimney(0.5, 10.8, 8.6, 10.2, w=0.8)
    s.chimney(-4.5, 6.8, 7.8, 9.3, w=0.7)

def openings(s):
    E = ((8.0, -1.0), (8.0, 12.5)); N = ((5.9, 14.4), (1.0, 14.4))
    S = ((-1.4, -1.0), (8.0, -1.0)); W = ((-1.4, 12.5), (-1.4, -1.0))
    for v in (2.0, 5.75):                                    # east front bays left of entrance
        t = (v + 1.0) / 13.5
        s.win(E, t, 1.05, 0.9, 3.3, "arch"); s.win(E, t, 1.05, 4.5, 6.9, "arch")
    s.win(E, (9.5 + 1.0) / 13.5, 1.15, 0.45, 3.3, "door")    # entrance right (north) of centre
    s.win(E, (9.5 + 1.0) / 13.5, 1.05, 4.5, 6.9, "arch")
    s.steps(((10.25, -1.2), (10.25, 12.7)), (9.5 + 1.2) / 13.9, w=2.2, top=0.45, n=3)
    for u in (2.1, 3.45, 4.8):                               # north bay windows
        t = (5.9 - u) / 4.9
        s.win(N, t, 0.95, 0.9, 3.3, "arch"); s.win(N, t, 0.95, 4.5, 6.9, "arch")
    for seg, t in ((((6.1, -2.6), (5.2, -4.1)), 0.5), (((5.2, -4.1), (2.7, -4.1)), 0.5),
                   (((2.7, -4.1), (1.8, -2.6)), 0.5)):       # south polygonal bay windows
        s.win(seg, t, 0.9, 0.9, 3.1, "arch")
    for u in (-0.5, 3.5, 6.8):                               # south main windows
        t = (u + 1.4) / 9.4
        s.win(S, t, 1.0, 4.5, 6.9, "arch")
    s.win(S, 0.12, 1.0, 0.9, 3.3, "arch")
    for v in (3.5, 6.5):                                     # kitchen wing west
        s.win(((-6.2, 8.2), (-6.2, 2.0)), (8.2 - v) / 6.2, 0.95, 1.0, 3.1, "arch")
        s.win(((-6.2, 8.2), (-6.2, 2.0)), (8.2 - v) / 6.2, 0.95, 4.3, 6.4, "arch")
    # 1918 addition: band of five windows under eaves (south), entrance
    # flanked by paired sash (west, photo 5)
    AS = ((-10.7, -6.8), (-3.2, -6.8)); AW = ((-10.7, 0.5), (-10.7, -6.8))
    for i in range(5):   # five-window band tight directly below the eaves
        s.win(AS, 0.14 + i * 0.18, 1.05, 4.85, 6.12)
    for i in range(5):
        s.win(AW, 0.14 + i * 0.18, 1.05, 4.85, 6.12)
    s.win(AW, 0.5, 1.1, 0.2, 2.7, "door")
    for t in (0.24, 0.34, 0.66, 0.76):
        s.win(AW, t, 0.8, 0.9, 3.0)
    s.win(AS, 0.3, 1.0, 0.9, 3.0); s.win(AS, 0.72, 1.0, 0.9, 3.0)
    # screened north porch: pale screen panels between posts
    s.seg((5.9, 14.35), (10.05, 14.35), 0.6, 3.4, "accent", 0.02)
    # blind triangular dormers east + north: incised panel, no window
    for u, v in ((7.55, 5.75), (3.45, 13.9)):
        s.box(u - 0.55, u + 0.55, v - 0.55, v + 0.55, 7.9, 8.75, "trim")
        s.pyramid(u, v, 0.7, 0.7, 8.75, 9.35)

def refinement(s):
    s.band(-1.4, 8.0, -1.0, 12.5, 0, 0.55, mat="trim", off=0.09)   # stone water table
    s.band(-1.4, 8.0, -1.0, 12.5, 7.05, 7.6, mat="trim", off=0.12) # white cornice frieze
    s.band(1.0, 5.9, 12.5, 14.4, 7.05, 7.6, mat="trim", off=0.12)
    s.brackets(((8.0, -1.0), (8.0, 12.5)), 7.05, n=14)             # paired pendant brackets/modillions
    s.brackets(((8.0, 12.5), (-1.4, 12.5)), 7.05, n=10)
    s.rail(((10.05, -0.9), (10.05, 12.4)), 0.45, 1.35, n=26)       # spindle balustrade
    s.seg((10.12, -1.1), (10.12, 12.6), 3.18, 3.55, "trim", 0.05)  # perforated porch frieze
    s.seg((5.9, 14.42), (10.12, 14.42), 3.18, 3.55, "trim", 0.05)
    for v in range(0, 13, 2):                                      # pendant porch brackets
        s.box(9.85, 10.2, v - 0.09, v + 0.09, 2.75, 3.2, "trim")
    # wrought-iron deck balustrade
    s.rail(((1.2, 2.2), (5.4, 2.2)), 9.95, 10.2, n=9)
    s.rail(((5.4, 2.2), (5.4, 9.3)), 9.95, 10.2, n=13)
    s.rail(((5.4, 9.3), (1.2, 9.3)), 9.95, 10.2, n=9)
    s.rail(((1.2, 9.3), (1.2, 2.2)), 9.95, 10.2, n=13)
    s.band(-10.7, -3.2, -6.8, 0.5, 0, 0.4, mat="wall", off=0.07)    # addition plinth
    for h in (1.2, 2.4, 3.6, 4.8):                                   # clapboard coursing lines
        s.band(-10.7, -3.2, -6.8, 0.5, h, h + 0.07, mat="accent", off=0.03)

def build():
    s = _sculptor(); massing(s); openings(s); refinement(s); return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 "Two-storey brick Italianate eave 7.6 m, hipped roof deck 9.95 m, deck balustrade/chimney 10.2 m; porch 3.55 m, 1918 addition 6.55 m (photo proportion).")

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate", stage=5, texture_from_stage=3, wall_color_from_stage=3,
                      extras={"held": True, "stage": 5, "status": "held-pending-re-judge",
                              "heldReason": "stage-5 fix of judge largest discrepancy (1918 addition light clapboard, flat wide-eaved roof, five-window band under eaves); footprintProblem: one-of-several merged outline with unexplained SE lobe explicitly retained unmodelled; anchor unverified; held pending re-judge"}))
