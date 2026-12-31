#!/usr/bin/env python3
"""Jewell, Bradbury, House (86002792), Ferncroft Rd., Sandwich.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (text+photos).
1802-3 1.5-story wood-frame house about 30x40ft, white clapboard front/ends, shingled rear, tall square brick center chimney, asphalt gable roof; 5-bay south front, 9/6 windows, central door 4-light transom; east gable wing (orig shed) wood-shingled, brick chimney, irregular fenestration, shed porch at west door; barn west not modelled. Photo 1 viewed (SW).
MATCH: Chosen 136708d1 score30 polygon-overlap1.00 dist179m from parcel point, 162.1m2, 19.0x8.7m E-W rectangle = house+ east wing inside NR polygon; assumptive identity_held (point is parcel-scale, no name/address in footprint). SE cluster candidates rejected: outside house/wing form, small sheds/other farm buildings.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at -7.8deg, v depth/rear as noted in build.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="86002792"; NAME="Jewell, Bradbury, House"; GERS="136708d1-381b-4165-86f6-b8fce8c15501"
ANG=-7.8; EAVE=4.6; TOTAL=7.4
WALL=[0.94, 0.93, 0.9, 1]; ROOF=[0.52, 0.47, 0.40, 1]  # stage6 weathered wood-shingle/asphalt (was near-black 0.35)
ACCENT=[0.25, 0.3, 0.28, 1]; TEXTURE="clapboard"
ANCHOR=(-71.3610279,43.9119853)
FOOTPRINTS=[
 {'gersId': '136708d1-381b-4165-86f6-b8fce8c15501', 'version': 1, 'outline': [[-71.3611432, 43.9119456], [-71.3609086, 43.9119223], [-71.3608935, 43.9120007], [-71.3610458, 43.9120158], [-71.361047, 43.9120096], [-71.3611294, 43.9120178], [-71.3611432, 43.9119456]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000070000000f4b5ef81cd751c095dd27a2baf445401776622019d751c01e7fb3deb9f44540b2f50ce118d751c0ed365e70bcf44540ecd6d75f1bd751c0b73709efbcf445406954e0641bd751c0abd106bbbcf44540f1a77cbe1cd751c0582fd0ffbcf445400f4b5ef81cd751c095dd27a2baf44540",-71.3610279,43.9119853)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1 massing / Stage 2 openings / Stage 3 refinement (final script folds all)
    s.walls(-8.6,1.5,-5.6,2.6,0,4.6); s.roof_gable(-8.6,1.5,-5.6,2.6,4.6,7.4,axis='u',over=0.3)
    # Stage-5: east wing is wood-shingled (muted roof material), distinct
    # from the white clapboard front/ends of the main house
    s.walls(1.5,10.4,-5.6,3.1,0,3.4,mat='roof'); s.roof_gable(1.5,10.4,-5.6,3.1,3.4,5.6,axis='u',over=0.3)
    # shingled rear elevations of both main house and wing
    s.seg((-8.6,2.64),(1.5,2.64),0,4.6,mat='roof')
    s.seg((1.5,3.14),(10.4,3.14),0,3.4,mat='roof')
    s.seg((10.44,-5.6),(10.44,3.1),0,3.4,mat='roof')  # shingled wing end
    # stage6 shingle coursing shadow-lines on wing/rear (differentiates
    # shingled walls from smooth roof plane at the lighter weathered tone)
    for h in (0.55,1.0,1.45,1.9,2.35,2.8,3.25):
        s.seg((1.5,-5.6),(10.4,-5.6),h,h+0.07,mat='accent',off=0.03)
        s.seg((1.5,3.14),(10.4,3.14),h,h+0.07,mat='accent',off=0.03)
        s.seg((10.44,-5.6),(10.44,3.1),h,h+0.07,mat='accent',off=0.03)
    for h in (0.55,1.0,1.45,1.9,2.35,2.8,3.25,3.7,4.15):
        s.seg((-8.6,2.64),(1.5,2.64),h,h+0.07,mat='accent',off=0.03)  # shingled main rear
    s.band(-8.6,10.4,-5.6,3.1,0,0.5,mat='accent',off=0.05)
    # Openings/features
    F=((-8.6,-5.6),(1.5,-5.6))
    for t in (0.12,0.32,0.68,0.88): s.win(F,t,0.85,1.1,2.9)
    s.win(F,0.5,1.05,0.25,2.7,'door')
    W=((-8.6,2.6),(-8.6,-5.6))
    for t in (0.25,0.75): s.win(W,t,0.8,1.1,2.9); s.win(W,t,0.7,3.6,5.2)
    FW=((1.5,-5.6),(10.4,-5.6))
    for t in (0.15,0.42,0.58,0.85): s.win(FW,t,0.8,1.0,2.6)
    s.win(FW,0.72,0.95,0.2,2.5,'door')
    Bk=((10.4,3.1),(-8.6,3.1))
    for t in (0.2,0.45,0.7,0.9): s.win(Bk,t,0.8,1.1,2.8)
    # Materials/refinement
    s.chimney(-3.5,-1.5,5.5,8.6,w=1.1,mat='accent'); s.chimney(3.2,-3.4,4.2,6.6,w=0.8,mat='accent')
    # shed porch at the wing west door: sloped roof, deck, posts, rail
    s.roof_shed_v(1.7,4.1,-6.6,-5.55,2.45,2.9,over=0.2)
    s.box(1.7,4.1,-6.55,-5.6,0,0.2,mat='trim')
    s.column(1.9,-6.35,0.2,2.5,0.09); s.column(3.9,-6.35,0.2,2.5,0.09)
    s.rail(((1.85,-6.4),(3.95,-6.4)),0.2,1.0,n=6)
    s.steps(F,0.5,w=1.8,top=0.35,n=2)
    for u in (-7.4,-5.4,-1.6,0.4):
        s.box(u-0.62,u-0.48,-5.72,-5.6,1.1,2.9,mat='accent'); s.box(u+0.48,u+0.62,-5.72,-5.6,1.1,2.9,mat='accent')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.6m/ridge 7.4m from 1.5-story form + Photo 1 proportion; wing lower.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
