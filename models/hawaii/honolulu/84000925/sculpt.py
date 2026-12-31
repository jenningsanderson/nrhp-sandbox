#!/usr/bin/env python3
"""Battery Hasebrouck (84000925). Battery Hasebrouck (1915): massive one-story concrete battery, earth berm toward ocean and over top, two gun-mount locations for four 12-inch mortars each; field survey concrete portion 470x100 ft. Photos viewed: four circular firing points in a rectangular mortar court, firing-unit/platform and firing-circuit detail. Modelled as documented structure form: low concrete platform/court, four circular mortar firing points, traverse/magazine blocks, ocean-side earth berm.
Local frame u at 0 deg from east. Sculpt origin = footprint ring
vertex-mean anchor. No arguments; writes candidate.gltf beside itself.
No generator, no photo textures."""
import math, sys
from pathlib import Path

REF = "84000925"; NAME = 'Battery Hasebrouck'
GERS = "667760dd-96c0-44d2-baaf-1fb129f45602"
FOOTPRINTS=[
 {'gersId': '667760dd-96c0-44d2-baaf-1fb129f45602', 'version': 1, 'outline': [[-157.9605431, 21.3249959], [-157.9605389, 21.3253217], [-157.9609502, 21.3253263], [-157.9609519, 21.3251011], [-157.9611669, 21.3250979], [-157.961166, 21.3253287], [-157.9614031, 21.3253314], [-157.9613979, 21.3250901], [-157.9615928, 21.3250941], [-157.9615943, 21.3253335], [-157.9617683, 21.3253336], [-157.961772, 21.3250506], [-157.9617379, 21.3249351], [-157.9616379, 21.3248365], [-157.9614619, 21.3248047], [-157.9610757, 21.3247914], [-157.9606773, 21.3248122], [-157.9605756, 21.3248937], [-157.9605431, 21.3249959]]},
]
ANG = 0; EAVE = 2.2; TOTAL = 5.0
WALL = [0.72, 0.7, 0.64, 1]; ROOF = [0.42, 0.48, 0.36, 1]
ACCENT = [0.28, 0.28, 0.26, 1]; TEXTURE = "ashlar"
ANCHOR = (-157.96122287222224, 21.325082138888888)
WKB = "01030000000100000013000000c01ce2c4bcbe63c087d569ee32533540254113bcbcbe63c0db2d6e4848533540b642a21ac0be63c058079b9548533540eef0321ec0be63c0c56460d339533540ed2f16e1c1be63c08f7fb09d39533540de0033dfc1be63c040f3debd48533540bd186fd0c3be63c0a55c2beb485335402e5e87c5c3be63c0ddc0d31a395335403682435ec5be63c0609fef5d39533540a4d06861c5be63c010cb660e495335408b5a50cec6be63c03a4a141049533540acc612d6c6be63c0918b2084365335405c7a8f8ec6be63c08fd25bf22e5335400363d8bcc5be63c00f0c207c28533540331bbf4bc4be63c04c169c66265335405f8fd321c1be63c0a5057987255335404e3052debdbe63c0815770e426533540bd6a0a09bdbe63c02b2dc83b2c533540c01ce2c4bcbe63c087d569ee32533540"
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
    # Stage 5 fix: four large firing points at photo scale, flat concrete
    # court (no fan triangulation), traverse/magazine blocks, berm profile.
    pts=[(-56.9,-3.5),(-53.4,-16.3),(-43.0,-27.2),(-24.8,-30.7),(15.3,-32.1),(56.6,-29.8),(67.1,-20.8),(70.5,-9.5),(70.9,26.5),(28.3,27.0),(28.1,2.1),(5.8,1.7),(5.9,27.3),(-18.7,27.6),(-18.2,0.9),(-38.4,1.3),(-38.5,27.8),(-56.6,27.8)]
    s.prism(pts,0,2.2,mat="wall")
    for _u in range(-56,64,10):                        # flat concrete court, tiled
        for _v in range(-30,20,10):
            s.box(_u,_u+10,_v,_v+10,2.2,2.42,"wall")
    # traverse / magazine blocks (north side), with magazine doors
    for u in (-47.0,-28.0,16.0,49.0):
        s.box(u-8.5,u+8.5,3.0,26.5,2.42,4.9,"wall")
        s.box(u-9.0,u+9.0,2.6,27.0,4.9,5.25,"roof")   # earth cover over magazines
        seg=((u-6.0,3.0),(u+6.0,3.0))
        s.win(seg,0.32,2.4,2.42,4.5,"door"); s.win(seg,0.68,2.4,2.42,4.5,"door")
    # four large circular firing points filling the court (Photo 1 scale)
    for u in (-40.0,-9.0,24.0,55.0):
        s.cyl(u,-14.0,11.4,2.42,3.05,mat="trim",seg=28)    # raised rim ring
        s.cyl(u,-14.0,10.6,3.05,3.32,mat="accent",seg=28)  # firing circle
        s.cyl(u,-14.0,6.2,3.32,3.52,mat="wall",seg=24)     # inner platform
        s.cyl(u,-14.0,1.5,3.52,4.6,mat="accent",seg=12)    # mortar mount
        for du,dv in ((-3.4,-3.4),(3.4,-3.4),(-3.4,3.4),(3.4,3.4)):
            s.box(u+du-0.8,u+du+0.8,-14.0+dv-0.8,-14.0+dv+0.8,3.52,4.25,"accent")
    # ocean-side earth berm with stepped profile + top cover
    s.box(-56.0,68.0,-31.5,-25.0,0,1.5,"roof")
    s.box(-56.0,68.0,-27.5,-21.5,1.5,3.1,"roof")
    s.box(-56.0,68.0,-25.0,-19.5,3.1,4.35,"roof")
    s.box(-56.5,69.0,25.8,27.6,2.42,3.6,"trim")
    s.box(-56.5,-55.0,-16.0,27.6,2.42,3.6,"trim")
    s.box(68.5,70.2,-16.0,26.5,2.42,3.6,"trim")
    for u in range(-50,66,10):                          # court access markers
        s.box(u-0.4,u+0.4,-18.6,-17.9,2.42,3.3,"accent")
    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 "Eave 2.2 m / total 5.0 m; see README.")

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate",
                      extras={"held": True, "heldReason": "pending independent judge; see README"}))
