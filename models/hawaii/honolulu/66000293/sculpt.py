#!/usr/bin/env python3
"""Iolani Palace (66000293). Evidence: 140x100ft, two stories over raised basement, facade 54ft, six towers central 76-80ft, square campanile caps concave Italian outline, double lanais/porticos four sides, brick faced cement, concrete trim, light sanded paint. B/W photos viewed (gated front, side). Barracks/bandstand/archives not modelled.
Local frame u at -139.4 deg from east. Sculpt origin = footprint ring
vertex-mean anchor. No arguments; writes candidate.gltf beside itself.
No generator, no photo textures."""
import math, sys
from pathlib import Path

REF = "66000293"; NAME = 'Iolani Palace'
GERS = "bf0c6882-cf0b-4027-8322-46658825fa2a"
FOOTPRINTS=[
 {'gersId': 'bf0c6882-cf0b-4027-8322-46658825fa2a', 'version': 4, 'outline': [[-157.8586833, 21.306935], [-157.8587891, 21.307049], [-157.8590111, 21.3068702], [-157.858907, 21.306758], [-157.8589131, 21.3067531], [-157.8588541, 21.3066895], [-157.8588472, 21.3066951], [-157.8587414, 21.306581], [-157.85852, 21.3067592], [-157.8586244, 21.3068718], [-157.8586164, 21.3068782], [-157.8586752, 21.3069416], [-157.8586833, 21.306935]]},
]
ANG = -139.4; EAVE = 16.5; TOTAL = 24.4  # 54 ft facade / 80 ft central tower
WALL = [0.88, 0.8, 0.66, 1]; ROOF = [0.34, 0.36, 0.38, 1]; ACCENT = [0.28, 0.24, 0.18, 1]; TEXTURE = "ashlar"
ANCHOR = (-157.85876519166666, 21.306815141666664)
WKB = "0103000000010000000d000000e26366557abb63c06dffca4a934e3540295547337bbb63c0fe4465c39a4e3540d5acd8047dbb63c0f21da10b8f4e3540c669882a7cbb63c04fc939b1874e3540645353377cbb63c05672045f874e354023f197bb7bbb63c0cf86fc33834e35405c881fad7bbb63c0ec57f091834e354015973ecf7abb63c03293a8177c4e3540c85eeffe78bb63c043bf5bc5874e354086b1e0d979bb63c08d1079268f4e3540e5b919c979bb63c0f8dad8918f4e35405cbc69447abb63c02bc885b9934e3540e26366557abb63c06dffca4a934e3540"
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import (UVSculptor, footprint_from_wkb, uv_transform,
                        ModelSpec, write_model, Builder, install_panelization, P)

install_panelization(Builder, [True, 2.6])
PTS = footprint_from_wkb(WKB, *ANCHOR)
T, _th = uv_transform(ANG)
a, b, c, d = (-16.2, 16.1, -21.3, 21.3)  # footprint bounds in UV frame (m)
S = ((a, c), (b, c)); N = ((b, d), (a, d)); E = ((b, c), (b, d)); W = ((a, d), (a, c))


def campanile(s, u, v, half, h0, top):
    """Square cap with concave Italian outline (Sec.7): stacked square
    frustum tiers whose half-width falls faster than a straight pyramid,
    flared at the eave and drawn to a point, plus a small finial."""
    prof = [(1.0, 0.0), (0.86, 0.16), (0.58, 0.42), (0.36, 0.68), (0.17, 0.9)]
    rings = [(half * f, h0 + (top - h0) * z) for f, z in prof]
    for (h_a, z_a), (h_b, z_b) in zip(rings, rings[1:]):
        ca = [(u - h_a, v - h_a), (u + h_a, v - h_a), (u + h_a, v + h_a), (u - h_a, v + h_a)]
        cb = [(u - h_b, v - h_b), (u + h_b, v - h_b), (u + h_b, v + h_b), (u - h_b, v + h_b)]
        for i in range(4):
            j = (i + 1) % 4
            s.B.g.quad("roof", P(T(*ca[i]), z_a), P(T(*ca[j]), z_a),
                       P(T(*cb[j]), z_b), P(T(*cb[i]), z_b))
    h_a, z_a = rings[-1]
    ca = [(u - h_a, v - h_a), (u + h_a, v - h_a), (u + h_a, v + h_a), (u - h_a, v + h_a)]
    for i in range(4):
        s.B.g.triangle("roof", P(T(*ca[i]), z_a), P(T(*ca[(i + 1) % 4]), z_a),
                       P(T(u, v), top - 0.35))
    s.box(u - 0.09, u + 0.09, v - 0.09, v + 0.09, top - 0.5, top, "accent")


