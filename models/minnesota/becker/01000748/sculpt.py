#!/usr/bin/env python3
"""Holmes Block (01000748), 710-718 Washington Ave., Detroit Lakes.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF. 1892 two-story Holmes Building + 1900 Teague Addition, red-brick east/north fronts, cream-brick rear/south, raised-brick cornice with corbeling, brick pilasters, large 2nd-story windows (now halved with wood panels above), stone lintels/sills, chamfered NE corner with arched 'Holmes Block' tablet, east storefronts with flat awning, north medium windows + sloped awnings, Teague 25ft east front/135ft south side with stone name/date band, south 1/1 windows/storefronts. East front total 105ft, south 135ft match footprint edges. Photo viewed.
MATCH: Chosen shared GERS score 90.0 point-in-footprint, dist 0.0m, area 2463.6m2. DUPLICATE GERS with Graystone Hotel 99000774: footprint merges whole Block 6; Holmes modelled as east/south sub-polygon (east 32m, south 43m edges match documented 105/135ft), Graystone as north/west sub-polygon. identity_held: subdivision line inferred.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 0deg, bounds u[-6.3,41.2] v[-37.6,11.3] (47.5x48.9m).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="01000748"; NAME='Holmes Block'; GERS="bad8e896-1d66-4980-a912-3f1765e28c35"
ANG=0; EAVE=8.0; TOTAL=8.7; W=47.5; D=48.9
U0,U1,V0,V1=-6.30,41.20,-37.60,11.30
POLY=[(24.3, 8.5), (28.1, 5.8), (41.2, -5.2), (40.4, -37.6), (-2.7, -35.9), (-2.5, -27.0), (18.8, -27.6), (19.5, -2.7), (-6.3, -2.0), (-6.0, 11.3)]
WALL=[0.52, 0.28, 0.22, 1]; ROOF=[0.3, 0.28, 0.28, 1]; ACCENT=[0.82, 0.76, 0.64, 1]; TEXTURE="brick"
ANCHOR=(-95.84593242,46.81904193)
FOOTPRINTS=[{'gersId': 'bad8e896-1d66-4980-a912-3f1765e28c35', 'version': 3, 'outline': [[-95.8460345, 46.8193068], [-95.8465561, 46.81931], [-95.8465618, 46.819169], [-95.8462722, 46.8191635], [-95.8462754, 46.8190834], [-95.8460913, 46.8190799], [-95.8460886, 46.8191454], [-95.8460108, 46.8191439], [-95.8460157, 46.8190239], [-95.845676, 46.8190173], [-95.8456853, 46.818792], [-95.8459648, 46.8187974], [-95.8459682, 46.818717], [-95.845402, 46.8187019], [-95.8453914, 46.818995], [-95.8455634, 46.8190944], [-95.8456127, 46.8190955], [-95.8456134, 46.8191184], [-95.8460345, 46.8193068]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000130000006a32e36d25f657c0f9b1930bdf684740adeea2f92df657c094a46b26df684740bf428b112ef657c0d272a087da684740e5a0df5229f657c0d8497d59da684740329a4b6029f657c026d98fb9d768474087bb1f5c26f657c0cda7339cd76847402ea1cc5026f657c09cd5a7c1d968474005847b0a25f657c0e49b12b5d9684740c3d9081f25f657c0399270c6d5684740c6c03a8e1ff657c0da2d138fd56847404f8d3cb51ff657c0fc1c1f2dce6847404d648b4924f657c061866b5ace6847402f1dce5724f657c0f1d6f9b7cb684740467efd101bf657c027d64e39cb68474075d487e41af657c0344b02d4d4684740746cf3b51df657c01a2bd615d868474044e5ba841ef657c08066101fd8684740cd83aa871ef657c0a3c629dfd86847406a32e36d25f657c0f9b1930bdf684740",-95.84593242,46.81904193)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)

    # STAGE1 massing: east/south sub-polygon of shared Block 6 footprint, flat parapet
    s.prism(POLY,0,EAVE,mat='wall',cap='roof')
    # STAGE2 openings: east front upper rhythm + storefronts, north front, south side
    EF=((40.4,-37.6),(41.2,-5.2)); NF=((-6.0,11.3),(28.1,5.8)); SF=((-2.7,-35.9),(40.4,-37.6))
    for i in range(11): s.win(EF,(i+0.5)/11,1.5,4.7,7.3)
    for i in range(6): s.win(EF,(i+0.5)/6,3.4,0.3,3.7)
    for i in range(6): s.win(NF,(i+0.5)/6,1.5,4.7,7.3)
    for i in range(4): s.win(NF,0.18+0.2*i,1.6,0.8,3.4)
    for i in range(8): s.win(SF,(i+0.5)/8,1.4,4.7,7.2)
    for i in range(5): s.win(SF,(i+0.5)/5,2.6,0.4,3.6)
    # STAGE3 refinement: cornice, east flat awning, chamfer tablet, Teague stone band
    s.box(40.55,41.35,-37.8,-4.9,7.55,8.45,mat='trim')
    s.box(-6.2,8.0,10.4,11.4,7.55,8.45,mat='trim')
    s.box(41.2,42.5,-37.6,-5.2,3.85,4.05,mat='accent')
    s.win(((28.1,5.8),(41.2,-5.2)),0.5,2.0,5.6,7.5,'arch')
    s.box(40.7,41.3,-14.5,-11.5,7.0,7.55,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.0m/total 8.7m from nomination form, story count and photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
