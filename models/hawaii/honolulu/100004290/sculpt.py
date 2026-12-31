#!/usr/bin/env python3
"""Ala Wai Villas (100004290). Evidence: Three Mediterranean/Italianate Revival structures; Buildings 1-2 two-story wood-frame stucco, 44x26 ft, low-pitch clay-tile hipped roof wide boxed overhangs, symmetrical front, open balconies wrought-iron railings, multi-lite casements, entry doors far left/right ground floor, two balconies above, centered casements both levels. Photo p.56 viewed (front, red tile, cream stucco, balcony). Building 3/carport not modelled.
Local frame u at 136.6 deg from east. Sculpt origin = footprint ring
vertex-mean anchor. No arguments; writes candidate.gltf beside itself.
No generator, no photo textures."""
import math, sys
from pathlib import Path

REF = "100004290"; NAME = 'Ala Wai Villas'
GERS = "75147ab7-828a-40da-ad4b-22e2a9086d57"
FOOTPRINTS=[
 {'gersId': '75147ab7-828a-40da-ad4b-22e2a9086d57', 'version': 2, 'outline': [[-157.8212889, 21.2775823], [-157.821379, 21.2776623], [-157.8214381, 21.2776045], [-157.821348, 21.2775245], [-157.8212889, 21.2775823]]},
]
ANG = 136.6; EAVE = 6.2; TOTAL = 7.3
WALL = [0.93, 0.89, 0.8, 1]; ROOF = [0.58, 0.37, 0.29, 1]; ACCENT = [0.12, 0.14, 0.13, 1]; TEXTURE = "stucco"  # desaturated clay tile
ANCHOR = (-157.82136350000002, 21.2775934)
WKB = "010300000001000000050000002cc2a8ff47ba63c0ce7234a20f473540e1d39cbc48ba63c007d561e01447354007e68d3849ba63c0f1b8a8161147354052d4997b48ba63c0b8567bd80b4735402cc2a8ff47ba63c0ce7234a20f473540"
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import (UVSculptor, footprint_from_wkb, uv_transform,
                        ModelSpec, write_model, Builder, install_panelization, P)

install_panelization(Builder, [True, 2.6])
PTS = footprint_from_wkb(WKB, *ANCHOR)
T, _th = uv_transform(ANG)
a, b, c, d = (-6.5, 6.5, -4.4, 4.4)  # footprint bounds in UV frame (m)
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
    # Buildings 1-2 form: 44 x 26 ft, two storeys. Front v=c faces
    # Ala Wai Blvd; Buildings 2-3 have no defensible footprint here.
    s.walls(a, b, c, d, 0, EAVE)
    # Low-pitch clay-tile hip, wide boxed overhang: fascia slab ring at
    # the eave, shallow hip above it
    s.box(a - 0.78, b + 0.78, c - 0.78, d + 0.78, EAVE - 0.32, EAVE, "roof")  # boxed eave
    s.roof_hip(a, b, c, d, EAVE, TOTAL, inset=3.6, over=0.95)
    s.band(a, b, c, d, 3.02, 3.22, mat="trim", off=0.07)
    s.band(a, b, c, d, 0, 0.45, mat="accent", off=0.06)

    def casement(u, v, h0, w=1.05):
        """Multi-lite casement: regular lite grid, protruding sill."""
        _pu(s, u, v, w, h0, h0 + 1.7, mv=1, mh=3)
        s.box(u - w / 2 - 0.09, u + w / 2 + 0.09, v - 0.16, v + 0.16,
              h0 - 0.12, h0, "trim")

    # Symmetrical front: entry doors far left/right, open iron balconies
    # above them, two centred casements on both levels between
    for u in (-4.35, 4.35):
        _pu(s, u, c, 1.15, 0.15, 2.6, mat="accent", mv=1, mh=2)
        _pu(s, u, c, 1.5, 3.35, 5.8, mat="accent", mv=1, mh=3)  # balcony doors
        # Open balcony: slab, wrought-iron railing front and sides, brackets
        s.box(u - 1.35, u + 1.35, c - 1.25, c, 3.16, 3.34, "trim")
        s.rail(((u - 1.35, c - 1.25), (u + 1.35, c - 1.25)), 3.34, 4.3, 15)
        s.rail(((u - 1.35, c - 1.25), (u - 1.35, c)), 3.34, 4.3, 6)
        s.rail(((u + 1.35, c - 1.25), (u + 1.35, c)), 3.34, 4.3, 6)
        for du in (-1.05, 0, 1.05):
            s.box(u + du - 0.09, u + du + 0.09, c - 1.05, c - 0.15,
                  2.72, 3.16, "accent")
        s.steps(((u - 0.9, c), (u + 0.9, c)), 0.5, w=1.8, top=0.3, n=2)
    casement(-1.05, c, 0.95); casement(1.05, c, 0.95)
    casement(-1.05, c, 3.95); casement(1.05, c, 3.95)

    # Side elevations: external stair with iron handrail to a rounded-arch
    # entry at the top, multi-lite casements above the ground entry
    for k in range(9):
        s.box(b + 0.15, b + 1.15, -3.6 + k * 0.55, -3.05 + k * 0.55,
              0, 0.36 * (k + 1), "trim")
    s.rail(((b + 1.12, -3.6), (b + 1.12, 1.35)), 0.9, 4.1, 12)
    s.win(((b, 1.15), (b, 2.75)), 0.5, 1.05, 3.3, 5.75, "arch")
    _pv(s, b, -2.6, 1.05, 0.15, 2.6, mat="accent", mv=1, mh=2)
    _pv(s, b, 3.4, 1.0, 3.95, 5.65, mv=1, mh=3)
    _pv(s, a, -1.8, 1.0, 0.95, 2.65, mv=1, mh=3)
    _pv(s, a, 1.8, 1.0, 0.95, 2.65, mv=1, mh=3)
    _pv(s, a, -1.8, 1.0, 3.95, 5.65, mv=1, mh=3)
    _pv(s, a, 1.8, 1.0, 3.95, 5.65, mv=1, mh=3)

    # Rear: central jalousie sets with narrow jalousies either side,
    # horizontal slats read as regular lines
    for u in (-2.6, 2.6):
        _pu(s, u, d, 1.7, 1.15, 2.65, mh=5)
        _pu(s, u, d, 1.7, 4.05, 5.55, mh=5)
    for u in (-5.2, 0, 5.2):
        _pu(s, u, d, 0.65, 1.3, 2.5, mh=4)
        _pu(s, u, d, 0.65, 4.2, 5.4, mh=4)

    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 "Eave 6.2 m / total 7.3 m; see README.")

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate",
                      extras={"held": True, "heldReason": "held by independent judge; stage-5 fix pending re-judge; see README"}))