def build():
    s = UVSculptor(PTS, T, _th)
    # Body raised to the documented 54 ft (16.5 m) facade; low hip roof
    # behind a parapet band instead of the former flat dark slab.
    s.walls(-15, 15, -21.2, 21.2, 0, 15.4)
    s.roof_hip(-15, 15, -21.2, 21.2, 15.4, 17.3, inset=8, over=0.5)
    s.band(-15, 15, -21.2, 21.2, 14.9, 15.85, mat="trim", off=0.2)
    towers = [(-13.5, -19.5), (13.5, -19.5), (-13.5, 19.5), (13.5, 19.5),
              (-14.5, 0), (14.5, 0)]
    for i, (u, v) in enumerate(towers):
        central = i >= 4
        h = 20.6 if central else 18.6
        s.box(u - 2.3, u + 2.3, v - 2.3, v + 2.3, 0, h, "wall")
        s.box(u - 2.7, u + 2.7, v - 2.7, v + 2.7, h, h + 0.6, "trim")
        campanile(s, u, v, 2.55, h + 0.6, TOTAL if central else 22.4)
        wz = (17.4, 19.9) if central else (15.7, 18.0)
        s.win(((u - 2.3, v - 2.3), (u - 2.3, v + 2.3)), 0.5, 1.3, wz[0], wz[1], "arch")
        s.win(((u + 2.3, v + 2.3), (u + 2.3, v - 2.3)), 0.5, 1.3, wz[0], wz[1], "arch")
    # Double lanais on the long facades: regular arched openings between
    # columns on both levels, cement balustrade below / iron rail above
    # (Sec.7 + front/side photos), wall windows regular behind them.
    for sgn in (-1, 1):
        for h in (5.2, 10.8):
            s.box(min(sgn * 15, sgn * 17.6), max(sgn * 15, sgn * 17.6),
                  -20, 20, h, h + 0.35, "trim")
        cols = [-19 + 3.8 * i for i in range(11)]
        for v in cols:
            s.column(sgn * 17.45, v, 0, 10.8, r=0.22)
            s.column(sgn * 17.45, v, 11.15, 15.4, r=0.2)
        arch_seg = ((sgn * 17.0, -20), (sgn * 17.0, 20))
        for v in [(cols[i] + cols[i + 1]) / 2 for i in range(10)]:
            t = (v + 20) / 40
            s.win(arch_seg, t, 2.7, 5.55, 10.45, "arch")
            s.win(arch_seg, t, 2.7, 11.15, 15.05, "arch")
        s.rail(((sgn * 17.55, -20), (sgn * 17.55, 20)), 5.55, 6.5, n=21)
        s.rail(((sgn * 17.55, -20), (sgn * 17.55, 20)), 11.15, 12.05, n=21)
        seg = ((sgn * 15, -21.2), (sgn * 15, 21.2))
        for t in [i / 12 for i in range(1, 12)]:
            if abs(t - 0.5) > 0.06:
                s.win(seg, t, 1.5, 6.1, 10.1, "arch")
                s.win(seg, t, 1.5, 11.7, 14.9, "arch")
        s.win(seg, 0.5, 2.6, 5.2, 9.9, "arch")
    # Short ends opened up the same way (double lanais/porticos on four
    # sides): end lanai slabs, columns, regular arches, rails, and
    # arched wall windows/central door matching the long facades.
    for sgn in (-1, 1):
        for h in (5.2, 10.8):
            s.box(-13, 13, min(sgn * 21.2, sgn * 23.2),
                  max(sgn * 21.2, sgn * 23.2), h, h + 0.35, "trim")
        cols = [-12 + 4 * i for i in range(7)]
        for u in cols:
            s.column(u, sgn * 23.0, 0, 10.8, r=0.22)
            s.column(u, sgn * 23.0, 11.15, 15.4, r=0.2)
        arch_seg = ((-13, sgn * 22.7), (13, sgn * 22.7))
        for u in [(cols[i] + cols[i + 1]) / 2 for i in range(6)]:
            t = (u + 13) / 26
            s.win(arch_seg, t, 2.7, 5.55, 10.45, "arch")
            s.win(arch_seg, t, 2.7, 11.15, 15.05, "arch")
        s.rail(((-13, sgn * 23.1), (13, sgn * 23.1)), 5.55, 6.5, n=15)
        s.rail(((-13, sgn * 23.1), (13, sgn * 23.1)), 11.15, 12.05, n=15)
        seg = ((-13, sgn * 21.2), (13, sgn * 21.2))
        for t in [i / 6 for i in range(1, 6)]:
            if abs(t - 0.5) > 0.06:
                s.win(seg, t, 1.5, 6.1, 10.1, "arch")
                s.win(seg, t, 1.5, 11.7, 14.9, "arch")
        s.win(seg, 0.5, 2.4, 5.2, 9.9, "arch")
        s.win(seg, 0.5, 1.5, 11.7, 14.9, "arch")
    for h in (4.85, 10.45, 14.55):
        s.band(-15, 15, -21.2, 21.2, h, h + 0.4, mat="trim", off=0.12)
    s.band(-15, 15, -21.2, 21.2, 0, 1.8, mat="accent", off=0.1)  # raised basement
    s.steps(((-17.6, -6), (-17.6, 6)), 0.5, w=5.0, top=5.2, n=9)
    return s


SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 "Eave 16.5 m (54 ft) / total 24.4 m (80 ft central tower); see README.")

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate",
                      extras={"held": True, "heldReason": "pending independent judge; see README"}))
