#!/usr/bin/env python3
"""Big Red Ranch Complex, off U.S. 14/16, Ucross (84000437).
Evidence: nomination Section 7 + Specific Features and Jan 1983 Photos
viewed. 1882 two-storey 5,000 sq ft plain Victorian frame ranch house,
red clapboard, predominantly hipped wood-shingle roof, three wood
porches (west front 22x7 ft, south 22x7 ft, east at north end 17x7 ft),
four internal brick chimneys, tall 7x3 ft 4/4 windows first floor and
5x3 ft 2/2 second floor (counts per elevation in Specific Features).
Complex: contributing ornate outhouse (SE yard) and non-contributing
70x66 ft barn (candidate 5feca3bd, 465.7 m2, north) NOT modelled.
Match: 5d89457f (304.6 m2, polygon-overlap) is the only candidate at
house scale (body+porch strips fill its 13.2x21.7 m main rectangle plus
NW leg); 104/73/132 m2 neighbours too small, 465.7 m2 is the barn.
East porch projects east of the outline (footprintProblem, flagged).
u=east, v=north. No arguments; writes candidate.gltf. No generator."""
FOOTPRINTS=[
 {'gersId': '5d89457f-4b9e-473d-8043-a733bdcfd3aa', 'version': 4, 'outline': [[-106.52715, 44.565166], [-106.527217, 44.565166], [-106.527213, 44.56494], [-106.527047, 44.564941], [-106.52705, 44.565136], [-106.527149, 44.565136], [-106.52715, 44.565166]]},
]
import math, sys
from pathlib import Path

