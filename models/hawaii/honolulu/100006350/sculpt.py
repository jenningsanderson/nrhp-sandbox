#!/usr/bin/env python3
"""Waimalu Shopping Center (100006350). Evidence: NPS Text/Photos not digitized (1965-byte placeholder). Substitute: two increments (1959,1962) each 12 bays, two-story concrete/CMU, shops below apartments above, precast concrete barrel-vault roofs, corrugated-metal scalloped barrel canopy echoing vaults, open concrete-tile/breeze-block screen + horizontal metal grills at second floor (Historic Hawaii / Sato context study / DLNR comment letters, searched 2026-12-30). No nomination photos viewed.
Local frame u at 154.1 deg from east. Sculpt origin = footprint ring
vertex-mean anchor. No arguments; writes candidate.gltf beside itself.
No generator, no photo textures."""
import math, sys
from pathlib import Path

REF = "100006350"; NAME = 'Waimalu Shopping Center'
GERS = "09ad5ec0-1ee2-41ab-b0c2-fef947a513d2"
FOOTPRINTS=[
 {'gersId': '09ad5ec0-1ee2-41ab-b0c2-fef947a513d2', 'version': 3, 'outline': [[-157.949217, 21.3856627], [-157.9492262, 21.3856452], [-157.9505127, 21.3862302], [-157.9505224, 21.3862116], [-157.950645, 21.3862674], [-157.9507517, 21.3860641], [-157.9506378, 21.3860124], [-157.9506565, 21.3859769], [-157.950229, 21.3857825], [-157.9502104, 21.385818], [-157.950117, 21.3857755], [-157.9501361, 21.3857392], [-157.9493942, 21.3854018], [-157.9493752, 21.3854382], [-157.9492769, 21.3853935], [-157.9491703, 21.3855968], [-157.9491599, 21.3856167], [-157.9491513, 21.3856329], [-157.949217, 21.3856627]]},
]
ANG = 154.1; EAVE = 7.0; TOTAL = 8.6
WALL = [0.88, 0.85, 0.78, 1]; ROOF = [0.72, 0.7, 0.66, 1]; ACCENT = [0.26, 0.25, 0.23, 1]; TEXTURE = "stucco"  # dark glazing, no teal
ANCHOR = (-157.94991053333334, 21.385792533333333)
WKB = "01030000000100000013000000d57954fc5fbe63c07dc96bcaba62354034b09f0f60be63c000dcd1a4b9623540d81d9c996abe63c040ba7dfbdf623540b2c3f3ad6abe63c0f9556fc3de623540642310af6bbe63c0ce829a6be2623540ba43d48e6cbe63c0e0a8cb18d5623540edaaf69f6bbe63c0b8d969b5d16235405b272ec76bbe63c0ef82d261cf623540bfd6a54668be63c07fde54a4c2623540360aa41f68be63c04835ecf7c4623540f54bc45b67be63c01a19e42ec2623540f887d28367be63c003c9e0cdbf6235406300f26f61be63c0cdd13eb1a96235404574194861be63c00da1ef13ac623540250bf37960be63c04a97fe25a9623540b49a649a5fbe63c03771cd78b6623540972595845fbe63c09c4aabc6b7623540970e8c725fbe63c0fbc275d6b8623540d57954fc5fbe63c07dc96bcaba623540"
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import (UVSculptor, footprint_from_wkb, uv_transform,
                        ModelSpec, write_model, Builder, install_panelization, P)

