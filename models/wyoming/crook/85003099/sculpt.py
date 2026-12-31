#!/usr/bin/env python3
"""Sundance School, 108 N Fourth St, Sundance (85003099).
Evidence: nomination Section 7 + Photos 1,3 viewed. Symmetrical buff
Minnelusa sandstone institutional building (1923, Link & Haire), two
stories over garden-level basement, reinforced-concrete watertable serving
as lintel for evenly spaced rectangular basement windows (nine bays front,
four sides/back), grouped solid four-bay window openings flanking the
entrance on both upper floors with shared concrete sills/lintels, pattern
repeated at back, single rectangular bays evenly spaced on sides, metal
multi-pane frames with wide centre mullion on front groupings, hipped
asphalt roof, brick side-wall chimney, slightly protruding front entrance
with gabled parapet wall + concrete cap, paired off-size half-story
windows, multipane transom + double metal doors, concrete surrounds/
quoined sides, decorative panel above transom, narrow sidelights, central
narrow opening in parapet end wall. Match: top candidate 321ab27e named
'Sundance School', 596.8 m2 clean 29.14x20.36 m rectangle, Overture
height 10.07 m. u SE along long axis, front (NE) facade v=+10.18.
Sculpt origin = footprint ring vertex-mean anchor.
No arguments; writes candidate.gltf beside itself. No generator, no photo textures."""
FOOTPRINTS=[
 {'gersId': '321ab27e-afd3-404e-8332-27eb32503c67', 'version': 2, 'outline': [[-104.3777383, 44.4060543], [-104.3779217, 44.4062824], [-104.3781441, 44.4061912], [-104.3779607, 44.405963], [-104.3777383, 44.4060543]]},
]
import math, sys
from pathlib import Path

