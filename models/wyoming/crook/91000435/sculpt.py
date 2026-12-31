#!/usr/bin/env python3
"""Wyoming Mercantile (Aladdin General Store), WY 24, Aladdin (91000435).
Evidence: nomination Section 7 + Photos 1,3 viewed. Tall two-story
gable-roofed central portion, flanking one-story shed-roofed wings E+W,
shed-roofed addition on north; main roof brown wood shingles, shed roofs
grey rolled asphalt, boxed eaves; wood frame, red clapboard, addition
board-and-batten; approx 42 ft N-S x 57 ft E-W (12.8 x 17.4 m); classic
false-front facade south, wooden porch covering 6 of 7 bays, low shed
porch roof between stories on seven white chamfered 6x6 posts; facade
W->E: large 9-light fixed window, main entry (paired red paneled doors,
2-light transom), large 9-light window, paired 2/2 sash, single 2/2 sash,
post-office door; liquor-store door at west end off porch; antlers, signs
ALADDIN WYO. / 1890 high on gable; 10 ft ceilings both floors.
Match: top candidate 61ee86fc (63.2 m2, 8.3x7.6 m at NRHP point) REJECTED
- far too small for documented 57x42 ft store. Reassigned to 54aba1f1
named exactly 'Wyoming Mercantile', 379.8 m2, 18.4 m E-W (vs documented
17.4 m) but 20.5 m deep (vs 12.8 m): footprint oversize northward, so the
documented 17.4x12.8 m building is modelled aligned to its south (front)
edge, north strip of footprint left unmodelled. u east, front v=-6.4.
Sculpt origin = footprint ring vertex-mean anchor.
No arguments; writes candidate.gltf beside itself. No generator, no photo textures."""
FOOTPRINTS=[
 {'gersId': '54aba1f1-e3c2-4d2e-b4f3-4345d169cf2d', 'version': 1, 'outline': [[-104.1825059, 44.6402121], [-104.182738, 44.6402166], [-104.1827451, 44.640031], [-104.1825129, 44.6400266], [-104.1825059, 44.6402121]]},
]
import math, sys
from pathlib import Path

