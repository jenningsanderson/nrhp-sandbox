#!/usr/bin/env python3
"""Evidence: nomination Section 7 + Photos 1-6 viewed. Two-storey Victorian
wood-frame house 31x45 ft (9.4x13.7 m), clapboard first storey, decorative
shingle second storey, half-timbered attic gables with windows, large front
porch full width, side porch to back parlor, back porch to kitchen, carved
front door with transom, 9-over-1 double-hung windows 26x76 in repeated
smaller on second floor, two chimneys, master bedroom over bay.
Match: point-in-footprint 11a32be8 (9.7x13.0 m, 127 m2) accepted - matches
31x45 ft; named 'John D. Conley House' footprint 85f391c2 45 m east
(11.5x17.0 m, 175 m2) REJECTED as misplaced name on a neighbour.
u east across front, v north; front (Ivinson) v=+6.5. Anchor = footprint
ring vertex-mean. No arguments; writes candidate.gltf beside itself
(= rounds/stage-5.gltf). No generator, no photo textures.
Stage 5: HELD stage-3 judge fixes (mean 3.30) - boxed regular 9/1 sash
frames (no triangular-shard openings), explicit full-width front porch
(square columns, beam, cutout frieze, return rails), carved door +
operating transom framed, clapboard-vs-shingle storey contrast and
half-timber gable pattern strengthened. Pending re-judge."""
FOOTPRINTS=[
 {'gersId': '11a32be8-5002-4b59-b436-3b47dc3121fa', 'version': 3, 'outline': [[-105.587716, 41.3114735], [-105.5878317, 41.3114825], [-105.5878478, 41.3113656], [-105.5877321, 41.3113566], [-105.587716, 41.3114735]]},
]
import math, shutil, sys
from pathlib import Path

