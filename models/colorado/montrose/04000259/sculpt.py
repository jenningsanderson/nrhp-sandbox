#!/usr/bin/env python3
"""Montrose Masonic Temple, Lodge No. 63 (04000259), 509-513 E. Main St., Montrose, Colorado.
Evidence: Section 7 + Photo 1 viewed: three-story flat-roof brick/stone Masonic temple retail storefronts recessed central door stone pilasters balcony balustrade, five-bay recessed windows four Tuscan stone columns, stone cornice sloped parapet plaque corner piers medallions.
MATCH: score37 dist3m margin16; footprint 1443m2/38.8x37.6m merged commercial block flagged.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 40.5deg, W=38.8m D=37.6m centred CU=3.72 CV=-0.38 (footprint extents); front facade +v.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="04000259"; NAME='Montrose Masonic Temple, Lodge No. 63'; GERS="e5d042db-13d4-4b4a-92a5-a55c506f5c0b"
ANG=40.5; EAVE=11.2; TOTAL=12.4; W=38.8; D=37.6; CU=3.72; CV=-0.38
WALL=[0.66, 0.5, 0.42, 1]; ROOF=[0.42, 0.4, 0.38, 1]; ACCENT=[0.86, 0.82, 0.74, 1]; TEXTURE='brick'
ANCHOR=(-107.87516766000002,38.480940340000004)
FOOTPRINTS=[
 {'gersId': 'e5d042db-13d4-4b4a-92a5-a55c506f5c0b', 'version': 2, 'outline': [[-107.8751032, 38.481203], [-107.8754421, 38.4809752], [-107.8753082, 38.4808524], [-107.875155, 38.4807206], [-107.8748298, 38.4809505], [-107.8751032, 38.481203]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000006000000FF27DAB001F85AC059DE550F983D4340A9424D3E07F85AC0F2176998903D4340EC3AAF0C05F85AC0001A4A928C3D434094FB1D8A02F85AC0BAC1AB40883D43403D242136FDF75AC0573F36C98F3D4340FF27DAB001F85AC059DE550F983D4340",-107.87516766000002,38.480940340000004)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((CU-W2,CV+D2),(CU+W2,CV+D2)); Bk=((CU+W2,CV-D2),(CU-W2,CV-D2)); Lf=((CU-W2,CV-D2),(CU-W2,CV+D2)); Rt=((CU+W2,CV+D2),(CU+W2,CV-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(CU-W2,CU+W2,CV-D2,CV+D2,0,EAVE)
    s.box(CU-W2,CU+W2,CV-D2,CV+D2,EAVE-0.18,EAVE+0.12,mat='roof')
    s.band(CU-W2,CU+W2,CV-D2,CV+D2,EAVE-0.5,EAVE+0.12,mat='trim',off=0.1)
    # Stage 2: openings/features (bays hand-specified from evidence)
    FB=5; SB=6
    for i,(h0,h1) in enumerate([(0.45, 3.1), (4.73, 6.92), (8.47, 10.65)]):
        for j in range(FB):
            t=(j+0.5)/FB
            if i==0 and abs(t-0.5)<0.51/FB: continue
            s.win(F,t,1.05,h0,h1,'rect')
            s.win(Bk,t,1.05,h0,h1,'rect')
        for j in range(SB):
            t=(j+0.5)/SB
            s.win(Lf,t,1.05,h0,h1,'rect')
            s.win(Rt,t,1.05,h0,h1,'rect')
    s.win(F,0.5,1.4,0.15,2.6,'door')
    # Stage 3: materials/refinement
    s.band(CU-W2,CU+W2,CV-D2,CV+D2,0.0,0.55,mat='trim',off=0.07)
    for u in (CU-6,CU-2,CU+2,CU+6): s.column(u,CV+D2+0.5,4.2,10.6,0.42)
    s.box(CU-2.2,CU+2.2,CV+D2,CV+D2+1.4,4.0,4.25,mat='trim')
    s.rail(((CU-2.2,CV+D2+1.3),(CU+2.2,CV+D2+1.3)),4.25,5.1,n=10)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'three-story form/photo.',photo_credit='NRHP nomination Photos/Text PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
