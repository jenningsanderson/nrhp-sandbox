#!/usr/bin/env python3
"""Graystone Hotel (99000774), 119 Pioneer St., Detroit Lakes.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF. 1916 main hotel + early-1900s annex remodelled 1927, three stories over basement, beige/grey-pebble brick upper floors, off-white ashlar ground floor with Greek fretwork, flat roofs with parapet/stone coping, two slightly projecting front bays with shouldered gablets, 6/1 upper windows with stone sills/spandrel diamonds, annex 8 paired 1/1 windows per upper floor with gablets, storefronts, entry canopy + marquee, rear T-wing, elevator shaft and chimney. Photo: front facade/annex viewed.
MATCH: Chosen shared GERS score 115.0 point-in-footprint + name-sim 1.00 'Graystone Hotel', dist 0.0m, area 2463.6m2. DUPLICATE GERS with Holmes Block 01000748: footprint merges Block 6; Graystone modelled as north/west sub-polygon + rear wing box, Holmes as east/south. identity_held: subdivision inferred.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 0deg, bounds u[-47.9,24.4] v[4.2,29.6] (72.3x25.4m).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="99000774"; NAME='Graystone Hotel'; GERS="bad8e896-1d66-4980-a912-3f1765e28c35"
ANG=0; EAVE=11.0; TOTAL=11.9; W=72.3; D=25.4
U0,U1,V0,V1=-47.90,24.40,4.20,29.60
POLY=[(-47.5, 29.6), (-7.8, 29.3), (24.3, 8.5), (24.4, 5.9), (-6.0, 11.3), (-11.9, 11.4), (-12.1, 4.2), (-26.1, 4.6), (-25.9, 13.4), (-47.9, 14.0)]
WALL=[0.76, 0.68, 0.55, 1]; ROOF=[0.28, 0.27, 0.27, 1]; ACCENT=[0.88, 0.84, 0.74, 1]; TEXTURE="brick"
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

    # STAGE1 massing: north/west sub-polygon + rear T-wing, flat parapet roofs
    s.prism(POLY,0,EAVE,mat='wall',cap='roof')
    s.walls(-26.1,-12.1,-8.0,4.6,0,10.2); s.box(-26.4,-11.8,-8.3,4.9,10.2,10.7,mat='roof')
    # STAGE2 openings: north front upper rhythm, diagonal annex paired windows, storefronts
    NF=((-47.5,29.6),(-7.8,29.3)); DF=((-7.8,29.3),(24.3,8.5)); WF=((-47.9,14.0),(-47.5,29.6))
    for i in range(13):
        t=(i+0.5)/13; s.win(NF,t,1.3,4.9,7.3); s.win(NF,t,1.3,8.2,10.5)
    for i in range(5): s.win(NF,(i+0.5)/5,4.2,0.3,3.9)
    for i in range(8):
        t=(i+0.5)/8; s.win(DF,t,1.2,4.9,7.3); s.win(DF,t,1.2,8.2,10.5)
    for i in range(4): s.win(DF,(i+0.5)/4,3.6,0.3,3.9)
    for t in (0.3,0.55,0.8): s.win(WF,t,1.3,5.0,7.4); s.win(WF,t,1.3,8.3,10.5)
    # STAGE3 refinement: gablets, cornice band, canopy+marquee, elevator shaft, chimney
    s.box(-47.7,-7.6,29.25,29.85,10.65,11.35,mat='trim')
    for cx in (-38.0,-18.0):
        s.box(cx-2.2,cx+2.2,29.3,30.0,0,11.0,mat='wall')
        s.pyramid(cx,29.65,2.4,0.55,11.0,12.3,mat='trim')
    s.box(-30.5,-24.5,29.6,31.6,3.9,4.15,mat='accent')
    s.box(-30.2,-24.8,30.4,30.75,5.2,7.4,mat='accent')
    s.box(-14.5,-11.5,-2.0,1.5,10.2,13.0,mat='wall')
    s.chimney(-24.5,-6.5,10.2,12.6,0.9)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 11.0m/total 11.9m from nomination form, story count and photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
