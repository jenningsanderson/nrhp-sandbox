#!/usr/bin/env python3
"""The Bowers' House (100010159). Evidence: NPS not digitized. Substitute nomination text via search index: 1931, Armena Eller semi-Hawaiian; daylight-basement first story makai (south), lava-rock foundation, tile lanais three sides (two covered), large deck view side, large casements, open arch doorways. Double-pitched hip inferred from Eller semi-Hawaiian type (SAH Archipedia), labelled inference. No photos viewed. NumCBldg 2 - second resource not modelled.
Local frame u at 180.0 deg from east. Sculpt origin = footprint ring
vertex-mean anchor. No arguments; writes candidate.gltf beside itself.
No generator, no photo textures."""
import math, sys
from pathlib import Path

REF = "100010159"; NAME = "The Bowers' House"
GERS = "7bd4318b-dde4-43ee-a8e2-fec164131e6f"
FOOTPRINTS=[
 {'gersId': '7bd4318b-dde4-43ee-a8e2-fec164131e6f', 'version': 4, 'outline': [[-157.788042, 21.296652], [-157.7879, 21.296652], [-157.7879, 21.296769], [-157.788042, 21.296769], [-157.788042, 21.296652]]},
]
ANG = 180.0; EAVE = 5.6; TOTAL = 8.6
WALL = [0.9, 0.86, 0.76, 1]; ROOF = [0.42, 0.36, 0.3, 1]; ACCENT = [0.24, 0.2, 0.16, 1]; TEXTURE = "stucco"
ANCHOR = (-157.787971, 21.296710500000003)
WKB = "01030000000100000005000000fb3bdba337b963c0024bae62f14b354097900f7a36b963c0024bae62f14b354097900f7a36b963c075779d0df94b3540fb3bdba337b963c075779d0df94b3540fb3bdba337b963c0024bae62f14b3540"
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import (UVSculptor, footprint_from_wkb, uv_transform,
                        ModelSpec, write_model, Builder, install_panelization, P)

install_panelization(Builder, [True, 2.6])
PTS = footprint_from_wkb(WKB, *ANCHOR)
T, _th = uv_transform(ANG)
a, b, c, d = (-7.4, 7.4, -6.5, 6.5)  # footprint bounds in UV frame (m)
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
    # Daylight-basement storey below, main floor at lanai level (2.72);
    # nomination not digitized, double-pitched hip inferred from the
    # Eller semi-Hawaiian type and labelled inference.
    s.walls(a, b, c, d, 0, EAVE)
    # Double-pitched hip with an explicit pitch break: shallow flared
    # lower pitch on wide eaves, steep upper pitch, fascia at the break
    s.roof_hip(a, b, c, d, EAVE, 6.3, inset=1.55, over=0.8)
    s.band(a + 0.85, b - 0.85, c + 0.85, d - 0.85, 6.22, 6.42,
           mat="trim", off=0.1)
    s.roof_hip(a + 0.85, b - 0.85, c + 0.85, d - 0.85, 6.35, TOTAL,
               inset=2.15, over=0.3)

    # Tile lanais on three sides at main-floor level: south (makai) and
    # east covered, west open deck; all posted, south deck railed
    lanais = [(a + 0.6, b - 0.6, c - 1.9, c), (b, b + 1.9, c + 0.6, d - 0.6),
              (a - 1.9, a, c + 0.6, d - 0.6)]
    for (u0, u1, v0, v1) in lanais:
        s.box(u0, u1, v0, v1, 2.52, 2.72, "trim")   # tile lanai floor
        s.box(u0, u1, v0, v1, 0.05, 0.25, "accent")  # deck base
    for u in (-6.5, -3.25, 0, 3.25, 6.5):  # south lanai posts, both levels
        s.column(u, c - 1.72, 0.25, 2.52, r=0.11)
        s.column(u, c - 1.72, 2.72, 4.95, r=0.11)
    for v in (-4.5, -1.5, 1.5, 4.5):       # east + west posts
        s.column(b + 1.72, v, 0.25, 2.52, r=0.11)
        s.column(b + 1.72, v, 2.72, 4.95, r=0.11)
        s.column(a - 1.72, v, 0.25, 2.52, r=0.11)
    s.roof_shed_v(a + 0.45, b - 0.45, c - 2.05, c + 0.1, 4.95, 5.55, over=0.12)
    s.roof_shed_u(b - 0.1, b + 2.05, c + 0.45, d - 0.45, 5.55, 4.95, over=0.12)
    s.rail(((a + 0.6, c - 1.9), (b - 0.6, c - 1.9)), 2.72, 3.6, 14)
    s.rail(((a - 1.9, c + 0.6), (a - 1.9, d - 0.6)), 2.72, 3.6, 10)
    s.steps(((a + 0.6, c - 1.9), (b - 0.6, c - 1.9)), 0.5, w=2.0, top=2.52, n=7)

    # Large casements, regular bays; open arch doorways north and south
    for u in (-5.2, -2.6, 2.6, 5.2):
        _pu(s, u, c, 1.6, 3.25, 5.25, mv=1, mh=1)
        _pu(s, u, d, 1.6, 3.25, 5.25, mv=1, mh=1)
        _pu(s, u, c, 1.25, 0.95, 2.35, mv=1, mh=1)  # basement windows
    for v in (-3.2, 0, 3.2):
        _pv(s, a, v, 1.6, 3.25, 5.25, mv=1, mh=1)
        _pv(s, b, v, 1.6, 3.25, 5.25, mv=1, mh=1)
    s.win(((a, d), (b, d)), 0.5, 1.5, 2.72, 5.25, "arch")
    s.win(((b, c), (a, c)), 0.5, 1.5, 2.72, 5.25, "arch")

    # Lava rock is the foundation only, not the whole basement storey:
    # low dark band with irregular rock blocks on the makai face
    s.band(a, b, c, d, 0, 0.85, mat="accent", off=0.1)
    for u, z, w in [(-6.2, 0.08, 1.2), (-4.4, 0.42, 1.0), (-2.5, 0.1, 1.35),
                    (-0.4, 0.45, 1.05), (1.8, 0.08, 1.25), (3.9, 0.42, 1.0),
                    (5.9, 0.1, 1.15)]:
        s.box(u - w / 2, u + w / 2, c - 0.24, c - 0.1, z, z + 0.38, "accent")
    s.band(a, b, c, d, 5.32, 5.6, mat="trim", off=0.08)
    # No chimney: none is evidenced. Second contributing building absent.
    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 "Eave 5.6 m / total 8.6 m; see README.")

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate",
                      extras={"held": True, "heldReason": "held by independent judge; stage-5 fix pending re-judge; see README"}))