REF = "80004299"; NAME = "John D. Conley House"
GERS = "11a32be8-5002-4b59-b436-3b47dc3121fa"
ANG = -5.9; EAVE = 6.3; TOTAL = 9.7
WALL = [0.80, 0.74, 0.62, 1]; ROOF = [0.34, 0.30, 0.27, 1]
ACCENT = [0.24, 0.29, 0.25, 1]; TEXTURE = "clapboard"
ANCHOR = (-105.5877819, 41.31141955)
WKB = "0103000000010000000500000080d591239d655ac00b09185ddea7444055c3d9089f655ac05e6397a8dea74440a301614c9f655ac0ba8cf6d3daa74440cd1319679d655ac067327788daa7444080d591239d655ac00b09185ddea74440"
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
    s.B.c = s.T(0, 0)
    # STAGE 1 massing: 9.7x13.0 m footprint, two storeys to 6.3 m eave,
    # main ridge N-S (front/rear half-timbered gables), cross gable over
    # front half giving east/west gables (Photos 1-2), east bay, porches
    s.walls(-4.85, 4.85, -6.5, 6.5, 0, EAVE)
    s.roof_gable(-4.85, 4.85, -6.5, 6.5, EAVE, TOTAL, axis="v", over=0.45)
    s.roof_gable(-4.85, 4.85, 0.2, 6.5, EAVE, 9.2, axis="u", over=0.45)
    s.box(4.85, 5.55, -0.6, 2.2, 0, EAVE, "wall")          # east bay
    s.roof_hip(4.8, 5.6, -0.7, 2.3, EAVE, 7.3, 0.7, over=0.18)
    s.box(-4.85, 4.85, 6.5, 8.35, 0, 0.45, "trim")         # front porch deck
    s.roof_hip(-4.95, 4.95, 6.4, 8.5, 3.15, 4.05, 1.6, over=0.22)
    for u in (-4.6, -2.3, 0, 2.3, 4.6):
        s.column(u, 8.15, 0.45, 3.15, r=0.09)
    s.box(-5.7, -4.85, -3.4, -0.8, 0, 0.4, "trim")         # side porch (west)
    s.roof_shed_u(-5.85, -4.8, -3.55, -0.65, 2.75, 3.35, over=0.15)
    for v in (-3.2, -1.0):
        s.column(-5.55, v, 0.4, 2.8, r=0.08)
    s.box(-2.6, 1.2, -8.0, -6.5, 0, 0.4, "trim")           # back porch
    s.roof_shed_v(-2.75, 1.35, -8.15, -6.4, 2.7, 3.3, over=0.15)
    for u in (-2.4, 1.0):
        s.column(u, -7.85, 0.4, 2.75, r=0.08)
    s.chimney(-1.4, 2.6, 7.6, 10.35, w=0.62, mat="accent")  # two chimneys
    s.chimney(1.7, -3.4, 7.6, 10.35, w=0.62, mat="accent")
    # STAGE 2 openings: 9/1 tall windows, smaller repeat above; carved
    # front door + transom right of centre (Photo 1), porch rail/steps
    front = ((4.85, 6.5), (-4.85, 6.5)); rear = ((-4.85, -6.5), (4.85, -6.5))
    east = ((4.85, -6.5), (4.85, 6.5)); west = ((-4.85, 6.5), (-4.85, -6.5))
    def tf(u): return (4.85 - u) / 9.7
    for u in (-3.1, -0.4):
        s.win(front, tf(u), 0.95, 0.95, 2.85)
    s.win(front, tf(2.2), 1.05, 0.45, 2.6, "door")
    s.win(front, tf(2.2), 1.05, 2.7, 3.05)
    for u in (-3.1, -0.4, 2.2):
        s.win(front, tf(u), 0.8, 3.95, 5.65)
    s.win(front, tf(0), 0.85, 7.15, 8.45)
    for v in (-4.6, 3.6, 5.4):
        s.win(east, (v + 6.5) / 13.0, 0.85, 0.95, 2.85)
        s.win(east, (v + 6.5) / 13.0, 0.75, 3.95, 5.65)
    bay = ((5.55, -0.6), (5.55, 2.2))
    s.win(bay, 0.5, 1.5, 0.95, 2.85); s.win(bay, 0.5, 1.3, 3.95, 5.65)
    for v in (1.6, 4.2):
        s.win(west, (6.5 - v) / 13.0, 0.85, 0.95, 2.85)
        s.win(west, (6.5 - v) / 13.0, 0.75, 3.95, 5.65)
    s.win(west, (6.5 + 2.1) / 13.0, 0.95, 0.4, 2.5, "door")
    for u in (-3.2, 2.9):
        s.win(rear, (u + 4.85) / 9.7, 0.85, 0.95, 2.85)
        s.win(rear, (u + 4.85) / 9.7, 0.75, 3.95, 5.65)
    s.win(rear, 0.5, 0.8, 7.15, 8.45)
    s.win(rear, (-0.7 + 4.85) / 9.7, 0.95, 0.4, 2.5, "door")
    s.rail(((-4.7, 8.2), (0.9, 8.2)), 0.45, 1.25, n=14)
    s.rail(((3.5, 8.2), (4.7, 8.2)), 0.45, 1.25, n=3)
    s.steps(((0.9, 8.35), (3.5, 8.35)), 0.5, w=1.7, top=0.45, n=3)
    # STAGE 3 materials/refinement: clapboard below, shingle band above,
    # half-timbering on front/rear gables, porch frieze cutouts, foundation
    s.band(-4.85, 4.85, -6.5, 6.5, 3.28, 3.48, "trim", 0.07)
    s.band(-4.85, 4.85, -6.5, 6.5, 6.05, 6.3, "trim", 0.09)
    for h in (3.9, 4.5, 5.1, 5.7):
        s.band(-4.85, 4.85, -6.5, 6.5, h, h + 0.05, "accent", 0.035)
    for h in (0.9, 1.5, 2.1, 2.7):
        s.band(-4.85, 4.85, -6.5, 6.5, h, h + 0.04, "trim", 0.03)
    for v, sgn in ((6.52, 1), (-6.52, -1)):
        for u in (-3.2, -1.6, 1.6, 3.2):
            hh = TOTAL - abs(u) / 4.85 * (TOTAL - EAVE) - 0.15
            s.box(u - 0.07, u + 0.07, v - 0.05, v + 0.05, EAVE, hh, "accent")
        s.box(-3.4, 3.4, v - 0.05, v + 0.05, 7.55, 7.7, "accent")
        s.box(-1.7, 1.7, v - 0.05, v + 0.05, 8.55, 8.68, "accent")
    s.seg((-4.85, 8.42), (4.85, 8.42), 2.82, 3.15, "trim", 0.04)
    for i in range(16):
        u = -4.5 + i * 0.6
        s.box(u - 0.11, u + 0.11, 8.4, 8.5, 2.9, 3.08, "accent")
    s.band(-4.85, 4.85, -6.5, 6.5, 0, 0.55, "accent", 0.06)
    s.brackets(front, 6.05, n=10)
    # STAGE 5 judge fixes. (a) Regular 9/1 sash: solid boxed trim frame,
    # meeting rail, and 3x3 muntin grid in the UPPER sash only (nine
    # lights over one), proud of the wall so every opening reads as a
    # rectangle, never a fan/triangle. fb = front/back wall (v=+-6.5),
    # sd = side wall (u=+-4.85, bay u=5.55).
    def fb(u, w, h0, h1, sgn):
        v0, v1 = (6.48, 6.72) if sgn > 0 else (-6.72, -6.48)
        s.box(u - w / 2, u + w / 2, 6.5, 6.66, h0, h1, "accent") if sgn > 0 \
            else s.box(u - w / 2, u + w / 2, -6.66, -6.5, h0, h1, "accent")
        for du in (-w / 2 - 0.05, w / 2 + 0.05):
            s.box(u + du - 0.06, u + du + 0.06, v0, v1, h0 - 0.08, h1 + 0.08, "trim")
        s.box(u - w / 2 - 0.11, u + w / 2 + 0.11, v0, v1, h1, h1 + 0.12, "trim")
        s.box(u - w / 2 - 0.14, u + w / 2 + 0.14, v0, v1, h0 - 0.14, h0, "trim")
        mid = (h0 + h1) / 2
        s.box(u - w / 2, u + w / 2, v0, v1, mid - 0.045, mid + 0.045, "trim")
        for du in (-w / 6, w / 6):                      # upper-sash muntins
            s.box(u + du - 0.025, u + du + 0.025, v0, v1, mid, h1, "trim")
        for f in (1 / 3, 2 / 3):
            hh = mid + (h1 - mid) * f
            s.box(u - w / 2, u + w / 2, v0, v1, hh - 0.025, hh + 0.025, "trim")
    def sd(v, w, h0, h1, uplane, sgn):
        u0, u1 = (uplane - 0.02, uplane + 0.22) if sgn > 0 else (uplane - 0.22, uplane + 0.02)
        if sgn > 0:
            s.box(uplane, uplane + 0.16, v - w / 2, v + w / 2, h0, h1, "accent")
        else:
            s.box(uplane - 0.16, uplane, v - w / 2, v + w / 2, h0, h1, "accent")
        for dv in (-w / 2 - 0.05, w / 2 + 0.05):
            s.box(u0, u1, v + dv - 0.06, v + dv + 0.06, h0 - 0.08, h1 + 0.08, "trim")
        s.box(u0, u1, v - w / 2 - 0.11, v + w / 2 + 0.11, h1, h1 + 0.12, "trim")
        s.box(u0, u1, v - w / 2 - 0.14, v + w / 2 + 0.14, h0 - 0.14, h0, "trim")
        mid = (h0 + h1) / 2
        s.box(u0, u1, v - w / 2, v + w / 2, mid - 0.045, mid + 0.045, "trim")
        for dv in (-w / 6, w / 6):
            s.box(u0, u1, v + dv - 0.025, v + dv + 0.025, mid, h1, "trim")
        for f in (1 / 3, 2 / 3):
            hh = mid + (h1 - mid) * f
            s.box(u0, u1, v - w / 2, v + w / 2, hh - 0.025, hh + 0.025, "trim")
    for u in (-3.1, -0.4):
        fb(u, 0.95, 0.95, 2.85, 1)
    for u in (-3.1, -0.4, 2.2):                         # smaller repeat above
        fb(u, 0.8, 3.95, 5.65, 1)
    fb(0, 0.85, 7.15, 8.45, 1)                          # attic gable window
    for u in (-3.2, 2.9):
        fb(u, 0.85, 0.95, 2.85, -1); fb(u, 0.75, 3.95, 5.65, -1)
    fb(0, 0.8, 7.15, 8.45, -1)
    for v in (-4.6, 3.6, 5.4):
        sd(v, 0.85, 0.95, 2.85, 4.85, 1); sd(v, 0.75, 3.95, 5.65, 4.85, 1)
    sd(0.8, 1.5, 0.95, 2.85, 5.55, 1); sd(0.8, 1.3, 3.95, 5.65, 5.55, 1)
    for v in (1.6, 4.2):
        sd(v, 0.85, 0.95, 2.85, -4.85, -1); sd(v, 0.75, 3.95, 5.65, -4.85, -1)
    # (b) Storey contrast: fine clapboard lines below the belt course,
    # denser/darker decorative-shingle courses above it, deep belt and
    # corner boards so the two sidings cannot read as one surface.
    s.band(-4.85, 4.85, -6.5, 6.5, 3.2, 3.54, "trim", 0.13)
    for i in range(9):
        h = 0.72 + i * 0.3
        s.band(-4.85, 4.85, -6.5, 6.5, h, h + 0.035, "trim", 0.045)
    for i in range(9):
        h = 3.66 + i * 0.29
        s.band(-4.85, 4.85, -6.5, 6.5, h, h + 0.055, "accent", 0.06)
    for u in (-4.85, 4.85):
        for v in (-6.5, 6.5):
            s.box(u - 0.13, u + 0.13, v - 0.13, v + 0.13, 0.5, EAVE, "trim")
    # (c) Half-timber gables: thicker studs/rails + diagonal braces (X in
    # each outer panel) on front and rear attic gables.
    for v, sgn in ((6.52, 1), (-6.52, -1)):
        for u in (-3.2, -1.6, 0, 1.6, 3.2):
            hh = TOTAL - abs(u) / 4.85 * (TOTAL - EAVE) - 0.12
            s.box(u - 0.1, u + 0.1, v - 0.08, v + 0.08, EAVE, hh, "accent")
        s.box(-4.3, 4.3, v - 0.08, v + 0.08, 6.55, 6.75, "accent")
        seg = ((-4.85, v), (4.85, v)) if sgn > 0 else ((4.85, v), (-4.85, v))
        for cu in (-2.4, 2.4):
            t = (cu + 4.85) / 9.7 if sgn > 0 else (4.85 - cu) / 9.7
            for ol in ([(-.5, 6.8), (-.34, 6.8), (.5, 7.75), (.34, 7.75)],
                       [(.5, 6.8), (.34, 6.8), (-.5, 7.75), (-.34, 7.75)]):
                s.B.poly(s.T(*seg[0]), s.T(*seg[1]), t, 1.5, ol, "accent", 0.1)
    # (d) Full-width front porch made explicit: square columns with base/
    # capital, deep beam, larger decorative-cutout frieze, return rails
    # to the house wall, deck skirt.
    for u in (-4.6, -2.3, 0, 2.3, 4.6):
        s.box(u - 0.13, u + 0.13, 8.02, 8.28, 0.45, 2.82, "trim")
        s.box(u - 0.2, u + 0.2, 7.95, 8.35, 0.45, 0.68, "accent")
        s.box(u - 0.2, u + 0.2, 7.95, 8.35, 2.62, 2.82, "accent")
    s.box(-4.95, 4.95, 8.0, 8.34, 2.82, 3.2, "trim")    # porch beam/frieze
    s.box(-4.95, -4.65, 6.5, 8.34, 2.82, 3.2, "trim")
    s.box(4.65, 4.95, 6.5, 8.34, 2.82, 3.2, "trim")
    for i in range(15):                                  # cutout pattern
        u = -4.2 + i * 0.6
        s.box(u - 0.16, u + 0.16, 8.3, 8.42, 2.9, 3.13, "accent")
    s.rail(((-4.7, 8.2), (-4.7, 6.6)), 0.45, 1.25, n=5)
    s.rail(((4.7, 8.2), (4.7, 6.6)), 0.45, 1.25, n=5)
    s.box(-4.9, 4.9, 8.28, 8.42, 0, 0.45, "accent")     # deck skirt
    # (e) Carved front door + operating transom: boxed surround, raised
    # carved panels, transom frame with muntins, knob.
    for du in (-0.62, 0.62):
        s.box(2.2 + du - 0.08, 2.2 + du + 0.08, 6.48, 6.74, 0.4, 3.14, "trim")
    s.box(1.5, 2.9, 6.48, 6.74, 3.06, 3.2, "trim")
    s.box(1.58, 2.82, 6.48, 6.7, 2.62, 2.72, "trim")    # transom rail
    for du in (-0.21, 0.21):
        s.box(2.2 + du - 0.03, 2.2 + du + 0.03, 6.48, 6.7, 2.72, 3.06, "trim")
    for h0, h1 in ((0.62, 1.35), (1.5, 2.42)):          # carved panels
        s.box(1.82, 2.58, 6.56, 6.68, h0, h0 + 0.07, "trim")
        s.box(1.82, 2.58, 6.56, 6.68, h1 - 0.07, h1, "trim")
        s.box(1.82, 1.89, 6.56, 6.68, h0, h1, "trim")
        s.box(2.51, 2.58, 6.56, 6.68, h0, h1, "trim")
        s.box(2.08, 2.32, 6.56, 6.66, (h0 + h1) / 2 - 0.12,
              (h0 + h1) / 2 + 0.12, "trim")
    s.box(1.66, 1.76, 6.6, 6.76, 1.38, 1.48, "trim")    # knob
    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 "Two storeys to 6.3 m eave (9.5 ft first-floor ceilings), cross-gabled attic ridge 9.7 m, chimneys 10.35 m (Photos 1-2; Overture height 4.9 m rejected as too low for 2 storeys + attic).")

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate", stage=5, texture_from_stage=3, wall_color_from_stage=3,
                      extras={"held": True, "stage": 5, "status": "pending-rejudge",
                              "reviewStatus": "pending-rejudge",
                              "footprintProblem": "none",
                              "heldReason": "HELD stage-3 judge mean 3.30; stage-5 fixes: boxed 9/1 sash, explicit full-width porch/frieze, carved door+transom, clapboard-vs-shingle and half-timber strengthened; point-in footprint accepted, named footprint 45 m east rejected as misplaced name; anchor unverified; pending re-judge"}))
    (HERE / "rounds").mkdir(exist_ok=True)
    shutil.copyfile(HERE / "candidate.gltf", HERE / "rounds" / "stage-5.gltf")
