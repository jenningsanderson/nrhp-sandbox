#!/usr/bin/env python3
"""Battery Selfridge (84000975). Battery Selfridge (1915): massive two-story concrete battery with earth berm toward ocean, two 34-ft-diameter gun platforms; field survey concrete portion 500x90 ft. Photos viewed: salvo points on top platform and gun court with semicircular stepped pit, parapet and magazine openings. Modelled as documented structure form: long concrete platform, two circular gun platforms, parapet, magazine entrances, ocean-side berm.
Local frame u at 90 deg from east. Sculpt origin = footprint ring
vertex-mean anchor. No arguments; writes candidate.gltf beside itself.
No generator, no photo textures."""
import math, sys
from pathlib import Path

REF = "84000975"; NAME = 'Battery Selfridge'
GERS = "801feb90-8a7f-43f9-aef6-332a396721e3"
FOOTPRINTS=[
 {'gersId': '801feb90-8a7f-43f9-aef6-332a396721e3', 'version': 1, 'outline': [[-157.9526515, 21.3190675], [-157.9524529, 21.3190688], [-157.9524526, 21.3190293], [-157.9524189, 21.3190295], [-157.9523726, 21.3190298], [-157.9523728, 21.3190671], [-157.9521569, 21.3190684], [-157.9521588, 21.3193346], [-157.9521589, 21.3193473], [-157.952116, 21.3193475], [-157.9521212, 21.3201025], [-157.9523598, 21.3201011], [-157.9523599, 21.3201219], [-157.9524632, 21.3201212], [-157.952463, 21.3200987], [-157.952694, 21.3200973], [-157.9526891, 21.3193614], [-157.952689, 21.319352], [-157.9526535, 21.3193522], [-157.9526534, 21.3193361], [-157.952653, 21.3192749], [-157.9526223, 21.3192751], [-157.9526228, 21.3193522], [-157.9525981, 21.3193524], [-157.9525975, 21.3192652], [-157.952653, 21.3192648], [-157.9526518, 21.319102], [-157.9526515, 21.3190675]]},
]
ANG = 90; EAVE = 3.0; TOTAL = 5.2
WALL = [0.72, 0.7, 0.64, 1]; ROOF = [0.42, 0.48, 0.36, 1]
ACCENT = [0.28, 0.28, 0.26, 1]; TEXTURE = "ashlar"
ANCHOR = (-157.95247616666668, 21.319419288888888)
WKB = "0103000000010000001c000000889fff1e7cbe63c06bb75d68ae5135405f0f817e7abe63c0892c2d7eae513540afffdf7d7abe63c03df779e7ab513540f47233377abe63c090f5d4eaab51354068531ad679be63c00d73ddefab51354033b385d679be63c0c5baa761ae5135402545bf1178be63c0e22f7777ae5135402853bb1578be63c0337b8fe9bf5135400d03f11578be63c0df90a1bec0513540f23ff9bb77be63c0328ffcc1c051354081fae0c677be63c02bdec83cf2513540ce6042bb79be63c0e3e94b25f2513540b31078bb79be63c0bf3b4382f351354098d41a947abe63c09bc18476f3513540cd74af937abe63c0fbfd07fdf15135400ea320787cbe63c0b4098be5f15135402ef8d96d7cbe63c0d29a30abc15135404948a46d7cbe63c085e97b0dc1513540705d31237cbe63c0d9e7d610c15135408badfb227cbe63c0a4eeb902c0513540f6ed24227cbe63c005eff5ffbb51354017fec2e17bbe63c058ed5003bc513540916dcfe27bbe63c0d9e7d610c15135406ab702af7bbe63c02ce63114c15135400b98c0ad7bbe63c03bc0385dbb513540f6ed24227cbe63c094c38256bb51354038afa01f7cbe63c094162eabb0513540889fff1e7cbe63c06bb75d68ae513540"
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import (UVSculptor, footprint_from_wkb, uv_transform,
                        ModelSpec, write_model, Builder, install_panelization)

install_panelization(Builder, [True, 2.6])
PTS = footprint_from_wkb(WKB, *ANCHOR)
T, _th = uv_transform(ANG)


def build():
    s = UVSculptor(PTS, T, _th)
    # stage 1 massing
    pts=[(-38.9,18.2),(-38.7,-2.4),(-43.1,-2.4),(-43.1,-10.7),(-38.9,-10.7),(-38.8,-33.1),(-8.0,-32.9),(-7.9,-37.4),(75.5,-36.8),(75.4,-12.1),(77.7,-12.1),(77.6,-1.3),(74.9,22.6),(-6.4,22.1),(-7.4,18.4),(-16.0,18.3),(-15.2,15.2),(-7.4,15.2),(-7.4,12.6),(-17.0,12.6),(-17.1,18.3),(-35.1,18.2)]
    s.prism(pts,0,EAVE,mat="wall",cap="wall")
    # Segmented concrete deck over the gun court (breaks cap triangulation).
    for i in range(8):
        a=-6.0+10.0*i; s.box(a,a+10.0,-27.0,-12.0,EAVE,3.18,"wall")
    # Ocean-side earth berm as three planted steps, not one slab.
    s.box(-6.0,74.0,-36.5,-30.0,0,1.4,"roof")
    s.box(-6.0,74.0,-34.0,-28.5,0,2.6,"roof")
    s.box(-6.0,74.0,-32.0,-27.0,0,3.7,"roof")
    s.box(-36.0,-10.0,12.0,21.5,3.0,4.4,"wall")
    # stage 2 openings/features
    for u in (12.0,56.0):  # two 34-ft (10.4 m) gun platforms, stepped
        s.cyl(u,-19.5,5.2,3.18,3.55,mat="trim",seg=28)
        s.cyl(u,-19.5,4.3,3.55,3.9,mat="wall",seg=28)
        s.cyl(u,-19.5,3.2,3.9,4.2,mat="trim",seg=24)
        s.cyl(u,-19.5,1.1,4.2,5.0,mat="accent",seg=16)  # pedestal
    for u in (-28.0,-2.0,24.0,48.0,68.0):  # magazine entrances in parapet wall
        seg=((u,-12.5),(u+8.0,-12.5)); s.win(seg,0.5,2.4,0.4,2.7,"door")
        s.box(u+2.6,u+5.4,-12.75,-12.3,2.75,3.05,"trim")  # lintel
    # Semicircular stepped gun-court pit between the platforms (photo 2):
    # concentric descending rings read as the stepped pit from above.
    s.cyl(34.0,-19.5,7.2,3.18,3.42,mat="accent",seg=28)
    s.cyl(34.0,-19.5,5.6,3.42,3.66,mat="trim",seg=28)
    s.cyl(34.0,-19.5,4.0,3.66,3.9,mat="wall",seg=24)
    s.cyl(34.0,-19.5,2.4,3.9,4.12,mat="accent",seg=20)
    # stage 3 materials/refinement
    s.box(-7.0,75.0,-13.2,-11.8,3.0,4.15,"trim")
    s.box(73.8,75.2,-36.0,20.0,3.0,4.15,"trim")
    for u in range(-4,74,8):
        s.box(u-0.35,u+0.35,-27.4,-26.7,3.4,4.3,"accent")
    return s


SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 "Eave 3.0 m / total 5.2 m; see README.")

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate",
                      extras={"held": True, "heldReason": "stage-5 fix, re-judge pending; see README"}))
