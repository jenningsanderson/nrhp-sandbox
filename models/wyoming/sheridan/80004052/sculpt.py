#!/usr/bin/env python3
"""Odd Fellows Hall, Jackson/Johnson St, Big Horn (80004052).
Evidence: nomination Section 7 read, 1980 photos viewed; Johnson Street
district addendum for later additions. 1894 two-storey white frame
clapboard false-front hall, 20 x 46 ft, front west to Johnson/Main St
with three interlocking Odd Fellows rings at false-front top, two 6-over-6
upper front windows, door + nine 6-over-6 windows south, two east-end
windows, brick chimneys north and south, wood-shingle gable roof,
strengthening-rod bolt squares; 1901 east extension; later one-storey
shed addition north and two-storey shed porch south (district addendum).
Match: point-in candidate 2153c793 (70.5 m2, 13.5x5.4 m) rejected as the
isolated southern building outside the Johnson St district cluster;
reassigned to named ce7c4526 'Odd Fellows Hall' (225.8 m2) in the district
cluster - name + position convergence. FootprintProblem: merged outline;
hall modelled in west block (14.6 m EW = 46 ft, width with N shed + S
porch = 11.5 m), east block left unmodelled as merged neighbour,
anchor unverified. u=east, v=north, front -u. No arguments; writes
candidate.gltf. No generator."""
FOOTPRINTS=[
 {'gersId': 'ce7c4526-8535-409c-b287-7044a1ea939e', 'version': 2, 'outline': [[-106.9912442, 44.6802331], [-106.991392, 44.6802327], [-106.9913916, 44.6801297], [-106.9912093, 44.6801301], [-106.9912095, 44.6801684], [-106.9911227, 44.6801686], [-106.9911231, 44.6802435], [-106.9912443, 44.6802433], [-106.9912442, 44.6802331]]},
]
import math, sys
from pathlib import Path

