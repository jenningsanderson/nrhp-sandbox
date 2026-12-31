#!/usr/bin/env python3
"""Federal Building-U.S. Courthouse, Anchorage (78000516). Evidence: U-shaped New Deal Concrete federal building, 255ft along 4th Ave, wing along G St, 60ft-wide wings, three floors plus penthouse tower entrances SE/SW, long vertical windows, flat roof Photo: white concrete 3-story U block, vertical window strips, entrance towers
Match: named Federal Building footprint 3242m2/81.9x69.8m at 4.0m, h9.78; U-shaped plan in footprint. Origin = footprint anchor."""
import math, sys
from pathlib import Path

REF = "78000516"; NAME = 'Federal Building-U.S. Courthouse'
GERS = "d9387ed2-87da-4131-a02b-7c0303fa62c7"
ANG = 179.1; EAVE = 10.2; TOTAL = 13.6
WALL = [0.86, 0.85, 0.81, 1]; ROOF = [0.48, 0.47, 0.45, 1]; ACCENT = [0.2, 0.23, 0.27, 1]; TEXTURE = "stucco"
ANCHOR = (-149.89441069333333, 61.218974036666665)
WKB = "0103000000010000001f000000bbe35eaaa3bc62c04391eee7149c4e40d8385101a6bc62c072158bdf149c4e40344a97fea5bc62c0b7eba529029c4e403bc8ebc1a4bc62c04cab7c2a029c4e405518b6c1a4bc62c03bfe0b04019c4e40cd3747c2a3bc62c0d0bde204019c4e40a7b228eca2bc62c0657db905019c4e40c102f3eba2bc62c08fe8f92e009c4e40927131ab9cbc62c089e30a39009c4e40772167ab9cbc62c0c485f2f4009c4e40da3a38d89bbc62c0ee04a0f6009c4e405776c1e09abc62c0ac4324f9009c4e40d2e5cde19abc62c0e198654f029c4e40347568a299bc62c0c9569753029c4e403a9160aa99bc62c0d655815a0c9c4e407cc509029abc62c04196aa590c9c4e402bd5aa029abc62c0becbfbee0c9c4e40ab2c65749bbc62c0ac8e1ce90c9c4e40fb1cc4739bbc62c0d655815a0c9c4e40d729a09a9cbc62c059d878550c9c4e40579e9b919cbc62c0eb68c130059c4e40a3bfe14f9ebc62c01bed5d28059c4e402c5ed1529ebc62c050560c57079c4e40ee6536239ebc62c0e415e357079c4e40770426269ebc62c0a8678bb5099c4e406ef4d6659dbc62c0fb65e6b8099c4e40987384679dbc62c0a12e52280b9c4e40fdbe7ff3a2bc62c0c57afe0f0b9c4e40335f14f3a2bc62c01ef4119d0a9c4e4011d9ac9fa3bc62c060b58d9a0a9c4e40bbe35eaaa3bc62c04391eee7149c4e40"
# Overture footprints the model is built on; county index.yaml lists the same versions.
FOOTPRINTS=[{'gersId': 'd9387ed2-87da-4131-a02b-7c0303fa62c7', 'version': 3, 'outline': [[-149.8949787, 61.219388], [-149.8952643, 61.219387], [-149.895263, 61.218816], [-149.895112, 61.2188161], [-149.8951119, 61.218781], [-149.8949901, 61.2187811], [-149.894888, 61.2187812], [-149.8948879, 61.2187556], [-149.8941246, 61.2187568], [-149.8941247, 61.2187792], [-149.894024, 61.2187794], [-149.893906, 61.2187797], [-149.8939065, 61.2188205], [-149.8937542, 61.218821], [-149.893758, 61.219127], [-149.8937998, 61.2191269], [-149.8938001, 61.2191447], [-149.8939764, 61.219144], [-149.8939761, 61.219127], [-149.8941167, 61.2191264], [-149.8941124, 61.2189084], [-149.8943252, 61.2189074], [-149.8943266, 61.218974], [-149.8943039, 61.2189741], [-149.8943053, 61.2190463], [-149.8942136, 61.2190467], [-149.8942144, 61.2190905], [-149.8948915, 61.2190876], [-149.8948913, 61.2190739], [-149.8949736, 61.2190736], [-149.8949787, 61.219388]]}]
U0, U1, V0, V1 = -45.0, 35.0, -24.0, -16.0  # main block, footprint UV metres
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import (UVSculptor, Builder, install_panelization,
    footprint_from_wkb, uv_transform, ModelSpec, write_model, P)

PTS = footprint_from_wkb(WKB, *ANCHOR)
T, _th = uv_transform(ANG)


def seg_walls(s, u0, u1, v0, v1, h0, h1, sides="NESW", mat="wall"):
    """Walls in ~4m panels so renderers sort openings correctly."""
    if (u1 - u0) >= (v1 - v0):
        n = max(1, int((u1 - u0) / 4) + 1)
        for i in range(n):
            a, b = u0 + (u1 - u0) * i / n, u0 + (u1 - u0) * (i + 1) / n
            sd = "".join(c for c in sides if c in "NS" or (c == "W" and i == 0) or (c == "E" and i == n - 1))
            s.walls(a, b, v0, v1, h0, h1, mat=mat, sides=sd)
    else:
        n = max(1, int((v1 - v0) / 4) + 1)
        for i in range(n):
            a, b = v0 + (v1 - v0) * i / n, v0 + (v1 - v0) * (i + 1) / n
            sd = "".join(c for c in sides if c in "EW" or (c == "S" and i == 0) or (c == "N" and i == n - 1))
            s.walls(u0, u1, a, b, h0, h1, mat=mat, sides=sd)