REF = "84000437"; NAME = "Big Red Ranch Complex"
GERS = "5d89457f-4b9e-473d-8043-a733bdcfd3aa"
ANG = 0; EAVE = 6.3; TOTAL = 8.9
WALL = [0.58, 0.18, 0.13, 1]; ROOF = [0.40, 0.34, 0.28, 1]  # stage-5: wood-shingle tone, not near-black
ACCENT = [0.42, 0.2, 0.15, 1]; TEXTURE = "clapboard"  # accent=brick chimney/door
ANCHOR = (-106.52713766666666, 44.56508083333333)
WKB = "0103000000010000000700000088855ad3bca15ac0d367075c574846404b395fecbda15ac0d367075c57484640ab4198dbbda15ac0e31934f44f4846401d1d5723bba15ac0b39597fc4f484640d656ec2fbba15ac069e55e60564846409fc728cfbca15ac069e55e605648464088855ad3bca15ac0d367075c57484640"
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
    s.B.c = s.T(1.4, -3.7)
    def win44(seg, t, w, h0, h1):
        # 7x3 ft 4/4 sash: rect() gives trim, centre mullion + meeting
        # rail; add the two extra horizontal sash bars (regular rhythm).
        s.win(seg, t, w, h0, h1, mat="roof")
        for f in (0.25, 0.75):
            hh = h0 + (h1 - h0) * f
            s.B.poly(s.T(*seg[0]), s.T(*seg[1]), t, w,
                     [(-.5, hh - .03), (.5, hh - .03), (.5, hh + .03), (-.5, hh + .03)],
                     "trim", 0.095)
    # Stage 5 massing (judge largest discrepancy): the intersecting
    # gable-front wing at the north-west is FULL two-storey height
    # (Jan 1983 west-front photo: paired windows on its west gable
    # face, chimney at its ridge junction, west porch against the
    # hipped main block south of it), not the stage-3 low leg. Wing
    # extent v=3.6..9.41 is inferred from the photo + footprint NW
    # leg; kitchen/post-office leg identity remains uncertain.
    s.walls(-4.1, 7.0, -13.5, 6.1, 0, EAVE)                     # hipped main block
    s.roof_hip(-4.1, 7.0, -13.5, 6.1, EAVE, TOTAL, inset=5.2, over=0.35)
    s.walls(-6.29, -0.9, 3.6, 9.41, 0, EAVE)                    # full-height gable wing
    s.roof_gable(-6.29, -0.9, 3.6, 9.41, EAVE, 8.55, axis="u", over=0.3)
    # Three documented porches: west front + south inside footprint
    # strips, east (north end) projecting beyond the outline (kept
    # at documented size; footprintProblem wrong-shape, not shrunk).
    # Wood decks (roof mat), not pale trim.
    s.box(-6.2, -4.1, -6.0, 0.7, 0, 0.45, "roof")                # west porch 22x7 ft
    s.roof_shed_u(-6.35, -4.0, -6.15, 0.85, 3.0, 3.6, over=0.12)
    s.box(-6.35, -6.2, -6.15, 0.85, 2.82, 3.02, "trim")          # porch fascia
    s.box(-4.1, 2.6, -15.57, -13.5, 0, 0.45, "roof")             # south porch 22x7 ft
    s.roof_shed_v(-4.25, 2.75, -15.7, -13.4, 3.0, 3.6, over=0.12)
    s.box(-4.25, 2.75, -15.72, -15.57, 2.82, 3.02, "trim")
    s.box(7.0, 9.1, 0.9, 6.1, 0, 0.45, "roof")                   # east porch 17x7 ft
    s.roof_shed_u(6.9, 9.25, 0.75, 6.25, 3.6, 3.0, over=0.12)
    s.box(9.1, 9.25, 0.75, 6.25, 2.82, 3.02, "trim")
    for v in (-5.7, -3.9, -2.1, -0.3):                           # west: 4 white columns
        s.column(-6.0, v, 0.45, 3.05, 0.11, "trim")
    for u in (-3.8, -1.9, 0.0, 2.3):                             # south: 4 columns
        s.column(u, -15.3, 0.45, 3.05, 0.11, "trim")
    for u in (-4.0, 2.5):                                        # south: 2 pilasters
        s.box(u - 0.09, u + 0.09, -13.62, -13.44, 0.45, 3.05, "trim")
    for v in (1.4, 5.6):                                         # east: 2 columns
        s.column(8.9, v, 0.45, 3.05, 0.11, "trim")
    s.box(6.94, 7.12, 3.41, 3.59, 0.45, 3.05, "trim")            # east: 1 pilaster
    # Four internal brick chimneys: three on/near the main ridge line
    # (photos show two ridge chimneys + wing-junction chimney), one
    # at the wing ridge junction; exact positions photo-inferred.
    for (u, v) in ((1.45, -7.6), (1.45, -2.6), (1.45, 1.8), (-1.6, 6.5)):
        s.chimney(u, v, 5.5, 9.55, w=0.75, mat="accent")
    # Openings: Specific Features counts/sizes, doors clear of the
    # window rhythm. West total 6x 7ft 1st + 4x 5ft 2nd includes the
    # wing gable-face paired windows (photo).
    WG = ((-6.29, 9.41), (-6.29, 3.6))                           # wing west gable face
    for t in (0.40, 0.60):
        win44(WG, t, 0.91, 0.8, 2.93)
        s.win(WG, t, 0.91, 3.95, 5.47, mat="roof")
    s.win(WG, 0.5, 0.61, 6.55, 7.46, mat="roof")                 # attic 2x3 ft
    W = ((-4.1, 3.6), (-4.1, -13.5))                             # main west, south of wing
    for t in (0.08, 0.30, 0.72, 0.92):                           # door at t=0.51 clear
        win44(W, t, 0.91, 0.8, 2.93)
    for t in (0.30, 0.72):
        s.win(W, t, 0.91, 3.95, 5.47, mat="roof")
    S = ((-4.1, -13.5), (7.0, -13.5))                            # south: 4x 7ft 1st
    for t in (0.14, 0.32, 0.68, 0.86):                           # door at t=0.5 clear
        win44(S, t, 0.91, 0.8, 2.93)
    for t in (0.33, 0.67):                                       # south upper 2x 7ft
        win44(S, t, 0.91, 3.8, 5.93)
    for t in (0.16, 0.50, 0.84):                                 # south upper 3x 5ft, regular rhythm
        s.win(S, t, 0.91, 3.95, 5.47, mat="roof")
    E = ((7.0, -13.5), (7.0, 6.1))                               # east: 4 + 4
    for t in (0.12, 0.34, 0.56, 0.76):                           # door at t=0.92 clear
        win44(E, t, 0.91, 0.8, 2.93)
        s.win(E, t, 0.91, 3.95, 5.47, mat="roof")
    N = ((7.0, 6.1), (-0.9, 6.1))                                # north small windows
    s.win(N, 0.35, 0.61, 1.2, 2.42, mat="roof")                  # new 2x4 ft 4/4
    s.win(N, 0.65, 0.91, 3.95, 5.17, mat="roof")                 # original 4x3 ft 2/2
    s.win(W, 0.51, 1.05, 0.45, 2.75, "door", mat="accent")       # west front door
    s.win(S, 0.5, 1.05, 0.45, 2.75, "door", mat="accent")        # south door, stained-glass transom
    s.win(E, 0.92, 1.0, 0.45, 2.7, "door", mat="accent")         # east porch door
    # Foundation band in brick accent; unsupported stage-3 eave
    # brackets and white corner boards REMOVED (judge fix 5).
    s.band(-4.1, 7.0, -13.5, 6.1, 0, 0.55, mat="accent", off=0.08)
    s.band(-6.29, -0.9, 3.6, 9.41, 0, 0.55, mat="accent", off=0.08)
    s.steps(((-6.2, -6.0), (-6.2, 0.7)), 0.5, w=1.8, top=0.45, n=3)
    for h, off in ((0.45, 0.3), (0.3, 0.62), (0.15, 0.94)):
        s.box(0.55, 2.35, -15.57 - off - 0.17, -15.57 - off + 0.17, 0, h, "accent")  # 3 brick steps, south
    for h, off in ((0.45, 0.3), (0.22, 0.62)):
        s.box(9.1 + off - 0.17, 9.1 + off + 0.17, 2.7, 4.3, 0, h, "accent")          # 2 brick steps, east
    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 "Two-storey red clapboard house, eave 6.3 m, hipped ridge 8.9 m, chimneys 9.55 m, from 7 ft first-floor windows and Jan 1983 photo proportion; complex-partial (outhouse/barn unmodelled); stage-5 full-height gable wing, HELD pending rejudge.")

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate", stage=5, texture_from_stage=3, wall_color_from_stage=3,
                      extras={"held": True, "heldReason": "HELD stage-3 mean 2.8, stage-5 PENDING-REJUDGE; complex-partial principal house only, contributing outhouse unmodelled (SE-yard position not evidenced), east porch projects beyond outline (footprintProblem wrong-shape), anchor unverified"}))