REF = "85003099"; NAME = "Sundance School"
GERS = "321ab27e-afd3-404e-8332-27eb32503c67"
ANG = -60; EAVE = 8.6; TOTAL = 12.0
WALL = [0.74, 0.63, 0.46, 1]; ROOF = [0.33, 0.27, 0.22, 1]  # buff random-ashlar sandstone / dark asphalt hip (roof tone doubles as brick chimney)
ACCENT = [0.22, 0.19, 0.18, 1]; TEXTURE = "stone"  # dark sash; same tone reads as dark brick on the chimney
ANCHOR = (-104.37790062, 44.40610904)
WKB = "01030000000100000005000000963c43dd2c185ac039735996f9334640b87c7fde2f185ac05f78ca0f0134464039ab4f8333185ac025f6bf12fe334640176b138230185ac06a317898f6334640963c43dd2c185ac039735996f9334640"
CU, CV = -2.93, -2.04  # footprint centre offset in uv from vertex-mean anchor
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
    s.B.c = s.T(0, 0)

    def strip(p1, p2, w, mat, v):
        # thin strip in the vertical plane v=const between (u,h) points p1,p2
        du, dh = p2[0] - p1[0], p2[1] - p1[1]; L = math.hypot(du, dh) or 1
        nu, nh = -dh / L * w / 2, du / L * w / 2
        pts = [(p1[0] + nu, p1[1] + nh), (p1[0] - nu, p1[1] - nh),
               (p2[0] - nu, p2[1] - nh), (p2[0] + nu, p2[1] + nh)]
        s.B.g.quad(mat, *[P(s.T(u, v), h) for u, h in pts])

    def grouped(seg, centre_off, h0, h1):
        # solid four-bay grouping: four regular multi-pane bays, stone piers
        # between, wide centre mullion pier; shared concrete sill + lintel
        # are added by the caller as facade boxes.
        L = math.hypot(seg[1][0] - seg[0][0], seg[1][1] - seg[0][1])
        for du in (-2.55, -0.90, 0.90, 2.55):
            s.win(seg, (centre_off + du) / L, 1.32, h0, h1)

    def sill_lintel(uc, v_face, out):
        # shared concrete sill/lintel strips under/over one grouping,
        # only as wide as the grouping (no wrapping floor bands)
        va, vb = sorted((v_face - out * 0.02, v_face + out * 0.17))
        for h0, h1 in ((2.10, 2.30), (5.00, 5.22), (5.68, 5.90), (8.15, 8.44)):
            s.box(uc - 3.38, uc + 3.38, va, vb, h0, h1, "trim")

    # Massing: 29.14 x 20.36 m block, garden basement + two floors.
    s.walls(-14.57, 14.57, -10.18, 10.18, 0, EAVE)
    # Shallow hipped asphalt roof, deep eaves, long ridge (Photo 3).
    s.roof_hip(-14.57, 14.57, -10.18, 10.18, EAVE, 10.35, inset=9.2, over=1.0)
    # Entrance bay: deepened projection, stone gable parapet wall rising
    # clear of the hip eave, dark gabled roof behind the parapet.
    s.walls(-2.35, 2.35, 10.18, 11.55, 0, 9.9)
    s.roof_gable(-2.35, 2.35, 7.6, 11.55, 9.9, 12.0, axis="v", over=0.12)
    # Concrete coping on the parapet slopes, flattened horizontal cap
    # across the shoulders over the sidelights.
    strip((-2.42, 9.92), (-0.05, 12.04), 0.30, "trim", 11.70)
    strip((2.42, 9.92), (0.05, 12.04), 0.30, "trim", 11.70)
    s.box(-2.62, 2.62, 11.38, 11.72, 9.62, 9.92, "trim")
    # Brick side-wall chimney behind the entrance bay (Photo 1 stack
    # right of the tower), emerging through the hip, not on its front slope.
    s.chimney(-3.35, 8.55, 8.1, 11.9, w=1.05, mat="accent")

    front = ((-14.57, 10.18), (14.57, 10.18)); back = ((14.57, -10.18), (-14.57, -10.18))
    bay = ((-2.35, 11.55), (2.35, 11.55))
    # Grouped four-bay openings flanking the entrance, both floors,
    # repeated at the back, each with shared concrete sill/lintel.
    for uc in (-8.18, 8.18):
        grouped(front, uc + 14.57, 2.30, 5.00); grouped(front, uc + 14.57, 5.90, 8.15)
        sill_lintel(uc, 10.18, 1)
        grouped(back, 14.57 - uc, 2.30, 5.00); grouped(back, 14.57 - uc, 5.90, 8.15)
        sill_lintel(uc, -10.18, -1)
    # Basement bays under the watertable: nine-bay front rhythm
    # interrupted by the entrance bay (centre bay behind it), four back.
    for i in range(9):
        if i == 4:
            continue
        s.win(front, (i + 0.5) / 9, 0.9, 0.45, 1.45)
    for t in (0.2, 0.4, 0.6, 0.8):
        s.win(back, t, 0.9, 0.45, 1.45)
    # Narrow sidelights flanking the entrance grouping on the main
    # facade, at watertable/half-storey heights (not full-height slabs).
    for u in (-3.68, 3.68):
        t = (u + 14.57) / 29.14
        s.win(front, t, 0.45, 2.65, 4.65); s.win(front, t, 0.45, 6.05, 7.95)
    # Single rectangular side bays at the third-storey level only;
    # largely blank stone below, four basement bays per side.
    for seg in (((14.57, 10.18), (14.57, -10.18)), ((-14.57, -10.18), (-14.57, 10.18))):
        for t in (0.18, 0.39, 0.61, 0.82):
            s.win(seg, t, 1.2, 5.90, 8.15)
            s.win(seg, t, 0.9, 0.45, 1.45)
    # Entrance vertical grouping: pale double metal doors with glazed
    # upper panes, multipane transom, decorative concrete panel above,
    # paired off-size half-storey windows, grouped upper window,
    # narrow central parapet opening.
    def bay_t(u):
        return (u + 2.35) / 4.7
    s.win(bay, 0.5, 1.8, 0.85, 3.05, mat="trim")
    for u in (-0.45, 0.45):
        s.win(bay, bay_t(u), 0.60, 1.95, 2.82)
    s.box(-0.07, 0.07, 11.50, 11.74, 0.85, 3.05, "trim")
    s.win(bay, 0.5, 1.8, 3.16, 3.76)                       # multipane transom
    s.box(-1.18, 1.18, 11.42, 11.72, 3.90, 4.36, "trim")  # decorative panel
    s.win(bay, bay_t(-0.63), 0.86, 4.58, 6.08)            # paired half-storey,
    s.win(bay, bay_t(0.63), 0.86, 4.58, 6.34)             # off-size heights
    for u in (-0.86, 0.0, 0.86):                           # grouped upper window
        s.win(bay, bay_t(u), 0.72, 6.88, 8.95)
    s.box(-1.42, 1.42, 11.42, 11.72, 6.66, 6.88, "trim")  # shared sill
    s.box(-1.42, 1.42, 11.42, 11.72, 8.95, 9.22, "trim")  # shared lintel
    s.win(bay, 0.5, 0.45, 10.32, 11.32)                    # narrow parapet opening
    # Narrow windows in the entrance-bay side walls.
    s.win(((2.35, 10.18), (2.35, 11.55)), 0.55, 0.45, 6.05, 7.95)
    s.win(((-2.35, 11.55), (-2.35, 10.18)), 0.45, 0.45, 6.05, 7.95)
    s.steps(bay, 0.5, w=2.8, top=0.85, n=4)
    # Reinforced-concrete watertable, distinct and deeper than any
    # other band; it is the basement-window lintel.
    s.band(-14.57, 14.57, -10.18, 10.18, 1.45, 1.84, mat="trim", off=0.17)
    # Quoined entrance surrounds: continuous concrete corner piers on
    # the bay front corners (replacing the stage-3 dotted quoins).
    for cu_ in (-2.35, 2.35):
        s.box(cu_ - 0.16, cu_ + 0.16, 11.34, 11.70, 0, 9.62, "wall")
    # Fire escape on the back (Photo 3): upper platform + door,
    # zigzag stair to a mid landing and the ground, dark metal.
    s.win(back, (14.57 - 3.4) / 29.14, 0.95, 5.75, 7.85, "door")
    s.box(1.6, 5.2, -11.25, -10.18, 5.58, 5.72, "accent")   # upper platform
    s.box(-2.6, 1.6, -11.25, -10.18, 2.82, 2.96, "accent")  # mid landing
    for i in range(9):                                       # upper flight treads
        u = 4.9 - i * 0.42; h = 5.58 - i * 0.31
        s.box(u - 0.24, u + 0.24, -11.20, -10.30, h - 0.07, h, "accent")
    for i in range(8):                                       # lower flight treads
        u = -2.3 + i * 0.42; h = 2.82 - i * 0.35
        s.box(u - 0.24, u + 0.24, -11.20, -10.30, h - 0.07, h, "accent")
    strip((5.1, 6.55), (1.7, 3.80), 0.07, "accent", -11.28)   # rails
    strip((-2.5, 3.80), (0.9, 0.95), 0.07, "accent", -11.28)
    strip((1.6, 6.55), (5.2, 6.55), 0.07, "accent", -11.28)
    for u, h0 in ((5.1, 5.72), (3.4, 4.45), (1.7, 2.96), (-0.8, 1.75), (-2.5, 2.96)):
        s.box(u - 0.035, u + 0.035, -11.32, -11.24, h0, h0 + 0.85, "accent")
    return s


SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 "Garden basement + two floors, eave 8.6 m, shallow hip ridge 10.35 m with deep eaves (Overture height 10.07 m), entrance gable parapet 12.0 m, brick chimney 11.9 m.")

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate", stage=5, texture_from_stage=3, wall_color_from_stage=3,
                      extras={"held": True,
                              "heldReason": "pending-rejudge after stage-5 fix round (judge mean 2.60); named clean-rectangle match 321ab27e 29.14x20.36m; front taken as NE long facade (assumed orientation); anchor unverified"}))
