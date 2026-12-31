#!/usr/bin/env python3
"""Kawaiahao Church and Mission Houses (66000294). Evidence: Church 143.5x78.8ft eaves 35ft, coral block basilican, tetrastyle Doric portico, clock/belfry tower castellated parapet over narthex, 12ft clock faces 3 sides, arched belfry openings louvered, semicircular arch doors, balcony arched windows, slate gable roof, pyramidal coral steps 33x11ft platform. Photo viewed front tower/portico. Mission Houses/school/mausoleum not modelled.
Local frame u at -41.7 deg from east. Sculpt origin = footprint ring
vertex-mean anchor. No arguments; writes candidate.gltf beside itself.
No generator, no photo textures."""
import math, sys
from pathlib import Path

REF = "66000294"; NAME = 'Kawaiahao Church and Mission Houses'
GERS = "92082a5d-6ac0-4148-ac79-3c208195bbe8"
FOOTPRINTS=[
 {'gersId': '92082a5d-6ac0-4148-ac79-3c208195bbe8', 'version': 3, 'outline': [[-157.8575762, 21.304295], [-157.8578951, 21.304562], [-157.8580552, 21.3043961], [-157.8577362, 21.3041291], [-157.8575762, 21.304295]]},
]
ANG = -41.7; EAVE = 10.7; TOTAL = 23.1  # eaves 35 ft; tower est., merlons scaled down
WALL = [0.84, 0.78, 0.68, 1]; ROOF = [0.4, 0.42, 0.46, 1]; ACCENT = [0.3, 0.27, 0.22, 1]; TEXTURE = "ashlar"
ANCHOR = (-157.857815675, 21.30434555)
WKB = "010300000001000000050000007f9aa44371bb63c01956f146e64d3540c2bc6ce073bb63c0b79a75c6f74d354035c52d3075bb63c0ab871ee7ec4d35400df32f9372bb63c00d439a67db4d35407f9aa44371bb63c01956f146e64d3540"
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import (UVSculptor, footprint_from_wkb, uv_transform,
                        ModelSpec, write_model, Builder, install_panelization, P)

install_panelization(Builder, [True, 2.6])
PTS = footprint_from_wkb(WKB, *ANCHOR)
T, _th = uv_transform(ANG)
a, b, c, d = (-22.3, 22.3, -12.4, 12.4)  # footprint bounds in UV frame (m)
S = ((a, c), (b, c)); N = ((b, d), (a, d)); E = ((b, c), (b, d)); W = ((a, d), (a, c))


