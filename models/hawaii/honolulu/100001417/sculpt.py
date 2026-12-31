#!/usr/bin/env python3
"""Cooper Apartments (100001417). Evidence: Two-story L-shaped CMU apartment building, wings 24.5ft wide, longer perpendicular Seaside Ave, shorter parallel, enclosed NW courtyard with moongate (7.8ft dia), lanai/walkways overlooking courtyard both floors, hipped roof flat concrete tile, sliding windows, fireplace in courtyard mauka wall. Photos 1-12 viewed.
Local frame u at -45 deg from east. Sculpt origin = footprint ring
vertex-mean anchor. No arguments; writes candidate.gltf beside itself.
No generator, no photo textures."""
import math, sys
from pathlib import Path

REF = '100001417'; NAME = 'Cooper Apartments'
GERS = '00bea20d-a3e3-47ee-bb41-86a9a9e4a21b'
FOOTPRINTS=[
 {'gersId': '00bea20d-a3e3-47ee-bb41-86a9a9e4a21b', 'version': 2, 'outline': [[-157.8266643, 21.2805308], [-157.8267186, 21.2804742], [-157.8265524, 21.2803359], [-157.826456, 21.2804364], [-157.8265108, 21.2804821], [-157.826553, 21.2804382], [-157.8266643, 21.2805308]]},
]
ANG = -45; EAVE = 6.0; TOTAL = 7.45
WALL = [0.92, 0.9, 0.84, 1]; ROOF = [0.6, 0.45, 0.35, 1]  # flat concrete tile
ACCENT = [0.27, 0.3, 0.28, 1]; TEXTURE = 'cmu'  # green-grey frames/gate
ANCHOR = (-157.82658848571427, 21.280461199999998)
WKB = '01030000000100000007000000aaa8b00874ba63c04e85d3ddd0473540d6bf907a74ba63c02c5f3c28cd473540c5cd041e73ba63c00d65f217c4473540a872da5372ba63c0a49b0eaeca4735404ef9c6c672ba63c0089dc6accd47354024ed461f73ba63c0928c41ccca473540aaa8b00874ba63c04e85d3ddd0473540'
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import (UVSculptor, footprint_from_wkb, uv_transform,
                        ModelSpec, write_model, Builder, install_panelization)