install_panelization(Builder, [True, 2.6])
PTS = footprint_from_wkb(WKB, *ANCHOR)
T, _th = uv_transform(ANG)
a, b, c, d = (-78.5, 91.6, -18.5, 15.5)  # footprint bounds in UV frame (m)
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
    # Two increments (1959, 1962) of 12 bays each + east annex.
    # Nomination not digitized: bay/vault rhythm approximate, from
    # substitute sources only.
    s.walls(-78, 78, -16, 11, 0, EAVE)
    s.walls(78, 91, -14, 11, 0, 5.2)

    def barrel_vault(u0, u1, v0, v1, z_eave, rise):
        """True barrel (curved) vault profile across the bay, axis along v."""
        seg = 9
        for i in range(seg):
            f0, f1 = i / seg, (i + 1) / seg
            ua, ub = u0 + (u1 - u0) * f0, u0 + (u1 - u0) * f1
            za = z_eave + rise * math.sqrt(max(0.0, 1 - (2 * f0 - 1) ** 2))
            zb = z_eave + rise * math.sqrt(max(0.0, 1 - (2 * f1 - 1) ** 2))
            for j in range(4):  # panelize along v
                va = v0 + (v1 - v0) * j / 4; vb = v0 + (v1 - v0) * (j + 1) / 4
                s.B.roof_quad("roof", (s.T(ua, va), za), (s.T(ub, va), zb),
                              (s.T(ub, vb), zb), (s.T(ua, vb), za))

    for i in range(24):
        u = -78 + i * 6.5
        # Second increment sits a touch higher; expansion joint at u=0
        barrel_vault(u + 0.12, u + 6.38, -15.6, 10.6,
                     EAVE + (0.18 if i >= 12 else 0), TOTAL - EAVE)
    s.box(-0.45, 0.45, -16.3, 11.2, 0, EAVE + 0.35, "trim")  # joint pier
    barrel_vault(78.3, 84.6, -13.6, 10.6, 5.2, 1.15)          # annex vaults
    barrel_vault(84.9, 90.8, -13.6, 10.6, 5.2, 1.15)

    def scallop_canopy(u0, u1):
        """Continuous scalloped barrel canopy echoing the vaults."""
        seg = 7
        for i in range(seg):
            f0, f1 = i / seg, (i + 1) / seg
            ua, ub = u0 + (u1 - u0) * f0, u0 + (u1 - u0) * f1
            za = 3.3 + 0.85 * math.sqrt(max(0.0, 1 - (2 * f0 - 1) ** 2))
            zb = 3.3 + 0.85 * math.sqrt(max(0.0, 1 - (2 * f1 - 1) ** 2))
            s.B.roof_quad("roof", (s.T(ua, -18.7), za), (s.T(ub, -18.7), zb),
                          (s.T(ub, -16.05), zb + 0.25), (s.T(ua, -16.05), za + 0.25))

    for i in range(24):
        u = -78 + i * 6.5
        scallop_canopy(u + 0.1, u + 6.4)
        # Storefront glazing + entry per bay, clear of the canopy
        _pu(s, u + 3.25, -16, 4.9, 0.25, 3.1, mv=3, mh=1)
        if i % 3 == 1:
            _pu(s, u + 3.25, -16.08, 1.15, 0.15, 2.7, mat="accent", mv=1)
        s.box(u - 0.16, u + 0.16, -18.55, -18.3, 0, 3.35, "trim")  # canopy post
        s.box(u - 0.24, u + 0.24, -16.4, -15.85, 0, EAVE, "trim")  # pilaster
    s.box(77.85, 78.15, -18.55, -18.3, 0, 3.35, "trim")

    # Second floor: open breeze-block screen (light blocks with gaps)
    # over a recessed dark apartment-window band, horizontal grills
    s.box(-78, 78, -16.02, -15.88, 4.05, 6.75, "accent")
    for i in range(24):
        _pu(s, -78 + i * 6.5 + 3.25, -16.1, 3.4, 4.45, 6.35, mv=2, mh=1)
    for row in range(3):
        z = 4.18 + row * 0.88
        for k in range(104):
            u = -77.3 + k * 1.5 + (0.75 if row % 2 else 0)
            if u > 77.5:
                continue
            s.box(u - 0.52, u + 0.52, -16.48, -16.3, z, z + 0.62, "trim")
    for z in (4.05, 5.4, 6.72):  # horizontal metal grills
        s.box(-78, 78, -16.55, -16.42, z, z + 0.09, "accent")
    s.band(-78, 78, -16, 11, 3.55, 3.85, mat="trim", off=0.1)

    # Annex storefronts and rear apartment windows, regular rhythm
    for u in (80.5, 84.5, 88.5):
        _pu(s, u, -14, 2.9, 0.25, 3.1, mv=2, mh=1)
    for i in range(24):
        _pu(s, -78 + i * 6.5 + 3.25, 11, 2.6, 4.45, 6.35, mv=1, mh=1)
        _pu(s, -78 + i * 6.5 + 3.25, 11, 3.6, 0.4, 2.9, mv=2)
    _pv(s, -78, -2.5, 4.2, 0.4, 3.0, mv=2)
    _pv(s, 91, -1.5, 4.2, 0.4, 3.0, mv=2)

    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 "Eave 7.0 m / total 8.6 m; see README.")

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate",
                      extras={"held": True, "heldReason": "held by independent judge; stage-5 fix pending re-judge; see README"}))
