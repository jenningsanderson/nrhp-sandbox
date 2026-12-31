#!/usr/bin/env python3
"""Magma Hotel (94000981), 100--130 Main St., Superior.
Evidence read/viewed: Magma Hotel complex, Section 7 + photos: 1912 two-story concrete + 1916 two-story adobe (stuccoed, segmented curvilinear parapet with Spanish tile eaves, six upper windows across front, storefronts below) + 1923 three-story faced-brick addition with 'MAGMA HOTEL' in colored brick, courtyard entry, flat roll roofs. Matched footprint is one portion of the complex; modelled as brick three-story section adjoining stucco two-story section with parapets, storefronts and sign band.
MATCH: chosen GERS score 90.0 dist 0.0m area 294m2 margin 54.4 over next candidate; awaiting judge; complex/partial - point-in-footprint portion only, adjoining hotel sections are neighbouring footprints.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at -79.5deg, modelled extent 23.6x12.5m, front -v.
Openings are placed on modelled sub-rectangle walls, never on a bounding box.
Stage 5 fix (az4-3): dark glass accent, six upper windows on stucco section, stepped curvilinear parapet with tile eaves, regular storefronts/entries, MAGMA HOTEL band with letter strokes, dense side/rear windows; complex/partial retained. Awaiting re-judge; held flags in README retained where identity/footprint remain in doubt.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="94000981"; NAME="Magma Hotel"; GERS="90c26a05-9698-4d36-bf27-727adbc939bf"
ANG=-79.47; EAVE=7.0; TOTAL=9.6; W=23.6; D=12.5
WALL=[0.62, 0.36, 0.3, 1]; ROOF=[0.4, 0.38, 0.36, 1]; ACCENT=[0.15, 0.18, 0.20, 1]; TEXTURE="brick"
ANCHOR=(-111.0964714,33.2939379)
FOOTPRINTS=[
 {'gersId': '90c26a05-9698-4d36-bf27-727adbc939bf', 'version': 1, 'outline': [[-111.0965092, 33.2938622], [-111.0965046, 33.2938416], [-111.096373, 33.293862], [-111.0964194, 33.2940721], [-111.096551, 33.2940518], [-111.0965092, 33.2938622]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000006000000d770ec342dc65bc0eb43cd469da54040783aa1212dc65bc0271aff999ca54040eacda8f92ac65bc0c1c41f459da54040cc6c46bc2bc65bc041159227a4a540405ad93ee42dc65bc03b2a487da3a54040d770ec342dc65bc0eb43cd469da54040",-111.0964714,33.2939379)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 5 fix: dark glass accent (openings were cream-on-tan), six upper
    # windows on the stucco section, curvilinear stepped parapet, storefront
    # rhythm and MAGMA HOTEL band legible. Complex/partial flag retained.
    s.walls(-13.7,-2.0,-5.0,7.5,0,9.3)  # 1923 three-story faced-brick section
    s.box(-13.7,-2.0,-5.0,7.5,9.3,9.6,mat='roof')
    s.walls(-2.0,9.9,-5.0,7.5,0,EAVE,mat='trim')  # stucco two-story section
    s.box(-2.0,9.9,-5.0,7.5,EAVE,7.3,mat='roof')
    # segmented curvilinear parapet: stepped heights across stucco front
    for u0,u1,h in ((-2.0,1.0,7.75),(1.0,3.6,8.15),(3.6,6.2,7.9),(6.2,9.9,7.6)):
        s.box(u0,u1,-5.25,-4.8,7.0,h,mat='trim')
        s.roof_shed_v(u0,u1,-5.75,-4.95,h+0.12,h-0.18,over=0.04)  # Spanish tile eave
    s.box(-13.4,-2.3,-5.32,-4.92,8.6,9.3,mat='trim')  # MAGMA HOTEL coloured-brick band
    for u in range(-13,-2): s.box(u-0.26,u+0.26,-5.48,-5.3,8.8,9.12,mat='accent')  # letter strokes
    # six upper windows across stucco front; brick section 4 per floor
    for t in (0.1,0.26,0.42,0.58,0.74,0.9): s.win(((-2.0,-5.0),(9.9,-5.0)),t,1.1,4.3,6.35)
    for t in (0.14,0.38,0.62,0.86):
        s.win(((-13.7,-5.0),(-2.0,-5.0)),t,1.15,3.95,5.95)
        s.win(((-13.7,-5.0),(-2.0,-5.0)),t,1.15,6.75,8.45)
    # storefronts below, regular rhythm, entries between
    for seg in (((-13.7,-5.0),(-2.0,-5.0)),((-2.0,-5.0),(9.9,-5.0))):
        for t in (0.18,0.82): s.win(seg,t,2.7,0.45,3.15)
        s.win(seg,0.5,1.35,0.12,3.05,'door')
    s.roof_shed_v(-2.0,9.9,-6.7,-5.0,3.4,3.1,over=0.1)  # storefront awning
    s.roof_shed_v(-13.7,-2.0,-6.4,-5.0,3.4,3.15,over=0.1)
    # dense side/rear windows on modelled walls
    for t in (0.16,0.38,0.62,0.86):
        s.win(((-13.7,7.5),(-2.0,7.5)),t,1.1,6.75,8.45)
        s.win(((-2.0,7.5),(9.9,7.5)),t,1.1,4.3,6.35)
    for t in (0.22,0.5,0.78):
        s.win(((-13.7,7.5),(-13.7,-5.0)),t,1.1,6.75,8.45)
        s.win(((9.9,-5.0),(9.9,7.5)),t,1.1,4.3,6.35)
        s.win(((9.9,-5.0),(9.9,7.5)),t,1.6,0.6,3.0)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.0m/total 9.6m from nomination form, photo proportion and Overture height None.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