install_panelization(Builder, [True, 2.6])
PTS = footprint_from_wkb(WKB, *ANCHOR)
T, _th = uv_transform(ANG)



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

    # L-plan, wings 24.5 ft wide, courtyard in the notch (u<4.2, v>-0.8)
    s.walls(-11, 12.5, -8.3, -0.8, 0, 6.0)   # long wing
    s.walls(4.2, 11.6, -8.3, 7.5, 0, 6.0)    # short wing
    # Low-pitch hipped flat-concrete-tile roofs, broad overhangs, boxed
    # eave fascia; the two hips meet over the corner at one ridge height
    s.roof_hip(-11, 12.5, -8.3, -0.8, 6.0, 7.45, inset=3.9, over=0.8)
    s.roof_hip(4.2, 11.6, -8.3, 7.5, 6.0, 7.45, inset=3.9, over=0.8)
    s.band(-11, 12.5, -8.3, -0.8, 5.68, 6.02, mat="trim", off=0.82)
    s.band(4.2, 11.6, -8.3, 7.5, 5.68, 6.02, mat="trim", off=0.82)

    def sliding_set_u(u, v, z0, n=3):
        """Set of sliding windows, each three horizontal panes."""
        _pu(s, u, v, 0.82 * n, z0, z0 + 1.5, mv=n - 1, mh=2)

    def sliding_set_v(u, v, z0, n=3):
        _pv(s, u, v, 0.82 * n, z0, z0 + 1.5, mv=n - 1, mh=2)

    # Courtyard faces: two sets of three sliders + doors per floor on the
    # long wall, one set + door on the short wall (Section 7)
    for z0 in (1.15, 4.05):
        sliding_set_u(-7.6, -0.8, z0); sliding_set_u(-1.2, -0.8, z0)
        _pu(s, -4.4, -0.8, 0.95, z0 - 0.95, z0 + 1.25, mat="accent")
        _pu(s, 2.2, -0.8, 0.95, z0 - 0.95, z0 + 1.25, mat="accent")
        sliding_set_v(4.2, 2.6, z0)
        _pv(s, 4.2, 5.6, 0.95, z0 - 0.95, z0 + 1.25, mat="accent")
    # Outer faces: set of four sliders makai, set of three to Seaside Ave,
    # small 1x1 double-hung bathroom windows
    for z0 in (1.15, 4.05):
        sliding_set_u(-6.0, -8.3, z0, n=4); sliding_set_u(3.0, -8.3, z0, n=4)
        sliding_set_v(11.6, 0.5, z0); sliding_set_v(11.6, 4.8, z0)
        _pv(s, -11, -4.5, 0.7, z0 + 0.35, z0 + 1.35, mh=1)
        _pu(s, 8.0, 7.5, 0.7, z0 + 0.35, z0 + 1.35, mh=1)
        _pu(s, 10.2, 7.5, 1.1, z0, z0 + 1.5, mv=1, mh=1)

    # Courtyard lanai/walkways both floors, 5'-9" wide: ground slab,
    # second-floor slab on five rectangular columns, art-deco railing
    s.box(-11, 4.2, -0.8, 1.0, 0.02, 0.2, "trim")
    s.box(2.4, 4.2, -0.8, 7.5, 0.02, 0.2, "trim")
    s.box(-11, 4.2, -0.8, 1.0, 2.85, 3.08, "trim")
    s.box(2.4, 4.2, -0.8, 7.5, 2.85, 3.08, "trim")
    for u in (-10.2, -6.8, -3.4, 0.0, 3.4):
        s.box(u - 0.16, u + 0.16, 0.72, 1.04, 0.2, 2.85, "wall")
    for v in (2.6, 5.2):
        s.box(2.4, 2.72, v - 0.16, v + 0.16, 0.2, 2.85, "wall")
    s.rail(((-11, 0.95), (4.2, 0.95)), 3.08, 3.95, 26)
    s.rail(((2.45, -0.8), (2.45, 7.5)), 3.08, 3.95, 14)
    for k in range(7):  # deco swags between railing posts (diagonal bars)
        u = -10.4 + k * 2.05
        s.box(u, u + 1.5, 0.9, 1.0, 3.35, 3.45, "accent")

    # Moongate: open 7'-10" ring with metal gate in the Seaside courtyard
    # wall, under the straight-run stair; wall scallops up toward it.
    # Wall plane u=-11, gate centre v=3.35, ring radius 1.2 m.
    s.box(-11.25, -10.95, -0.8, 1.95, 0, 1.55, "wall")   # wall south of gate
    s.box(-11.25, -10.95, 4.75, 7.5, 0, 1.55, "wall")    # wall north of gate
    s.box(-11.25, -10.95, 1.95, 4.75, 2.62, 3.05, "wall")  # lintel over ring
    for k in range(5):  # scalloped steps up the wall toward the building
        s.box(-11.25, -10.95, -0.8 + k * 0.55, -0.25 + k * 0.55,
              1.55 + k * 0.28, 1.83 + k * 0.28, "wall")
    for k in range(20):  # the ring itself, segmented
        a = 2 * math.pi * k / 20
        cv, cz = 3.35 + 1.2 * math.cos(a), 1.42 + 1.2 * math.sin(a)
        s.box(-11.28, -10.92, cv - 0.17, cv + 0.17, cz - 0.17, cz + 0.17, "trim")
    for k in range(7):  # metal gate bars inside the ring
        v = 2.5 + k * 0.28
        top = 1.42 + math.sqrt(max(0.0, 1.2 ** 2 - (v - 3.35) ** 2))
        s.box(-11.14, -11.06, v - 0.03, v + 0.03, 0.05, top - 0.05, "accent")
    s.box(-11.14, -11.06, 2.35, 4.35, 1.35, 1.43, "accent")
    # Straight-run stair over the moongate up to the second-floor lanai
    for k in range(12):
        s.box(-10.9, -9.7, 0.6 + k * 0.42, 1.05 + k * 0.42,
              0, 0.26 * (k + 1), "trim")
    s.rail(((-9.75, 0.7), (-9.75, 5.6)), 1.2, 4.0, 10)
    # Dogleg stair at the mauka end of the short-wing lanai, descending
    # to the courtyard behind a perforated masonry screen
    for k in range(6):
        s.box(2.55, 3.35, 6.9 - k * 0.34, 7.25 - k * 0.34, 0, 3.08 - 0.26 * k, "trim")
        s.box(3.45, 4.15, 5.0 + k * 0.34, 5.35 + k * 0.34, 0, 1.55 - 0.26 * k, "trim")
    s.box(2.4, 4.2, 4.85, 5.05, 0, 1.5, "wall")
    for k in range(6):  # perforations read as dark slots in the screen
        s.box(2.55 + k * 0.28, 2.72 + k * 0.28, 4.82, 5.08, 0.35, 1.25, "accent")

    # Courtyard perimeter wall (mauka) with outdoor fireplace, stepped
    # chimney and round-arched cap
    s.box(-11, 4.2, 7.2, 7.5, 0, 1.55, "wall")
    s.box(-1.3, 0.5, 6.75, 7.45, 0, 2.35, "accent")
    _pu(s, -0.4, 6.72, 0.95, 0.25, 1.25, mat="trim")
    s.box(-0.85, 0.05, 6.9, 7.35, 2.35, 2.95, "accent")
    s.cyl(-0.4, 7.12, 0.34, 2.95, 3.3, mat="accent")

    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 "Eave 6.0 m / total 7.45 m; see README.")

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate",
                      extras={"held": True, "heldReason": "held by independent judge; stage-5 fix pending re-judge; see README"}))
