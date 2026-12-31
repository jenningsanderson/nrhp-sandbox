#!/usr/bin/env python3
"""Naval Aviation Supply Depot Personnel Camp Quonset Hut 33 (100008051). Evidence: NPS Text/Photos not digitized. Substitute nomination text via search index: Other: Quonset hut; foundation concrete, walls/roof metal; 1944 galley storehouse, Manana Barracks, sole survivor of ~100. Footprint 28.4x12.4m matches large 40x100ft warehouse Quonset type; semicircular corrugated-steel arch modelled. No photos viewed.
Local frame u at 68.3 deg from east. Sculpt origin = footprint ring
vertex-mean anchor. No arguments; writes candidate.gltf beside itself.
No generator, no photo textures."""
import math, sys
from pathlib import Path

REF = "100008051"; NAME = 'Naval Aviation Supply Depot Personnel Camp Quonset Hut 33'
GERS = "c9b8e5ce-afbf-4ec6-b6e9-282158b829fd"
FOOTPRINTS=[
 {'gersId': 'c9b8e5ce-afbf-4ec6-b6e9-282158b829fd', 'version': 1, 'outline': [[-157.9760841, 21.3931815], [-157.9761962, 21.3932227], [-157.9762974, 21.3929843], [-157.9761854, 21.392943], [-157.9760841, 21.3931815]]},
]
ANG = 68.3; EAVE = 0.4; TOTAL = 6.6
WALL = [0.55, 0.58, 0.54, 1]; ROOF = [0.55, 0.58, 0.54, 1]; ACCENT = [0.2, 0.24, 0.2, 1]; TEXTURE = "metal"
ANCHOR = (-157.976190775, 21.393082874999998)
WKB = "01030000000100000005000000a9f4b8143cbf63c069e4f38aa7643540582fd0ff3cbf63c0798b2c3eaa6435406f850bd43dbf63c069577c9e9a643540a5fa29e93cbf63c02f3196e997643540a9f4b8143cbf63c069e4f38aa7643540"
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import (UVSculptor, footprint_from_wkb, uv_transform,
                        ModelSpec, write_model, Builder, install_panelization, P)

install_panelization(Builder, [True, 2.6])
PTS = footprint_from_wkb(WKB, *ANCHOR)
T, _th = uv_transform(ANG)
a, b, c, d = (-14.2, 14.2, -6.2, 6.2)  # footprint bounds in UV frame (m)
S = ((a, c), (b, c)); N = ((b, d), (a, d)); E = ((b, c), (b, d)); W = ((a, d), (a, c))



def _pu(s, u, v, w, h0, h1, mat="accent", mv=0, mh=0, bar="trim"):
    """Flat panel on a v=const face (box, so no fan-triangulation X read)."""
    s.box(u - w / 2, u + w / 2, v - 0.07, v + 0.07, h0, h1, mat)
    for i in range(1, mv + 1):
        x = u - w / 2 + w * i / (mv + 1)
        s.box(x - 0.035, x + 0.035, v - 0.1, v + 0.1, h0, h1, bar)
    for j in range(1, mh + 1):
        z = h0 + (h1 - h0) * j / (mh + 1)
        s.box(u - w / 2, u + w / 2, v - 0.1, v + 0.1, z - 0.035, z + 0.035, bar)


def _pv(s, u, v, w, h0, h1, mat="accent", mv=0, mh=0, bar="trim"):
    """Flat panel on a u=const face."""
    s.box(u - 0.07, u + 0.07, v - w / 2, v + w / 2, h0, h1, mat)
    for i in range(1, mv + 1):
        y = v - w / 2 + w * i / (mv + 1)
        s.box(u - 0.1, u + 0.1, y - 0.035, y + 0.035, h0, h1, bar)
    for j in range(1, mh + 1):
        z = h0 + (h1 - h0) * j / (mh + 1)
        s.box(u - 0.1, u + 0.1, v - w / 2, v + w / 2, z - 0.035, z + 0.035, bar)


def build():
    s = UVSculptor(PTS, T, _th)
    # 40 x 100 ft warehouse Quonset type; nomination not digitized, so
    # end openings are generic to type and labelled conjectural.
    s.box(a, b, c, d, 0, 0.35, "trim")  # concrete slab/foundation
    prof = [(c + i * (d - c) / 16,
             math.sqrt(max(0.0, 6.2 ** 2 - (c + i * (d - c) / 16) ** 2)))
            for i in range(17)]
    for i in range(16):  # semicircular corrugated-steel arch, segmented
        s.B.roof_quad("roof", (s.T(a, prof[i][0]), prof[i][1] + 0.3),
                      (s.T(b, prof[i][0]), prof[i][1] + 0.3),
                      (s.T(b, prof[i + 1][0]), prof[i + 1][1] + 0.3),
                      (s.T(a, prof[i + 1][0]), prof[i + 1][1] + 0.3))
    # Transverse arch ribs (corrugation/frame rhythm) every ~2.4 m
    for k in range(12):
        u = a + 1.2 + k * (b - a - 2.4) / 11
        for i in range(16):
            v0, z0 = prof[i]; v1, z1 = prof[i + 1]
            s.B.roof_quad("accent", (s.T(u - 0.09, v0), z0 + 0.38),
                          (s.T(u + 0.09, v0), z0 + 0.38),
                          (s.T(u + 0.09, v1), z1 + 0.38),
                          (s.T(u - 0.09, v1), z1 + 0.38))
    # End bulkheads are corrugated metal like the arch, with vertical
    # corrugation bars following the arch height
    for u in (a, b):
        for i in range(16):
            s.B.g.triangle("roof", P(s.T(u, 0), 0.3),
                           P(s.T(u, prof[i][0]), prof[i][1] + 0.3),
                           P(s.T(u, prof[i + 1][0]), prof[i + 1][1] + 0.3))
        for k in range(-5, 6):
            v = k * 1.05
            hh = math.sqrt(max(0.0, 6.2 ** 2 - v ** 2)) + 0.25
            s.box(u - 0.06, u + 0.06, v - 0.07, v + 0.07, 0.3, hh, "accent")
    # One large warehouse door (east end), personnel door + louver vents
    # (west end); no invented window pairs, no ridge vent
    _pv(s, b, 0, 3.8, 0.35, 4.0, mat="accent", mh=5, bar="trim")
    _pv(s, a, -2.2, 1.1, 0.35, 2.6, mat="accent", mh=1, bar="trim")
    _pv(s, a, 2.6, 1.3, 3.4, 4.5, mat="accent", mh=3, bar="trim")
    _pv(s, b, 4.3, 1.1, 3.2, 4.2, mat="accent", mh=3, bar="trim")
    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 "Eave 0.4 m / total 6.6 m; see README.")

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate",
                      extras={"held": True, "heldReason": "held by independent judge; stage-5 fix pending re-judge; see README"}))
