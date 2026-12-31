#!/usr/bin/env python3
"""Joseph and Joan Farrell Residence (100011803). Evidence: NPS not digitized. Substitute: 1978-84 tropical brutalism, bare concrete, five massive concrete cylinders bedrock-to-top, cantilevered floors exploding outward, geometric rooms (triangle/circle/hexagon), upside-down plan public top, pool terrace added 1984 (nomination snippets + AHL). No photos viewed; floor shapes approximate.
Local frame u at -77.3 deg from east. Sculpt origin = footprint ring
vertex-mean anchor. No arguments; writes candidate.gltf beside itself.
No generator, no photo textures."""
import math, sys
from pathlib import Path

REF = "100011803"; NAME = 'Joseph and Joan Farrell Residence'
GERS = "7d6f3227-b660-4cb7-9337-92195110e936"
FOOTPRINTS=[
 {'gersId': '7d6f3227-b660-4cb7-9337-92195110e936', 'version': 4, 'outline': [[-157.8144393, 21.2570321], [-157.8144511, 21.2570809], [-157.8145047, 21.2570697], [-157.8144557, 21.2568662], [-157.8143663, 21.2568849], [-157.8143792, 21.2569385], [-157.8142914, 21.2569569], [-157.8143066, 21.2570199], [-157.8143704, 21.2570065], [-157.8143796, 21.2570446], [-157.8144393, 21.2570321]]},
]
ANG = -77.3; EAVE = 14.5; TOTAL = 16.8
WALL = [0.54, 0.55, 0.54, 1]; ROOF = [0.43, 0.44, 0.43, 1]; ACCENT = [0.1, 0.17, 0.22, 1]; TEXTURE = "concrete"  # bare grey concrete, dark glazing
ANCHOR = (-157.81439443, 21.25699002)
WKB = "0103000000010000000b00000078c201e30fba63c0af850fdbcc4135401fd6c0fb0fba63c01eedc90dd0413540061e296c10ba63c0e34ae251cf4135404e71660510ba63c0a372b8fbc1413540dd2eea490fba63c013567435c34135405dd1f7640fba63c05395b6b8c6413540408dd6ac0eba63c046fb69edc741354058fdb6cc0eba63c0d3eb600ecc413540935a83520fba63c0035c902dcb413540f290ce650fba63c0089dc6accd41354078c201e30fba63c0af850fdbcc413540"
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import (UVSculptor, footprint_from_wkb, uv_transform,
                        ModelSpec, write_model, Builder, install_panelization, P)

install_panelization(Builder, [False, 2.6])  # plain concrete planes, no triangulated X panels
PTS = footprint_from_wkb(WKB, *ANCHOR)
T, _th = uv_transform(ANG)
a, b, c, d = (-11.1, 12.0, -9.2, 9.6)  # footprint bounds in UV frame (m)
S = ((a, c), (b, c)); N = ((b, d), (a, d)); E = ((b, c), (b, d)); W = ((a, d), (a, c))


def build():
    s = UVSculptor(PTS, T, _th)
    # Five massive cylinders, bedrock to top slab, all full-height and
    # large enough to read between the cantilevered floors.
    cyls = [(-7.2, -5.2), (6.4, -6.0), (-5.4, 5.6), (7.0, 5.2), (0.0, 0.2)]
    for (u, v) in cyls:
        s.cyl(u, v, 1.45, 0, TOTAL - 0.35, mat="roof", seg=20)  # grey concrete (roof mat carries the grey)
        s.cyl(u, v, 1.62, 0, 0.7, mat="roof", seg=20)  # bedrock footing ring
    # Geometric floor plates exploding outward in alternating directions,
    # kept inside the footprint bounds: hexagon, triangle-chamfered,
    # 12-gon (circular room), hexagon, broad top public floor.
    def ngon(cu, cv, ru, rv, n, rot=0.0):
        return [(cu + ru * math.cos(rot + 2 * math.pi * i / n),
                 cv + rv * math.sin(rot + 2 * math.pi * i / n)) for i in range(n)]
    floors = [
        (ngon(-1.5, -0.5, 8.2, 6.8, 6, 0.25), 3.1),
        ([(-9.5, -6.5), (8.5, -7.5), (10.5, 1.5), (2.0, 7.5), (-7.5, 6.0)], 6.1),
        (ngon(1.0, 0.5, 9.0, 7.6, 12, 0.13), 9.1),
        (ngon(-0.5, 0.8, 9.6, 7.9, 6, 0.0), 12.1),
        (ngon(0.3, 0.3, 10.2, 8.4, 8, 0.2), 15.1),  # upside-down plan: public top
    ]
    for pts, h in floors:
        s.prism(pts, h - 2.55, h, mat="roof")  # bare concrete masses
        cu = sum(p[0] for p in pts) / len(pts); cv = sum(p[1] for p in pts) / len(pts)
        slab = [(cu + (p[0] - cu) * 1.07, cv + (p[1] - cv) * 1.07) for p in pts]
        s.prism(slab, h, h + 0.34, mat="wall", cap="roof")  # cantilever slab, lighter concrete edge
    # Glazing varied by floor: sparse small openings low, broad dark
    # glazed bands on the top public floor; no uniform window rows.
    for i, (pts, h) in enumerate(floors):
        for j in range(len(pts)):
            p, q = pts[j], pts[(j + 1) % len(pts)]
            if i == 4:
                s.seg(p, q, h - 2.15, h - 0.45, mat="accent", off=0.06)
            elif (j + i) % 2 == 0:
                s.win((p, q), 0.5, 1.25, h - 2.05, h - 0.65)
    # 1984 pool terrace: deck projecting from the 12.1 m floor with an
    # inset pool surface and rails, not a floating token slab.
    s.box(4.5, 11.4, 1.5, 8.8, 11.55, 11.9, "roof")
    s.box(5.6, 10.6, 2.6, 7.7, 11.9, 12.02, "accent")  # pool water
    s.rail(((4.5, 8.8), (11.4, 8.8)), 11.9, 12.8, n=8)
    s.rail(((11.4, 1.5), (11.4, 8.8)), 11.9, 12.8, n=8)
    s.rail(((4.5, 1.5), (11.4, 1.5)), 11.9, 12.8, n=8)
    return s


SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 "Eave 14.5 m / total 16.8 m; see README.")

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate",
                      extras={"held": True, "heldReason": "pending independent judge; see README"}))
