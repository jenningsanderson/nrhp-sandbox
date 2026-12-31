#!/usr/bin/env python3
"""Martin Hotel (94 W. Railroad St., Winnemucca).
Evidence: Martin Hotel (1880s dwelling, hotel 1913, rebuilt 1920), 94 W Railroad St, Winnemucca. Evidence: NPS Text Section 7 + Photos pp.1-3 viewed. Stucco vernacular commercial, complex plan: single-story front-gabled front section with bay along southeast half, cross-gable two-story hotel section behind (1908-12), single-story rear bunkroom extension, full-width front porch on six square posts over sidewalk with balustrade balcony above, stone foundation, composition shingle roofs, chimney. Separate neighbouring bar building NOT modelled.
MATCH: Chosen 5b86fbe4 named 'Martin Hotel' (359 m2, 13.1 m, score 51.9, margin 20.9); rejected e31f3749 named Mineshaft Bar. Footprint extents 31.5x17.6 m in frame; model volumes within extents, flagged complex-plan approximation. Anchor unverified.
Frame u at -22 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="03001067"; NAME="Martin Hotel"; GERS="5b86fbe4-b66b-4416-bd42-27447b63c8fe"
ANG=-22; EAVE=3.6; TOTAL=8.6
WALL=[0.92, 0.9, 0.85, 1]; ROOF=[0.3, 0.28, 0.26, 1]; ACCENT=[0.24, 0.22, 0.2, 1]; TEXTURE="stucco"
ANCHOR=(-117.73176018000001, 40.97053734666667)
FOOTPRINTS=[
 {'gersId': '5b86fbe4-b66b-4416-bd42-27447b63c8fe', 'version': 2, 'outline': [[-117.7318178, 40.9704802], [-117.7318213, 40.9704756], [-117.7316718, 40.9704106], [-117.7316023, 40.9705016], [-117.7315955, 40.9705105], [-117.7316474, 40.970533], [-117.7316301, 40.9705558], [-117.7317379, 40.9706027], [-117.7317552, 40.97058], [-117.7317782, 40.97059], [-117.7317831, 40.9705836], [-117.7319164, 40.9706416], [-117.731964, 40.9705792], [-117.7318307, 40.9705212], [-117.731851, 40.9704946], [-117.7318178, 40.9704802]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000100000005d68531ad66e5dc03035f8b1387c444009810129d66e5dc072c8618b387c4440f319f5b5d36e5dc08b581f6a367c44406b0b7492d26e5dc09b5b7c65397c4440a699ee75d26e5dc05af624b0397c444005cd9d4fd36e5dc02a58e36c3a7c44403b110e07d36e5dc0b8f8252c3b7c4440996f33cbd46e5dc064f492b53c7c4440632bc313d56e5dc06a1327f73b7c44403f3b3b74d56e5dc08ee9094b3c7c4440fe90c888d56e5dc058045a153c7c4440fd59e2b7d76e5dc08d11e4fb3d7c44405c76887fd86e5dc0c41671f03b7c44405dad6e50d66e5dc08f09e7093a7c4440e0a293a5d66e5dc0e9f8c32a397c44405d68531ad66e5dc03035f8b1387c4440",-117.73176018000001,40.97053734666667)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(p,q,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win((p,q),t,w,h0,h1,kind)
    s.box(-15,13,-8,7,0,0.4,mat='trim')
    s.walls(-13,7,-7,2,0.4,3.6)  # single-story front section
    s.roof_gable(-13,7,-7,2,3.6,5.6,axis='v',over=0.45)
    s.walls(-9,5,2,7,0.4,6.6)  # two-story cross-gable hotel section
    s.roof_gable(-9,5,2,7,6.6,8.6,axis='u',over=0.5)
    s.walls(5,13,-5,5,0.4,3.3)  # rear bunkroom extension
    s.roof_gable(5,13,-5,5,3.3,4.9,axis='u',over=0.4)
    s.walls(-13,-2,-9.2,-7,0.4,3.1,sides='SW')  # front bay SE half approx
    for u in (-12,-8,-4,0,3.5,6.5): s.column(u,-8.6,0.4,3.25,0.16)
    s.box(-13.2,7.2,-9.0,-6.8,3.25,3.45,mat='roof')  # porch cover / balcony deck
    W((-13,-7),(7,-7),[0.14,0.3,0.5,0.68,0.86],1.15,0.9,2.9)
    W((-13,-7),(7,-7),[0.4],1.25,0.45,2.95,'door')
    W((-9,2),(5,2),[0.2,0.42,0.64,0.86],1.0,4.1,5.9)
    W((-9,7),(5,7),[0.2,0.42,0.64,0.86],1.0,1.1,2.9); W((-9,7),(5,7),[0.2,0.42,0.64,0.86],1.0,4.1,5.9)
    W((13,-5),(13,5),[0.3,0.7],1.0,1.1,2.8); W((5,-5),(13,-5),[0.35,0.7],1.0,1.1,2.8)
    s.rail(((-13,-8.6),(7,-8.6)),3.45,4.35,n=26)  # balcony balustrade
    s.chimney(-7,6.2,7.6,9.1,0.75,mat='accent')
    s.box(-4.5,-1.5,-7.25,-6.95,2.95,3.45,mat='accent')  # sign board, lettering not modelled
    s.band(-13,7,-7,2,3.35,3.6,mat='trim',off=0.05)
    s.steps(((-13,-9.0),(7,-9.0)),0.4,w=2.0,top=0.4,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.6 front / two-story ridge 8.6 m from Photos 1-2 proportion; Overture height 4.0 m rejected as single-story ML.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
