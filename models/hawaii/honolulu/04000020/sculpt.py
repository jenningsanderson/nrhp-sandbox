#!/usr/bin/env python3
"""Kyoto Gardens of Honolulu Memorial Park (04000020). Evidence: Sanju Pagoda: 3-tier concrete/steel columbarium, foundation 22.6ft sq, floors 21/18.5/16.5ft sq, eaves extend ~14ft, roof top 80ft, total with ku-rin spire 116ft; engawa balconies wrap tiers; double doors south. Kinkaku-ji (38.6x28.1ft, 38ft high) south not modelled. Photos 1-8 viewed (pagoda + Kinkaku-ji).
Local frame u at 45 deg from east. Sculpt origin = footprint ring
vertex-mean anchor. No arguments; writes candidate.gltf beside itself.
No generator, no photo textures."""
import math, sys
from pathlib import Path

REF = '04000020'; NAME = 'Kyoto Gardens of Honolulu Memorial Park'
GERS = '6df27754-5f0a-4853-a2dd-095ba41e1b8b'
FOOTPRINTS=[
 {'gersId': '6df27754-5f0a-4853-a2dd-095ba41e1b8b', 'version': 1, 'outline': [[-157.8472937, 21.3253057], [-157.8473159, 21.3253264], [-157.8473662, 21.3252801], [-157.8473434, 21.3252589], [-157.8473937, 21.3252133], [-157.8473762, 21.3251962], [-157.8473909, 21.3251832], [-157.8473621, 21.3251544], [-157.8473475, 21.325168], [-157.8473306, 21.3251515], [-157.8472803, 21.3251974], [-157.8472616, 21.3251796], [-157.8472103, 21.3252273], [-157.8472294, 21.3252451], [-157.8472069, 21.3252654], [-157.8472723, 21.3253257], [-157.8472937, 21.3253057]]},
]
ANG = 45; EAVE = 20.5; TOTAL = 35.4
WALL = [0.88, 0.85, 0.78, 1]; ROOF = [0.33, 0.35, 0.34, 1]  # elastomeric membrane
ACCENT = [0.24, 0.36, 0.33, 1]; TEXTURE = 'stucco'  # copper ku-rin / dark bays
ANCHOR = (-157.84731027647058, 21.325234347058824)
WKB = '010300000001000000110000006b73ad071dbb63c0d0b3fe3b4753354030fc3b361dbb63c082864897485335408c97b89f1dbb63c0248a7f8e4553354068efe76f1dbb63c0a23bd22a44533540c48a64d91dbb63c068b9c72d41533540154db1b41dbb63c092c8e30e40533540b24d85d31dbb63c06935c9343f533540d66b1f971dbb63c087269a513d5335401e1b81781dbb63c0abb4c5353e533540cdfc0f551dbb63c0cfbef2203d533540716193eb1cbb63c086be05234053354003e55bc41cbb63c08c5363f83e533540b36ac6581cbb63c03244a91842533540b6a6d4801cbb63c02baf4b4343533540420ea5511cbb63c03685df9744533540d069ccda1cbb63c05e0c8a8b485335406b73ad071dbb63c0d0b3fe3b47533540'
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import (UVSculptor, footprint_from_wkb, uv_transform,
                        ModelSpec, write_model, Builder, install_panelization, P)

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

    def ho_gyo_roof(half, eave, top, lift):
        """Ho-gyo pyramidal roof: concave profile, corners sweep up.

        Height over the square plan: steep near the apex, flaring flat at
        the eave mid-edge, with an added corner lift (Photos 3-4). A pale
        double-eave slab under the edge gives the deep eave underside.
        """
        n = 14

        def h(u, v):
            r = max(abs(u), abs(v)) / half
            corner = (abs(u * v) / half ** 2) ** 3 * r ** 4
            return eave + (top - eave) * (1 - r) ** 1.55 + lift * corner

        for i in range(n):
            for j in range(n):
                u0 = -half + 2 * half * i / n; u1 = -half + 2 * half * (i + 1) / n
                v0 = -half + 2 * half * j / n; v1 = -half + 2 * half * (j + 1) / n
                s.B.g.quad("roof", P(s.T(u0, v0), h(u0, v0)), P(s.T(u1, v0), h(u1, v0)),
                           P(s.T(u1, v1), h(u1, v1)), P(s.T(u0, v1), h(u0, v1)), u=1, v=1)
        # double-eave underside: two stacked slabs, upper inset
        s.box(-half + 0.15, half - 0.15, -half + 0.15, half - 0.15, eave - 0.42, eave - 0.18, "roof")
        s.box(-half + 0.35, half - 0.35, -half + 0.35, half - 0.35,
              eave - 0.18, eave + 0.02, "roof")
        # mite-saki kumimono: three-layer bracket stacks at the corners,
        # plus regular rafter tails under the eave edge
        for cu in (-half + 0.55, half - 0.55):
            for cv in (-half + 0.55, half - 0.55):
                for k in range(3):
                    w = 0.85 - 0.18 * k
                    s.box(cu - w / 2, cu + w / 2, cv - w / 2, cv + w / 2,
                          eave - 1.05 + 0.22 * k, eave - 0.83 + 0.22 * k, "trim")
        steps = int(2 * half / 0.85)
        for i in range(steps + 1):
            t = -half + 0.45 + i * (2 * half - 0.9) / steps
            s.box(t - 0.09, t + 0.09, -half - 0.05, -half + 0.5, eave - 0.62, eave - 0.42, "trim")
            s.box(t - 0.09, t + 0.09, half - 0.5, half + 0.05, eave - 0.62, eave - 0.42, "trim")
            s.box(-half - 0.05, -half + 0.5, t - 0.09, t + 0.09, eave - 0.62, eave - 0.42, "trim")
            s.box(half - 0.5, half + 0.05, t - 0.09, t + 0.09, eave - 0.62, eave - 0.42, "trim")

    def engawa(half, z, rail_h=0.95):
        s.box(-half, half, -half, half, z - 0.28, z, "trim")
        s.rail(((-half, -half), (half, -half)), z, z + rail_h, 11)
        s.rail(((half, half), (-half, half)), z, z + rail_h, 11)
        s.rail(((-half, half), (-half, -half)), z, z + rail_h, 11)
        s.rail(((half, -half), (half, half)), z, z + rail_h, 11)
        for cu in (-half + 0.25, half - 0.25):  # concrete corner posts
            for cv in (-half + 0.25, half - 0.25):
                s.box(cu - 0.16, cu + 0.16, cv - 0.16, cv + 0.16, z, z + rail_h, "trim")

    def tier_openings(half, z0, z1):
        """Columbarium floors read as dark recessed bays, three per face,
        divided by pale piers -- not one invented centred window."""
        for c in (-0.62, 0.0, 0.62):
            _pu(s, c * half, -half, half * 0.52, z0, z1, mv=1)
            _pu(s, c * half, half, half * 0.52, z0, z1, mv=1)
            _pv(s, -half, c * half, half * 0.52, z0, z1, mv=1)
            _pv(s, half, c * half, half * 0.52, z0, z1, mv=1)

    # Tier bodies: floors 21 / 18.5 / 16.5 ft square (Section 7)
    s.walls(-3.2, 3.2, -3.2, 3.2, 0, 6.2)
    s.walls(-2.8, 2.8, -2.8, 2.8, 8.6, 13.2)
    s.walls(-2.5, 2.5, -2.5, 2.5, 15.6, 20.2)
    ho_gyo_roof(7.4, 6.5, 9.5, 0.85)
    ho_gyo_roof(6.4, 13.5, 16.5, 0.75)
    ho_gyo_roof(5.6, 20.5, 24.4, 0.65)

    # Engawa balconies wrap every tier: first 9 ft wide and functional,
    # upper two ~2 ft, integrated into the eave below (Section 7)
    engawa(5.5, 5.55)
    engawa(3.45, 8.35, rail_h=0.8)
    engawa(3.15, 15.35, rail_h=0.8)

    tier_openings(3.2, 3.9, 5.35)
    tier_openings(2.8, 10.6, 12.7)
    tier_openings(2.5, 17.6, 19.7)
    _pu(s, 0, -3.2, 1.9, 0.15, 3.3, mv=1)  # large double doors, south
    s.band(-3.2, 3.2, -3.2, 3.2, 0, 0.6, mat="accent", off=0.08)

    # Ku-rin copper spire: slender shaft, nine rings, small finial --
    # total 116 ft (35.4 m), roof top 80 ft (24.4 m)
    s.box(-0.55, 0.55, -0.55, 0.55, 24.2, 24.75, "accent")
    s.cyl(0, 0, 0.13, 24.4, 34.6, mat="accent")
    for k in range(9):
        z = 27.2 + k * 0.78
        s.cyl(0, 0, 0.37 - 0.018 * k, z, z + 0.15, mat="accent")
    s.cone(0, 0, 0.2, 34.55, 35.4, mat="accent")

    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 "Eave 20.5 m / total 35.4 m; see README.")

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate",
                      extras={"held": True, "heldReason": "held by independent judge; stage-5 fix pending re-judge; see README"}))