REF = "80004052"; NAME = "Odd Fellows Hall"
GERS = "ce7c4526-8535-409c-b287-7044a1ea939e"
ANG = 0; EAVE = 6.4; TOTAL = 8.2
WALL = [0.92, 0.91, 0.87, 1]; ROOF = [0.38, 0.34, 0.3, 1]
ACCENT = [0.3, 0.24, 0.2, 1]  # dark stack/door tone, not brick red
TEXTURE = "clapboard"
ANCHOR = (-106.9912420875, 44.680193675)
WKB = "010300000001000000090000006156838b70bf5ac00f14d3e01157464007616ef772bf5ac0bb1578dd11574640dde1c0f572bf5ac0e744717d0e5746406dbf21f96fbf5ac03a43cc800e574640027ff8f96fbf5ac0e6e214c20f574640b0b4e78d6ebf5ac01062c2c30f574640d933958f6ebf5ac086e81038125746402cb6ee8b70bf5ac05c696336125746406156838b70bf5ac00f14d3e011574640"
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
    s = UVSculptor(PTS, T, _th, gable_panel_step=2.4, shed_v_step=30.0)
    # Hall body 46 x 20 ft in west block of merged outline, false front west,
    # gable roof behind it, north shed addition, south two-storey porch.
    s.walls(-12.0, 2.0, -3.4, 2.7, 0, EAVE)
    s.roof_gable(-12.0, 2.0, -3.4, 2.7, EAVE, 8.0, axis="u", over=0.3)
    s.seg((-12.0, 2.7), (-12.0, -3.4), 0, TOTAL, "wall", off=0.06)  # false front
    s.walls(-11.0, 1.0, 2.7, 4.4, 0, 2.9, sides="NEW")         # north shed addition
    s.roof_shed_v(-11.0, 1.0, 2.7, 4.4, 3.3, 2.85, over=0.2)
    # East merged neighbour as a SEPARATE low volume so the merged footprint
    # is accounted for; not part of the NRHP hall, form estimated from the
    # outline only (footprintProblem one-of-several).
    s.walls(2.8, 9.3, -2.7, 5.4, 0, 3.6)
    s.roof_shed_v(2.8, 9.3, -2.7, 5.4, 3.75, 4.15, over=0.2, mat="accent")
    for t in (0.3, 0.7):
        s.win(((2.8, -2.7), (9.3, -2.7)), t, 1.1, 1.1, 2.7, mat="roof")
        s.win(((9.3, 5.4), (9.3, -2.7)), t, 1.1, 1.1, 2.7, mat="roof")
    # South two-storey porch (post-1980, district addendum): wood/white,
    # shallow shed roof, upper rail only so south windows stay visible.
    s.box(-11.0, 1.0, -6.6, -3.4, 2.95, 3.12, "trim")          # porch deck (wood)
    s.roof_shed_v(-11.0, 1.0, -6.6, -3.4, 5.65, 6.1, over=0.2)
    for u in (-10.6, -7.0, -3.4, 0.2):
        s.column(u, -6.4, 0, 5.65, r=0.13)
    # West false front: two 6-over-6 upper windows, three interlocking rings.
    for t in (0.3, 0.7):
        s.win(((-12.0, 2.7), (-12.0, -3.4)), t, 0.95, 4.5, 6.2, mat="roof")
    for vc in (-0.95, -0.35, 0.25):                             # three interlocking rings
        for i in range(14):
            a = 2 * math.pi * i / 14
            vv, hh = vc + 0.42 * math.cos(a), 7.28 + 0.42 * math.sin(a)
            s.box(-12.18, -12.08, vv - 0.07, vv + 0.07, hh - 0.07, hh + 0.07, "accent")
    for vc in (0.87, -1.57):                                    # 6-over-6 sash bars, front
        for h in (5.06, 5.63):
            s.box(-12.14, -12.08, vc - 0.47, vc + 0.47, h, h + 0.06, "trim")
    # South: door + windows both floors (nine 6-over-6 in nomination).
    s.win(((-12.0, -3.4), (2.0, -3.4)), 0.52, 1.0, 0.15, 2.6, "door", mat="accent")
    for t in (0.14, 0.32, 0.72, 0.9):
        s.win(((-12.0, -3.4), (2.0, -3.4)), t, 0.95, 1.15, 2.85, mat="roof")
    for t in (0.12, 0.3, 0.48, 0.66, 0.86):
        s.win(((-12.0, -3.4), (2.0, -3.4)), t, 0.95, 4.35, 6.05, mat="roof")
    # North windows, east-end windows, shed-addition window.
    for t in (0.2, 0.45, 0.7, 0.9):
        s.win(((2.0, 2.7), (-12.0, 2.7)), t, 0.95, 4.35, 6.05, mat="roof")
    for t in (0.3, 0.65):
        s.win(((2.0, 2.7), (-12.0, 2.7)), t, 0.95, 1.15, 2.85, mat="roof")
    s.win(((2.0, -3.4), (2.0, 2.7)), 0.5, 0.95, 1.15, 2.85, mat="roof")
    s.win(((2.0, -3.4), (2.0, 2.7)), 0.5, 0.95, 4.35, 6.05, mat="roof")
    s.win(((-11.0, 4.4), (1.0, 4.4)), 0.5, 1.1, 1.0, 2.3, mat="roof")
    # Brick chimneys north and south (tall exterior stacks in photos).
    s.box(-8.48, -8.02, -3.95, -3.4, 0, 8.8, "accent")         # slender south stack
    s.box(-8.48, -8.02, 2.7, 3.25, 0, 8.8, "accent")           # slender north stack
    # Materials/refinement: cornice band, foundation band, porch rails,
    # rod-bolt squares, chimney caps.
    s.seg((-12.0, 2.7), (-12.0, -3.4), 7.95, 8.22, "trim", off=0.14)
    s.band(-12.0, 2.0, -3.4, 2.7, 0, 0.5, mat="trim", off=0.07)
    s.rail(((-11.0, -6.55), (1.0, -6.55)), 3.12, 4.02, n=14)   # upper porch rail only
    for t in (0.2, 0.4, 0.6, 0.8):
        s.win(((-12.0, -3.4), (2.0, -3.4)), t, 0.28, 5.15, 5.45, mat="roof")
    s.box(-8.56, -7.94, -4.03, -3.32, 8.66, 8.82, "trim")
    s.box(-8.56, -7.94, 2.62, 3.33, 8.66, 8.82, "trim")
    for uc in (-10.04, -7.52, -1.92, 0.6):                      # south 6-over-6 sash bars
        for h in (1.72, 2.28):
            s.box(uc - 0.47, uc + 0.47, -3.52, -3.46, h, h + 0.06, "trim")
    for uc in (-10.32, -7.8, -5.28, -2.76, -0.04):
        for h in (4.92, 5.48):
            s.box(uc - 0.47, uc + 0.47, -3.52, -3.46, h, h + 0.06, "trim")

    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 "Two-storey false-front hall 20 x 46 ft: eave 6.4 m, gable ridge 8.0 m, false-front top 8.2 m, from nomination/photos.")

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate", stage=5, texture_from_stage=3, wall_color_from_stage=3,
                      extras={"held": True, "heldReason": "HELD stage3 mean 2.50; stage5 pending-rejudge; footprintProblem one-of-several, reassigned/merged, anchor unverified"}))