REF = "91000435"; NAME = "Wyoming Mercantile"
GERS = "54aba1f1-e3c2-4d2e-b4f3-4345d169cf2d"
ANG = 0; EAVE = 7.4; TOTAL = 9.6
WALL = [0.48, 0.19, 0.15, 1]; ROOF = [0.42, 0.31, 0.22, 1]  # red clapboard / brown wood shingle; accent doubles as grey rolled asphalt
ACCENT = [0.34, 0.36, 0.38, 1]; TEXTURE = "clapboard"  # grey rolled-asphalt shed roofs
ANCHOR = (-104.18260156, 44.64013968)
WKB = "01030000000100000005000000eef4392dae0b5ac072005878f2514640226fb9fab10b5ac09cad179ef251464046008118b20b5ac08db62a89ec5146404826964aae0b5ac0f8c84164ec514640eef4392dae0b5ac072005878f2514640"
CU, CV = -1.9, -3.9  # documented building offset in uv from vertex-mean anchor (porch front on footprint south edge; north strip of oversize footprint left empty, see README footprintProblem)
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
    front = ((-8.7, -6.4), (8.7, -6.4)); upper = ((-4.8, -6.4), (4.8, -6.4))

    def ft(u):
        return (u + 8.7) / 17.4

    def strip(p1, p2, w, mat, v):
        # thin strip in the vertical plane v=const between (u,h) points
        du, dh = p2[0] - p1[0], p2[1] - p1[1]; L = math.hypot(du, dh) or 1
        nu, nh = -dh / L * w / 2, du / L * w / 2
        pts = [(p1[0] + nu, p1[1] + nh), (p1[0] - nu, p1[1] - nh),
               (p2[0] - nu, p2[1] - nh), (p2[0] + nu, p2[1] + nh)]
        s.B.g.quad(mat, *[P(s.T(u, v), h) for u, h in pts])

    def pane(seg, t, w, h0, h1):
        # dark glass pane: accent is grey asphalt here, so glass uses the
        # roof-brown dark tone inside the white trim surround
        s.win(seg, t, w, h0, h1, mat="roof")

    def red_door(u, w, double=False):
        # red panelled door (wall tone) with white surround, glazed upper
        # pane(s) and a panel rail; screen-door white frame from the trim
        s.win(front, ft(u), w, 0.18, 2.88, mat="wall")
        if double:
            for du in (-w / 4, w / 4):
                pane(front, ft(u + du), w * 0.34, 1.92, 2.68)
            s.box(u - 0.045, u + 0.045, -6.62, -6.40, 0.18, 2.88, "trim")
        else:
            pane(front, ft(u), w * 0.52, 1.92, 2.68)
        s.box(u - w / 2, u + w / 2, -6.60, -6.42, 1.78, 1.90, "trim")

    def antlers(uc, h, scale=1.0):
        # recognisable elk-antler mount in the facade plane: skull block,
        # two beams sweeping up/out with tines
        v = -6.66
        s.box(uc - 0.09 * scale, uc + 0.09 * scale, v - 0.05, v + 0.05,
              h - 0.16 * scale, h + 0.05 * scale, "trim")
        for sgn in (-1, 1):
            pts = [(uc + sgn * 0.06 * scale, h),
                   (uc + sgn * 0.42 * scale, h + 0.30 * scale),
                   (uc + sgn * 0.72 * scale, h + 0.58 * scale)]
            strip(pts[0], pts[1], 0.075 * scale, "roof", v)
            strip(pts[1], pts[2], 0.06 * scale, "roof", v)
            strip(pts[1], (pts[1][0] + sgn * 0.05 * scale, pts[1][1] + 0.34 * scale),
                  0.045 * scale, "roof", v)
            strip(pts[2], (pts[2][0] - sgn * 0.16 * scale, pts[2][1] + 0.26 * scale),
                  0.04 * scale, "roof", v)

    # Massing, documented 17.4 x 12.8 m: two-story central block,
    # one-story shed wings E/W, shed addition north, porch south.
    # The whole documented building sits with its porch front on the
    # footprint south edge; the oversize footprint's north strip stays
    # empty rather than stretching the documented store to fill it.
    s.walls(-4.8, 4.8, -6.4, 1.8, 0, EAVE)
    # Main gable roof behind the false front, brown wood shingles.
    s.roof_gable(-4.8, 4.8, -6.25, 1.8, EAVE, 9.45, axis="v", over=0.20)
    # Classic false front: full-height south parapet plane with
    # shoulder returns and a gable peak proud of the roof behind it.
    parapet = [(-4.95, 7.30), (4.95, 7.30), (4.95, 7.98), (3.65, 7.98),
               (0.0, 9.65), (-3.65, 7.98), (-4.95, 7.98)]
    for i in range(1, len(parapet) - 1):
        s.B.g.triangle("wall", *[P(s.T(u, -6.56), h)
                                 for u, h in (parapet[0], parapet[i], parapet[i + 1])])
    for a, b in (((-4.95, 7.98), (-3.65, 7.98)), ((-3.65, 7.98), (0.0, 9.65)),
                 ((0.0, 9.65), (3.65, 7.98)), ((3.65, 7.98), (4.95, 7.98))):
        strip(a, b, 0.17, "trim", -6.62)          # boxed coping
    for cu_ in (-4.88, 4.88):                    # shoulder returns
        s.box(cu_ - 0.09, cu_ + 0.09, -6.56, -5.75, 7.30, 7.98, "wall")
    # Flanking wings: grey rolled-asphalt shed roofs sloping DOWN
    # away from the central block (Photo 3), red clapboard walls.
    for a, b in ((-8.7, -4.8), (4.8, 8.7)):
        s.walls(a, b, -6.4, 1.8, 0, 3.9)
        hi, lo = (3.80, 4.35) if a < 0 else (4.35, 3.80)
        s.roof_shed_u(a, b, -6.4, 1.8, hi, lo, over=0.20, mat="accent")
        s.box(a, b, -6.58, -6.34, 3.82, 4.18, "wall")   # wing front parapet band
    # North addition: board-and-batten (vertical battens proud of the
    # wall), grey shed roof sloping down to the north, separated from
    # the wings by corner boards.
    s.walls(-8.7, 8.7, 1.8, 6.4, 0, 3.6)
    s.roof_shed_v(-8.7, 8.7, 1.8, 6.4, 4.4, 3.6, over=0.20, mat="accent")
    for i in range(19):
        u = -8.55 + i * 0.95
        s.box(u - 0.045, u + 0.045, 6.38, 6.50, 0, 3.6, "wall")
    for v in (2.6, 3.55, 4.5, 5.45):
        s.box(8.68, 8.80, v - 0.045, v + 0.045, 0, 3.6, "wall")
        s.box(-8.80, -8.68, v - 0.045, v + 0.045, 0, 3.6, "wall")
    # Porch over six of seven bays: ONE low shed roof plane (weathered
    # shingles) between storeys, seven white chamfered 6x6 posts,
    # unpainted deck.
    s.B.roof_quad("roof", (s.T(-6.35, -8.78), 3.78), (s.T(8.88, -8.78), 3.78),
                  (s.T(8.88, -6.32), 4.34), (s.T(-6.35, -6.32), 4.34))
    s.box(-6.35, 8.88, -8.86, -8.70, 3.56, 3.82, "trim")     # porch fascia
    for i in range(7):
        u = -6.05 + i * 2.42
        s.box(u - 0.09, u + 0.09, -8.54, -8.36, 0.18, 3.62, "trim")
        s.box(u - 0.14, u + 0.14, -8.59, -8.31, 3.38, 3.62, "trim")  # chamfer cap
        s.box(u - 0.14, u + 0.14, -8.59, -8.31, 0.18, 0.42, "trim")
    s.box(-6.25, 8.80, -8.72, -6.40, 0, 0.18, "roof")        # unpainted deck
    # Facade sequence W->E exactly as Section 7, white-trimmed openings.
    red_door(-7.6, 1.0)                                       # liquor-store door, off porch
    for u in (-5.2, 0.2):                                     # large 9-light fixed windows
        pane(front, ft(u), 1.8, 0.85, 3.05)
        for du in (-0.30, 0.30):
            s.box(u + du - 0.035, u + du + 0.035, -6.64, -6.42, 0.85, 3.05, "trim")
        for h in (1.58, 2.32):
            s.box(u - 0.9, u + 0.9, -6.64, -6.42, h - 0.035, h + 0.035, "trim")
    red_door(-2.4, 1.7, double=True)                          # paired red main-entry doors
    for du in (-0.43, 0.43):                                  # 2-light transom
        pane(front, ft(-2.4 + du), 0.80, 2.98, 3.40)
    for du in (-0.46, 0.46):                                  # paired 2/2 sash
        pane(front, ft(3.2 + du), 0.80, 1.0, 3.1)
    pane(front, ft(5.6), 0.95, 1.0, 3.1)                      # single 2/2 sash
    red_door(7.8, 1.0)                                        # post-office door
    # Upper front: single / paired-centre / single, white trim.
    pane(upper, 0.1875, 1.0, 4.9, 7.0); pane(upper, 0.8125, 1.0, 4.9, 7.0)
    for du in (-0.46, 0.46):
        pane(upper, 0.5 + du / 9.6, 0.80, 4.9, 7.0)
    # Sign boards high on the gable, lettering proportions as dark
    # glyph blocks on white boards; elk antlers above and flanking.
    s.box(-1.18, 1.18, -6.72, -6.58, 8.30, 8.64, "trim")     # ALADDIN, WYO.
    for i in range(7):
        u = -0.92 + i * 0.30
        s.box(u - 0.085, u + 0.085, -6.76, -6.70, 8.39, 8.57, "roof")
    s.box(-0.82, 0.82, -6.72, -6.58, 7.80, 8.24, "trim")     # 1890
    for i in range(4):
        u = -0.55 + i * 0.37
        s.box(u - 0.11, u + 0.11, -6.76, -6.70, 7.90, 8.14, "wall")
    antlers(0.0, 8.82, 1.0)
    antlers(-3.35, 7.22, 0.55); antlers(3.35, 7.22, 0.55)
    # Hanging PACKAGE signs under the porch fascia, dark lettering band.
    for u in (-2.5, 3.5):
        s.box(u - 0.85, u + 0.85, -8.80, -8.70, 3.02, 3.42, "trim")
        s.box(u - 0.68, u + 0.68, -8.84, -8.80, 3.16, 3.30, "roof")
    # Central-block side upper windows (Photo 3, two per side).
    # No invented wing/addition side or north openings.
    for seg in (((4.8, -6.4), (4.8, 1.8)), ((-4.8, 1.8), (-4.8, -6.4))):
        pane(seg, 0.35, 1.0, 4.9, 7.0); pane(seg, 0.75, 1.0, 4.9, 7.0)
    # North exterior stair (only upstairs entrance): flight along the
    # addition north wall to a landing, walkway over the addition roof
    # to a red door in the central block north wall. Position estimated.
    for i in range(12):
        u = -5.4 + i * 0.50; h = 0.32 + i * 0.31
        s.box(u - 0.26, u + 0.26, 6.55, 7.45, h - 0.08, h, "roof")
    strip((-5.7, 1.15), (0.4, 4.65), 0.07, "trim", 7.50)     # handrail
    for u, h0 in ((-5.6, 0.3), (-3.1, 1.85), (-0.6, 3.4), (0.5, 3.75)):
        s.box(u - 0.04, u + 0.04, 7.46, 7.54, h0, h0 + 0.9, "trim")
    s.box(0.5, 2.3, 6.45, 7.50, 3.68, 3.82, "roof")          # landing
    s.box(1.05, 2.25, 1.85, 6.55, 4.02, 4.14, "roof")        # roof walkway
    north_door = ((2.3, 1.8), (1.0, 1.8))
    s.win(north_door, 0.5, 0.95, 4.14, 6.25, mat="wall")
    # White corner boards + boxed eaves; skirt.
    for cu_ in (-4.8, 4.8, -8.7, 8.7):
        h = EAVE if abs(cu_) < 6 else 3.9
        s.box(cu_ - 0.13, cu_ + 0.13, -6.56, -6.30, 0, h, "trim")
    for cu_ in (-8.7, 8.7):
        s.box(cu_ - 0.13, cu_ + 0.13, 6.28, 6.54, 0, 3.6, "trim")
    s.band(-4.8, 4.8, -6.4, 1.8, 7.08, 7.40, mat="trim", off=0.07)
    s.band(-8.7, 8.7, -6.4, 6.4, 0, 0.32, mat="trim", off=0.05)
    return s


SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 "Central block eave 7.4 m (two 10 ft ceilings), false-front gable peak 9.65 m; wings 3.9 m, porch roof 3.78-4.34 m.")

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate", stage=5, texture_from_stage=3, wall_color_from_stage=3,
                      extras={"held": True,
                              "heldReason": "pending-rejudge after stage-5 fix round (judge mean 2.80, footprint fit 2.0); provisional reassigned identity 54aba1f1, footprint 18.4x20.5m oversize vs documented 17.4x12.8m (footprintProblem), documented building modelled with porch front on footprint south edge, north strip empty; anchor unverified"}))
