#!/usr/bin/env python3
"""Sundance State Bank, 301 Main St, Sundance (84003660).
Evidence: nomination Section 7 + Photos 1,3 viewed. Two stories of
quarry-faced Reuter Canyon sandstone (1914), coursed blocks, flat stone
sills/radiating flat-arch heads, large evenly spaced windows (glass
replaced by textured glass block), recessed southwest entry with single
unfluted Doric column on square quarry-faced pedestal, oversized transoms,
oversized window between two front doors, molded stone cove belt course
above first floor with relief sign panel SUNDANCE STATE BANK, exaggerated
parapet with cove belt course, arched brackets, finished panels, corner
ornaments, semicircular 1914 date stone capping front facade. Photos show
a one-story stone wing adjoining the front facade to the NE with glass-block
windows and its own door. Match: top candidate 60c4db55 named 'Sundance
State Bank Building', 314.6 m2 skewed quad ~18.8x18.5 m = main block +
wing merged; modelled as 10.6 m-wide two-story main block 18 m deep +
6.8 m one-story wing 12.5 m deep, fronts aligned. u NE along front (SE)
facade, v NW into depth, SW side facade at u=-8.8.
Sculpt origin = footprint ring vertex-mean anchor.
No arguments; writes candidate.gltf beside itself. No generator, no photo textures."""
FOOTPRINTS=[
 {'gersId': '60c4db55-cfa4-4664-b2de-d17e35105bdb', 'version': 2, 'outline': [[-104.3797479, 44.4061467], [-104.3799319, 44.406086], [-104.3798275, 44.4059381], [-104.3796222, 44.4060039], [-104.3797479, 44.4061467]]},
]
import math, sys
from pathlib import Path

REF = "84003660"; NAME = "Sundance State Bank"
GERS = "60c4db55-cfa4-4664-b2de-d17e35105bdb"
ANG = 24; EAVE = 8.6; TOTAL = 10.35
WALL = [0.66, 0.56, 0.44, 1]; ROOF = [0.38, 0.35, 0.32, 1]  # quarry sandstone / flat roof
ACCENT = [0.74, 0.75, 0.68, 1]; TEXTURE = "stone"  # glass-block accent
ANCHOR = (-104.37977548, 44.40606428)
WKB = "0103000000010000000500000061ce22ca4d185ac06df0749dfc334640424de3cd50185ac086ae44a0fa334640c6a700184f185ac0a6d997c7f53346407a75e9ba4b185ac0344690eff733464061ce22ca4d185ac06df0749dfc334640"
CU, CV = -0.4, -1.82  # model centre offset in uv from vertex-mean anchor
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, P
from manual_lib import Builder
PANEL=[True,2.4]
install_panelization(Builder,PANEL)

PTS = footprint_from_wkb(WKB, *ANCHOR)
_T0, _th = uv_transform(ANG)
def T(u, v): return _T0(u + CU, v + CV)


