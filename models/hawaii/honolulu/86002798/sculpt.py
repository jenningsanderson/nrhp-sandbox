#!/usr/bin/env python3
"""Mendonca, J. P., House (86002798). Evidence: Two-story reinforced-concrete Spanish Mission Revival H-plan mansion, blue tile hip roof with overhanging eaves/carved exposed rafters, stucco walls, round-arched openings and 5-bay arcaded front/rear lanai with Tuscan columns, second-story balconies with wrought-iron railings, turret (spiral stair) at Diamond Head wing intersection with band/cartouches and long 40-light round-arch window, exterior chimney, five 26-light clerestory windows. Photos 1-3 viewed (front elevations looking NE/N; interior fireplace). Section 7 OCR truncates mid-description; photo+text used.
Local frame u at 10 deg from east. Sculpt origin = footprint ring
vertex-mean anchor. No arguments; writes candidate.gltf beside itself.
No generator, no photo textures."""
import math, sys
from pathlib import Path

REF = "86002798"; NAME = "Mendonca, J. P., House"
GERS = "b562028d-57d5-46ac-8d24-8a550da6241c"
FOOTPRINTS=[
 {'gersId': 'b562028d-57d5-46ac-8d24-8a550da6241c', 'version': 1, 'outline': [[-157.8252687, 21.3086533], [-157.8253739, 21.3086362], [-157.8253561, 21.3085414], [-157.8253929, 21.3085354], [-157.8254011, 21.3085792], [-157.8254799, 21.3085664], [-157.825496, 21.3086524], [-157.8256388, 21.3086292], [-157.8256101, 21.3084765], [-157.8254574, 21.3085014], [-157.8254394, 21.3084057], [-157.8253223, 21.3084248], [-157.82532, 21.3084123], [-157.8252495, 21.3084237], [-157.8252528, 21.3084413], [-157.8251784, 21.3084534], [-157.8251915, 21.3085229], [-157.8252427, 21.3085146], [-157.8252687, 21.3086533]]},
]
ANG = 10; EAVE = 6.7; TOTAL = 13.4
WALL = [0.9, 0.85, 0.74, 1]; ROOF = [0.42, 0.52, 0.62, 1]  # desaturated blue tile
ACCENT = [0.18, 0.2, 0.22, 1]; TEXTURE = "stucco"
ANCHOR = (-157.8253706388889, 21.30852056111111)
WKB = "01030000000100000013000000339de79968ba63c06f4d15e7034f35401a6f867669ba63c0995c31c8024f3540bb21325169ba63c04976b691fc4e354038fb5e9e69ba63c085a80c2dfc4e3540a35291af69ba63c0d139e40bff4e35402cc0d2546aba63c0fba42435fe4e3540525f96766aba63c0f8d4fbd7034f3540e1890fa26bba63c03497c052024f3540ea57df656bba63c0a515df50f84e3540b827a3256aba63c02dc59ff2f94e35408e7ae3ff69ba63c066660badf34e35401be54f0a69ba63c07d467dedf44e354083177d0569ba63c0242fc61bf44e35404bb1a37168ba63c0b2cf08dbf44e3540d65d8f7868ba63c0583c5002f64e3540b32b88dc67ba63c00b5751cdf64e3540fd2d01f867ba63c02c91555bfb4e354068f8606368ba63c0a95615d0fa4e3540339de79968ba63c06f4d15e7034f3540"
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
    # Massing: stepped H-plan blocks inside OSM outline, turret at E wing junction
    s.walls(-25.3,-10.3,-0.5,16.7,0,EAVE)      # west wing block
    s.walls(-10.3,3.1,-11.3,7.0,0,EAVE)        # central block
    s.walls(1.9,13.0,-3.0,12.6,0,EAVE)         # NE block
    s.walls(3.1,18.3,-12.7,-3.0,0,EAVE)        # SE (Diamond Head) wing
    # Deep overhanging tile hips (Photos 1-2).
    s.roof_hip(-25.3,-10.3,-0.5,16.7,EAVE,10.5,inset=3.2,over=0.95)
    s.roof_hip(-10.3,3.1,-11.3,7.0,EAVE,11.0,inset=3.6,over=0.95)
    s.roof_hip(1.9,13.0,-3.0,12.6,EAVE,10.5,inset=3.0,over=0.95)
    s.roof_hip(3.1,18.3,-12.7,-3.0,EAVE,10.3,inset=2.8,over=0.95)
    # Full round turret tower rising clear of the wing roof (Photo 2).
    s.cyl(14.6,-2.1,3.0,0,11.6,mat="wall",seg=20)
    s.cone(14.6,-2.1,3.5,11.6,TOTAL,mat="roof",seg=20)
    # Two tall white chimney stacks with gabled tile caps (Photos 1-2):
    # living-room fireplace stack, Ewa side of central block; exterior
    # chimney on the Diamond Head wing. (Small west-block chimney removed.)
    for (cu,cv,top) in ((-9.6,1.5,12.8),(17.4,-11.9,12.4)):  # 2nd stack on Diamond Head wing face, not buried in its roof
        s.box(cu-0.65,cu+0.65,cv-0.65,cv+0.65,0,top,"wall")
        s.roof_gable(cu-0.85,cu+0.85,cv-0.85,cv+0.85,top,top+0.75,axis="v",over=0.08)
    # Openings: 5-bay arcaded front lanai (south centre), arched wing windows, turret window
    front=((-9.2,-11.3),(3.1,-11.3))
    for t in (0.12,0.31,0.5,0.69,0.88): s.win(front,t,1.7,0.25,3.9,"arch")
    for t in (0.12,0.31,0.5,0.69,0.88): s.win(front,t,1.25,4.55,6.25,"arch")  # balcony doors above
    for seg in (((-25.3,16.7),(-25.3,-0.5)),((18.3,-3.0),(18.3,-12.7)),
                ((3.1,-12.7),(18.3,-12.7)),((-25.3,-0.5),(-10.3,-0.5))):
        for t in (0.25,0.5,0.75):  # tall narrow round-arch wing windows
            s.win(seg,t,0.85,0.7,3.7,"arch"); s.win(seg,t,0.8,4.15,6.35,"arch")
    # Long 40-light round-arch turret window terminating at the band.
    s.win(((12.4,-4.3),(16.8,-4.3)),0.5,0.85,2.0,8.9,"arch")  # long turret window on its front face
    # Rear 5-bay arcaded lanai + open balcony above (text), five clerestory
    # windows over it on the central block's rear face.
    rear=((3.1,7.0),(-10.3,7.0))
    for t in (0.12,0.31,0.5,0.69,0.88):
        s.win(rear,t,1.6,0.25,3.9,"arch")
    for t in (0.14,0.32,0.5,0.68,0.86):
        s.win(rear,t,0.65,4.7,6.4,"arch")  # five 26-light clerestory windows
    # Materials/refinement: arcade columns, balcony rail, turret band, eave brackets
    for u in (-8.2,-5.7,-3.2,-0.7,1.8): s.column(u,-12.15,0,4.15,r=0.17,mat="trim")
    s.box(-9.2,3.1,-12.45,-11.3,4.15,4.45,"trim")          # arcade entablature / balcony slab
    s.rail(((-9.2,-12.4),(3.1,-12.4)),4.45,5.35,n=15)      # wrought-iron balcony rail
    for u in (-8.2,-5.7,-3.2,-0.7,1.8): s.column(u,7.85,0,4.15,r=0.17,mat="trim")
    s.box(-9.2,3.1,7.0,8.15,4.15,4.45,"trim")              # rear arcade entablature
    s.rail(((-9.2,8.1),(3.1,8.1)),4.45,5.35,n=15)         # rear balcony rail
    for u in (-7.5,-4.5,-1.5,1.5): s.column(u,-12.15,4.45,EAVE,r=0.13,mat="trim")  # Ionic inset balcony
    s.cyl(14.6,-2.1,3.14,8.9,9.3,mat="trim",seg=20)       # turret band
    for (cu,cv) in ((13.2,-4.55),(14.6,-5.25),(16.0,-4.55)):  # cartouched insets in band
        s.box(cu-0.28,cu+0.28,cv-0.28,cv+0.28,8.3,8.9,"trim")
    s.brackets(((-25.3,-0.5),(-10.3,-0.5)),EAVE-0.05,n=9)
    s.brackets(((3.1,-12.7),(18.3,-12.7)),EAVE-0.05,n=9)
    s.band(-10.3,3.1,-11.3,7.0,0,0.55,mat="accent",off=0.07)
    return s


SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 "Eave 6.7 m / total 13.4 m (stage-6 fix, turret cap); see README.")

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate",
                      extras={"held": True, "heldReason": "stage-6 fix, re-judge pending; see README"}))
