#!/usr/bin/env python3
"""Kaiser, Henry J. and Alyce, Estate (100004289). Evidence: One-story International Style cross-plan house 12155sqft, footprint spans 240x185ft, flat roof thickened edge, 20ft grid, living 40x60ft, entry hall 20x60ft, porte cochere leg, guest/master wings parallel shore, 10x10ft sliding glass doors ocean/pool sides, silver travertine + stucco walls, 20ft covered lanai. Floor/roof plans + description viewed; photos embedded.
Local frame u at 45 deg from east. Sculpt origin = footprint ring
vertex-mean anchor. No arguments; writes candidate.gltf beside itself.
No generator, no photo textures."""
import math, sys
from pathlib import Path

REF = '100004289'; NAME = 'Kaiser, Henry J. and Alyce, Estate'
GERS = '08c1209b-59c1-4375-af90-1b04981aad4b'
FOOTPRINTS=[
 {'gersId': '08c1209b-59c1-4375-af90-1b04981aad4b', 'version': 2, 'outline': [[-157.7086453, 21.2684991], [-157.7088292, 21.2683414], [-157.7086253, 21.268135], [-157.7088249, 21.2679638], [-157.7087461, 21.2678841], [-157.7084277, 21.2681573], [-157.7083131, 21.2680412], [-157.708248, 21.268097], [-157.7084656, 21.2683174], [-157.7083064, 21.2684539], [-157.7084119, 21.2685607], [-157.7085712, 21.2684241], [-157.7086453, 21.2684991]]},
]
ANG = 45; EAVE = 4.2; TOTAL = 5.25
WALL = [0.9, 0.88, 0.82, 1]; ROOF = [0.82, 0.8, 0.75, 1]
ACCENT = [0.2, 0.34, 0.38, 1]; TEXTURE = 'travertine'  # glass / pool
ANCHOR = (-157.7085430769231, 21.268259546153846)
WKB = '0103000000010000000d000000da7ee838adb663c06481655bbc443540650e93baaeb663c0b129a105b2443540c813f70eadb663c0b8e9cf7ea4443540e5828eb1aeb663c00b838d46994435405d154d0caeb663c04f9e680d9444354093629170abb663c004aff1f4a544354082fa3b80aab663c008fb1b599e443540a3aeb5f7a9b663c0dd274701a2443540eaca0cc0abb663c0a0f2f972b044354085f12e72aab663c0d1fb1065b94435401cd36e4fabb663c0a97ddf64c0443540665c829dacb663c04ff51a71b7443540da7ee838adb663c06481655bbc443540'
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

    # Cross plan legs (footprint outline = roof/lanai edge; enclosed cores
    # are inset so the 20 ft covered lanai and porte cochere read as open
    # covered space, shrinking solid area toward the stated 12,155 sq ft)
    legs = [(-15, 10.5, -16, 15), (-44, -15, -14.7, -3), (10.5, 33, -2, 14.5),
            (-15, 11, 15, 27), (0, 9.5, -34, -16)]
    for r in legs:
        s.box(r[0], r[1], r[2], r[3], 0, 0.18, "trim")            # floor slab
        s.box(r[0] - 0.4, r[1] + 0.4, r[2] - 0.4, r[3] + 0.4,
              4.2, 4.6, "roof")                                   # flat roof
        s.band(r[0], r[1], r[2], r[3], 3.85, 4.2, mat="trim", off=0.42)

    # Enclosed cores, glass recessed 20 ft (6.1 m) behind the lanai edge
    s.walls(-44, -15, -8.6, -3, 0.18, 4.2)      # guest wing core
    s.walls(-15, 10.5, -9.9, 15, 0.18, 4.2)     # living/entry core
    s.walls(10.5, 26.9, -2, 14.5, 0.18, 4.2)    # master wing core
    s.walls(0, 9.5, -27.9, -16, 0.18, 4.2)      # south leg core

    def glass_u(u0, u1, v):
        """Continuous 10 ft sliding glass doors, bronze mullions."""
        _pu(s, (u0 + u1) / 2, v, u1 - u0, 0.2, 3.95,
            mv=max(1, int((u1 - u0) / 3.05)), bar="trim")

    def glass_v(u, v0, v1):
        _pv(s, u, (v0 + v1) / 2, v1 - v0, 0.2, 3.95,
            mv=max(1, int((v1 - v0) / 3.05)), bar="trim")

    glass_u(-43.6, -15.4, -8.6)     # guest wing to pool/ocean
    glass_u(-14.6, 10.1, -9.9)      # living room to lanai/pool
    glass_v(26.9, -1.6, 14.1)       # master wing to ocean lanai
    glass_u(0.4, 9.1, -27.9)        # south leg end
    glass_v(-15, -9.5, 14.6)        # living west glass (corner)
    glass_u(11.0, 26.4, -2)         # master south glass
    # Mauka walls largely opaque: travertine with intermittent sliders
    for u in (-38, -29, -20):
        _pu(s, u, -3, 3.0, 0.2, 3.95)
    for u in (-9, 0, 6):
        _pu(s, u, 15, 3.0, 0.2, 3.95)

    def roof_columns_u(u0, u1, v):
        n = max(2, int((u1 - u0) / 6.1))
        for k in range(n + 1):
            u = u0 + (u1 - u0) * k / n
            s.box(u - 0.15, u + 0.15, v - 0.15, v + 0.15, 0.18, 4.2, "accent")

    def roof_columns_v(u, v0, v1):
        n = max(2, int((v1 - v0) / 6.1))
        for k in range(n + 1):
            v = v0 + (v1 - v0) * k / n
            s.box(u - 0.15, u + 0.15, v - 0.15, v + 0.15, 0.18, 4.2, "accent")

    # Steel columns at 20 ft intervals carry the roof over the open lanai
    roof_columns_u(-43.8, -15.2, -14.45)
    roof_columns_u(-14.8, 10.3, -15.75)
    roof_columns_v(32.75, -1.8, 14.3)
    roof_columns_u(0.25, 9.25, -33.75)

    # Porte cochere leg: fully open, columns both sides, travertine entry
    # wall with the 10 x 10 ft entry doors at its inner end
    roof_columns_v(-14.75, 15.5, 26.75)
    roof_columns_v(10.75, 15.5, 26.75)
    roof_columns_u(-14.75, 10.75, 26.75)
    s.box(-15, 11, 14.85, 15.15, 0.18, 4.2, "wall")
    _pu(s, -2, 15.18, 3.05, 0.2, 3.25, mat="accent", mv=1, bar="trim")
    for u in (-12, -8.5, 3.5, 7.5):  # travertine slab joints/fins
        s.box(u - 0.09, u + 0.09, 15.1, 15.45, 0.18, 4.2, "trim")

    # Sloped skylight at the living/master junction (evidence), replacing
    # the token rooftop box; helipad disc retained flat on the roof
    s.B.roof_quad("accent", (s.T(-3, 8.5), 4.62), (s.T(5, 8.5), 4.62),
                  (s.T(5, 13.5), 5.25), (s.T(-3, 13.5), 5.25))
    for k in range(4):
        u = -1.5 + k * 1.9
        s.box(u - 0.06, u + 0.06, 8.5, 13.5, 4.66, 4.78, "trim")
    s.cyl(-7, -3, 3.1, 4.6, 4.7, mat="trim")

    # Sculptural spiral stair at the guest/living crux, up to the roof
    s.cyl(-17.6, -17.2, 0.32, 0, 4.6, mat="trim")
    for k in range(14):
        a = k * 0.62
        cu, cv = -17.6 + 1.35 * math.cos(a), -17.2 + 1.35 * math.sin(a)
        s.box(cu - 0.55, cu + 0.55, cv - 0.4, cv + 0.4,
              0.3 * k, 0.3 * k + 0.16, "trim")

    # 25 m pool at the crux of guest and living wings (approximate edge):
    # white coping, dark-green lane lines on pale water
    s.box(-39, -9, -31.5, -19.5, 0.02, 0.22, "trim")
    s.box(-38.4, -9.6, -30.9, -20.1, 0.22, 0.3, "accent")
    for k in range(5):
        v = -29.6 + k * 2.15
        s.box(-38.2, -9.8, v - 0.09, v + 0.09, 0.3, 0.34, "trim")

    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 "Eave 4.2 m / total 5.25 m; see README.")

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate",
                      extras={"held": True, "heldReason": "held by independent judge; stage-5 fix pending re-judge; see README"}))