def build():
    s = UVSculptor(PTS, T, _th, gable_panel_step=2.4)
    s.B.c = s.T(-1.0, -1.8)
    def strip(seg, t, w, h0, h1, mat="trim", off=0.16):
        s.B.poly(s.T(*seg[0]), s.T(*seg[1]), t, w, [(-.5, h0), (.5, h0), (.5, h1), (-.5, h1)], mat, off)
    # Masses follow the skewed merged footprint quad itself (model coords;
    # CU/CV roots them on the outline): front v=-9.28, back v~9.2, sides
    # slanting in toward the back. Main/wing junction at u=1.5 (10.6 m main
    # front), wing 12.5 m deep -- split estimated from photos, not surveyed.
    main = [(-9.1, -9.28), (1.5, -9.28), (1.5, 9.17), (-10.0, 9.12)]
    wing = [(1.5, -9.28), (8.8, -9.28), (6.98, 3.22), (1.5, 3.22)]
    s.prism(main, 0, EAVE, mat="wall", cap="roof")             # two-story main, flat roof
    s.prism(wing, 0, 4.4, mat="wall", cap="roof")              # one-story NE wing
    # coursed quarry-faced sandstone: horizontal course lines on front/side
    front = ((-9.1, -9.28), (1.5, -9.28)); wingf = ((1.5, -9.28), (8.8, -9.28))
    side = ((-10.0, 9.12), (-9.1, -9.28)); east = ((1.5, -9.28), (1.5, 9.17))
    winge = ((8.8, -9.28), (6.98, 3.22))
    for seg, ln, nc in ((front, 10.6, 9), (wingf, 7.3, 4), (side, 18.4, 9)):
        for i in range(nc):
            strip(seg, 0.5, ln, 0.95 + i * 0.92, 1.0 + i * 0.92, mat="roof", off=0.05)
    s.chimney(-2, 6.5, 8.4, 9.6, w=0.8, mat="wall")            # rear chimney (photo 3)
    def glass(seg, t, w, h0, h1):
        # pale glass-block window: block grid, flat stone sill + flat-arch head
        s.win(seg, t, w, h0, h1)
        L = math.hypot(seg[1][0] - seg[0][0], seg[1][1] - seg[0][1])
        for f in (0.25, 0.5, 0.75):
            strip(seg, t, w, h0 + (h1 - h0) * f - 0.035, h0 + (h1 - h0) * f + 0.035, off=0.2)
        for d in (-w / 6, w / 6):
            strip(seg, t + d / L, 0.07, h0, h1, off=0.2)
        strip(seg, t, w + 0.34, h0 - 0.2, h0 - 0.03)           # stone sill
        strip(seg, t, w + 0.34, h1 + 0.03, h1 + 0.24)          # radiating flat-arch head
    # recessed SW entry: shadowed recess, Doric column/pedestal proud of facade
    strip(front, 0.085, 1.9, 0, 4.05, mat="accent", off=0.02)
    s.win(front, 0.085, 1.15, 0, 3.2, "door")
    glass(front, 0.085, 1.5, 3.3, 4.0)                         # oversized transom
    for d in (-0.82, 0.82):
        strip(front, 0.085 + d / 10.6, 0.42, 0.4, 3.2, mat="accent")  # sidelights
    s.column(-8.55, -9.85, 0.62, 4.12, r=0.24, mat="trim")     # unfluted Doric column
    s.box(-9.05, -8.05, -10.35, -9.35, 0, 0.62, "wall")        # quarry-faced pedestal
    s.steps(front, 0.085, w=2.4, top=0.35, n=2)
    glass(front, 0.47, 2.7, 0.9, 3.85)                         # oversized window between doors
    s.win(front, 0.87, 1.15, 0, 3.2, "door"); glass(front, 0.87, 1.4, 3.3, 4.0)
    for t in (0.17, 0.377, 0.585, 0.792):
        glass(front, t, 1.15, 5.2, 7.85)                       # four upper front windows
    # relief sign panel in stone (not a blank cream band) + letter ticks
    s.box(-8.9, 1.3, -9.52, -9.22, 4.28, 4.98, "wall")
    s.box(-8.9, 1.3, -9.56, -9.5, 4.9, 5.02, "trim")
    s.box(-8.9, 1.3, -9.56, -9.5, 4.24, 4.36, "trim")
    for i in range(19):
        u = -8.35 + i * 0.5
        s.box(u - 0.13, u + 0.13, -9.58, -9.5, 4.48, 4.8, "trim")
    # cove belt courses (stepped, proud) above sign + at parapet
    s.seg((-9.1, -9.28), (1.5, -9.28), 5.02, 5.22, "trim", 0.16)
    s.seg((-9.1, -9.28), (1.5, -9.28), 5.22, 5.34, "trim", 0.26)
    s.seg((-10.0, 9.12), (-9.1, -9.28), 5.02, 5.22, "trim", 0.16)
    # exaggerated parapet: raised/thick front, wrapping the SW side, with
    # arched brackets, finished panels, corner ornaments, date stone
    s.seg((-9.1, -9.28), (1.5, -9.28), EAVE, 9.42, "wall", 0.1)
    s.seg((-9.1, -9.28), (1.5, -9.28), 9.42, 9.58, "trim", 0.16)
    s.seg((-10.0, 9.12), (-9.1, -9.28), EAVE, 9.18, "wall", 0.1)   # side wrap
    s.seg((-10.0, 9.12), (-9.1, -9.28), 9.18, 9.32, "trim", 0.16)
    s.seg((1.5, 9.17), (-10.0, 9.12), EAVE, 8.98, "wall", 0.08)    # back parapet
    s.seg((1.5, -9.28), (1.5, 9.17), EAVE, 8.98, "wall", 0.08)     # east parapet
    for t in (0.17, 0.377, 0.585, 0.792):                      # finished panels + brackets
        u = -9.1 + t * 10.6
        s.box(u - 0.58, u + 0.58, -9.58, -9.36, 8.78, 9.28, "trim")
        s.box(u - 0.16, u + 0.16, -9.66, -9.4, 8.55, 8.82, "wall")
    for i in range(6):                                         # side parapet panels
        t = 0.1 + i * 0.16
        u = -9.1 + (-10.0 + 9.1) * (1 - t); v = -9.28 + 18.4 * t
        s.box(u - 0.42, u + 0.1, v - 0.55, v + 0.55, 8.74, 9.12, "trim")
    for cu_ in (-9.1, 1.5):                                    # corner ornaments
        s.box(cu_ - 0.3, cu_ + 0.3, -9.62, -9.05, 9.42, 9.72, "trim")
    s.win(front, 0.5, 1.7, 8.72, 10.35, "disc", mat="trim")    # semicircular 1914 date stone
    for d in (-0.45, -0.15, 0.15, 0.45):
        strip(front, 0.5 + d / 10.6, 0.16, 9.62, 9.92, mat="accent", off=0.22)
    # wing openings (front + east side evidenced in Photo 3)
    for t in (0.27, 0.79):
        glass(wingf, t, 1.4, 1.15, 3.1)
    s.win(wingf, 0.53, 1.05, 0, 2.9, "door")
    s.win(winge, 0.52, 1.05, 0, 2.9, "door")
    glass(winge, 0.2, 1.3, 1.15, 3.1); glass(winge, 0.84, 1.3, 1.15, 3.1)
    for i in range(4):                                         # wing parapet cap all sides
        s.seg(wing[i], wing[(i + 1) % 4], 4.08, 4.46, "trim", 0.1)
    for t in (0.16, 0.38, 0.6, 0.82):                          # SW side, evenly spaced
        glass(side, t, 1.9, 0.9, 3.85); glass(side, t, 1.15, 5.2, 7.85)
    for t in (0.08, 0.24, 0.4, 0.56):                          # narrow upper windows over wing
        glass(east, t, 0.82, 5.2, 7.85)
    # (rear windows removed: no photo evidence; rear chimney retained)
    s.band(-9.1, 1.5, -9.28, -8.9, 0, 0.5, mat="trim", off=0.07)  # plinth
    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 "Two-story sandstone main block eave/parapet 8.6 m, raised front parapet 9.35 m, date stone to 9.55 m; one-story wing 4.4 m (photo proportion).")

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate", stage=5, texture_from_stage=3, wall_color_from_stage=3,
                      extras={"held": True, "stage": 5, "status": "pending-rejudge",
                              "heldReason": "pending-rejudge after stage-5 fix; named match 60c4db55 but footprint is skewed quad merging main block+one-story wing (footprintProblem evidence in README); anchor unverified"}))