def proud_windows(s, centre=(0, 0)):
    """Stage-5 lesson: openings as shallow proud boxes offset outward;
    flat polys were diagonal-clipped by centroid-sorted renderers."""
    orig = s.win
    def win(seg, t, w, h0, h1, kind="rect", mat="accent"):
        if kind not in ("rect", "door", "gothic"):
            return orig(seg, t, w, h0, h1, kind, mat)
        cu = seg[0][0] + (seg[1][0] - seg[0][0]) * t
        cv = seg[0][1] + (seg[1][1] - seg[0][1]) * t
        du, dv = seg[1][0] - seg[0][0], seg[1][1] - seg[0][1]
        L = math.hypot(du, dv) or 1; tu, tv = du / L, dv / L
        nu, nv = tv, -tu
        if (cu - centre[0]) * nu + (cv - centre[1]) * nv < 0: nu, nv = -nu, -nv
        def bx(half_w, off, half_d, a, b, m):
            pts = [(cu + nu * (off + sn * half_d) + tu * st * half_w,
                    cv + nv * (off + sn * half_d) + tv * st * half_w)
                   for sn in (-1, 1) for st in (-1, 1)]
            c = [(pts[0], a), (pts[1], a), (pts[3], a), (pts[2], a),
                 (pts[0], b), (pts[1], b), (pts[3], b), (pts[2], b)]
            for f in ((3, 2, 6, 7), (1, 0, 4, 5), (2, 0, 4, 6), (1, 3, 7, 5), (7, 6, 5, 4)):
                s.B.g.quad(m, *[P(s.T(*c[i][0]), c[i][1]) for i in f])
        bx(w / 2 + 0.09, 0.03, 0.09, h0 - 0.07, h1 + 0.07, "trim")
        bx(w / 2, 0.09, 0.09, h0, h1, mat)
        bx(0.035, 0.17, 0.03, h0, h1, "trim")
        if kind == "rect":
            bx(w / 2, 0.17, 0.03, (h0 + h1) / 2 - 0.035, (h0 + h1) / 2 + 0.035, "trim")
    s.win = win


install_panelization(Builder, [True, 1.7])  # panelized walls (painter-sort)


def build():
    s = UVSculptor(PTS, T, _th); proud_windows(s)
    # === stage 1: footprint lock + massing ===
    pass  # massing rebuilt as continuous U in stage 5 (named footprint)
    # === stage 2: openings/features ===
    # === stage 3: materials/refinement ===
    pass  # towers/windows rebuilt stage 5
    # === stage 5: judge fix (97ac642f) ===
    # ONE continuous U inside the named footprint: 18 m (60 ft) wings,
    # base bar along the north edge, wings running south, courtyard open.
    seg_walls(s,-35.0,46.0,6.0,24.0,0,10.2); s.box(-35.25,46.25,5.75,24.25,10.2,10.8,'roof')
    seg_walls(s,-35.0,-17.0,-18.0,6.0,0,10.2); s.box(-35.25,-16.75,-18.25,6.25,10.2,10.8,'roof')
    seg_walls(s,28.0,46.0,-45.0,6.0,0,10.2); s.box(27.75,46.25,-45.25,6.25,10.2,10.8,'roof')
    # penthouse entrance towers integrated at the wing-end corners
    seg_walls(s,-35.0,-26.0,-18.0,-9.0,0,13.6); s.box(-35.25,-25.75,-18.25,-8.75,13.6,14.1,'roof')
    seg_walls(s,37.0,46.0,-45.0,-36.0,0,13.6); s.box(36.75,46.25,-45.25,-35.75,13.6,14.1,'roof')
    s.win(((-35.0,-18.0),(-26.0,-18.0)),0.5,2.0,0.1,3.4,'door')
    s.win(((37.0,-45.0),(46.0,-45.0)),0.5,2.0,0.1,3.4,'door')
    # three floors of tall vertical windows, outer and courtyard faces
    for (h0,h1) in ((1.0,3.35),(4.35,6.7),(7.7,10.0)):
        for i in range(15):
            u=-31.0+i*5.3; s.win(((-35.0,24.0),(46.0,24.0)),(u+35)/81,1.15,h0,h1)
        for i in range(9):
            u=-12.0+i*4.75; s.win(((28.0,6.0),(-17.0,6.0)),(28-u)/45,1.15,h0,h1)
        for i in range(5):
            v=-14.0+i*4.5
            s.win(((-35.0,-18.0),(-35.0,6.0)),(v+18)/24,1.15,h0,h1)
            s.win(((-17.0,6.0),(-17.0,-18.0)),(6-v)/24,1.15,h0,h1)
        for i in range(10):
            v=-40.5+i*4.9
            s.win(((46.0,-45.0),(46.0,6.0)),(v+45)/51,1.15,h0,h1)
            s.win(((28.0,6.0),(28.0,-45.0)),(6-v)/51,1.15,h0,h1)
    # cornice + base bands following the U
    for (a,b,c,d) in ((-35,46,6,24),(-35,-17,-18,6),(28,46,-45,6)):
        s.band(a,b,c,d,9.95,10.3,mat='accent',off=0.1); s.band(a,b,c,d,0,0.6,mat='accent',off=0.07)
    return s


SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave {EAVE}m, total {TOTAL}m per nomination stories/photo and Overture height 9.783276557922363.')

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate",
                      stage=5, texture_from_stage=5, wall_color_from_stage=5,
                      extras={"held": True,
                              "heldReason": "awaiting independent judge"}))