def build():
    s = UVSculptor(PTS, T, _th)
    s.walls(a, b, c, d, 0, EAVE)
    s.roof_gable(a, b, c, d, EAVE, 15.4, axis="u", over=0.45)
    s.box(a, a + 6.5, -4.2, 4.2, 0, 21.5, "wall")  # clock/belfry tower over narthex
    s.box(a - 0.4, a + 6.9, -4.7, 4.7, 21.5, 22.2, "trim")
    # Tetrastyle Doric portico: thicker engaged columns with capitals and
    # bases, slimmer entablature, pediment above (front photo).
    for v in (-4.8, -1.6, 1.6, 4.8):
        s.column(a - 1.7, v, 1.0, 7.6, r=0.55, mat="trim")
        s.box(a - 2.2, a - 1.2, v - 0.5, v + 0.5, 7.1, 7.6, "trim")   # capital
        s.box(a - 2.15, a - 1.25, v - 0.45, v + 0.45, 1.0, 1.45, "trim")  # base
    s.box(a - 2.5, a + 0.4, -5.9, 5.9, 7.6, 8.25, "trim")  # entablature
    s.B.g.triangle("trim", P(T(a - 2.4, -5.9), 8.25), P(T(a - 2.4, 5.9), 8.25),
                   P(T(a - 2.4, 0), 10.0))  # pediment face
    s.B.g.quad("roof", P(T(a - 2.4, -5.9), 8.25), P(T(a + 0.4, -5.9), 8.25),
               P(T(a + 0.4, 0), 10.0), P(T(a - 2.4, 0), 10.0))
    s.B.g.quad("roof", P(T(a + 0.4, 5.9), 8.25), P(T(a - 2.4, 5.9), 8.25),
               P(T(a - 2.4, 0), 10.0), P(T(a + 0.4, 0), 10.0))
    s.win(W, 0.5, 2.3, 1.0, 5.0, "arch")  # 7.5 x 13 ft centre door (Sec.7)
    s.win(W, 0.24, 1.4, 1.0, 4.2, "arch"); s.win(W, 0.76, 1.4, 1.0, 4.2, "arch")
    # Side elevations made to read: regular semicircular-arch balcony row
    # over rectangular main-floor row (Sec.7), wider openings with pale
    # plaster reveals (sill/header strips) and pilasters between bays.
    bay_t = (0.16, 0.3, 0.44, 0.58, 0.72, 0.86)
    for seg, sgn in ((S, -1), (N, 1)):
        for t in bay_t:
            s.win(seg, t, 2.0, 5.7, 9.8, "arch")
            s.win(seg, t, 1.8, 1.4, 4.8)
            u = a + t * (b - a)
            for h0, h1 in ((5.45, 5.7), (9.8, 10.05), (1.15, 1.4), (4.8, 5.05)):
                s.box(u - 1.15, u + 1.15, min(sgn * 12.4, sgn * 12.64),
                      max(sgn * 12.4, sgn * 12.64), h0, h1, "trim")
        for t in (0.09, 0.23, 0.37, 0.51, 0.65, 0.79, 0.93):
            u = a + t * (b - a)
            s.box(u - 0.2, u + 0.2, min(sgn * 12.4, sgn * 12.6),
                  max(sgn * 12.4, sgn * 12.6), 0, EAVE, "trim")
    # 12 ft clock faces on three sides: pale face, dark rim, hands and
    # centre boss (offsets stepped so each layer sits proud of the last).
    clock_segs = (((a, -4.2), (a, 4.2)), ((a, -4.2), (a + 6.5, -4.2)),
                  ((a + 6.5, 4.2), (a, 4.2)))
    for seg in clock_segs:
        pa, pb = T(*seg[0]), T(*seg[1])
        s.B.disc(pa, pb, 0.5, 3.95, 16.0, "accent", off=0.06, seg=24)  # rim
        s.B.disc(pa, pb, 0.5, 3.6, 16.0, "trim", off=0.1, seg=24)     # pale face
        s.B.poly(pa, pb, 0.5, 0.2, [(-.5, 15.9), (.5, 15.9), (.5, 17.5), (-.5, 17.5)],
                 "accent", off=0.14)  # minute hand
        s.B.poly(pa, pb, 0.5, 2.0, [(-.5, 15.9), (.5, 15.9), (.5, 16.1), (-.5, 16.1)],
                 "accent", off=0.14)  # hour hand
        s.B.disc(pa, pb, 0.5, 0.4, 16.0, "accent", off=0.16, seg=12)
        s.win(seg, 0.5, 1.7, 18.6, 21.2, "arch")  # belfry louver opening
        for h in (19.3, 19.95, 20.6):  # louver bars across the arch
            s.B.poly(pa, pb, 0.5, 1.55, [(-.5, h), (.5, h), (.5, h + 0.14), (-.5, h + 0.14)],
                     "trim", off=0.13)
    # Castellated parapet at parapet scale: smaller, wider-spaced merlons.
    for i in range(6):
        v = -4.35 + i * 1.74
        s.box(a - 0.32, a + 0.32, v - 0.3, v + 0.3, 22.2, TOTAL, "wall")
        s.box(a + 6.18, a + 6.82, v - 0.3, v + 0.3, 22.2, TOTAL, "wall")
    for i in range(4):
        u = a + 0.85 + i * 1.65
        s.box(u - 0.3, u + 0.3, -4.62, -3.98, 22.2, TOTAL, "wall")
        s.box(u - 0.3, u + 0.3, 3.98, 4.62, 22.2, TOTAL, "wall")
    s.band(a, b, c, d, 9.9, 10.7, mat="trim", off=0.12)
    s.band(a, b, c, d, 0, 1.1, mat="accent", off=0.09)
    # Pyramidal coral steps to the 33 x 11 ft platform (Sec.7): tiers
    # shrinking in both plan directions, not a token stair.
    for i in range(5):
        s.box(a - 3.6 + i * 0.55, a + 0.4, -(5.2 - i * 0.35), 5.2 - i * 0.35,
              0, 0.2 * (i + 1), "trim")
    return s


SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 "Eave 10.7 m (35 ft) / total 23.1 m (tower est.); see README.")

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate",
                      extras={"held": True, "heldReason": "pending independent judge; see README"}))
