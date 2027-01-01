#!/usr/bin/env python3
"""Hahns Peak Schoolhouse (74000594), Main St., Hahns Peak, Colorado.
Evidence: Nomination text + Photo 1 viewed: Hahns Peak schoolhouse, lap siding originally green white trim (white for 25yrs at listing), gable metal roof, open belfry with bell at front ridge, tall stovepipe/chimney, small shed vestibule at front, cement foundation, side windows.
MATCH: score33.7 dist6.3m margin0.9 over 54m2 candidate at 7.2m; chosen 99m2/12.9x7.6m fits schoolhouse+vestibule in photo, smaller candidate rejected as outbuilding-scale. Near-threshold, flagged.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at -5.2deg, W=12.9m D=7.6m centred CU=0.0 CV=0.0 (footprint extents); front facade +v.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="74000594"; NAME='Hahns Peak Schoolhouse'; GERS="1da9f011-32ba-440d-adc6-751f5604ef6f"
ANG=-5.2; EAVE=3.4; TOTAL=6.0; W=12.9; D=7.6; CU=0.0; CV=0.0
WALL=[0.35, 0.5, 0.38, 1]; ROOF=[0.42, 0.42, 0.44, 1]; ACCENT=[0.92, 0.9, 0.85, 1]; TEXTURE='wood'
ANCHOR=(-106.94439445,40.8062639)
FOOTPRINTS=[
 {'gersId': '1da9f011-32ba-440d-adc6-751f5604ef6f', 'version': 1, 'outline': [[-106.9443143, 40.8062931], [-106.9444663, 40.8063036], [-106.9444746, 40.8062347], [-106.9443226, 40.8062242], [-106.9443143, 40.8062931]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000004AE93EA56FBC5AC0C7BEBF9C3467444025ABC72272BC5AC0D352D4F434674440C6B9974572BC5AC03FB3DAB232674440EBF70EC86FBC5AC0341FC65A326744404AE93EA56FBC5AC0C7BEBF9C34674440",-106.94439445,40.8062639)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((CU-W2,CV+D2),(CU+W2,CV+D2)); Bk=((CU+W2,CV-D2),(CU-W2,CV-D2)); Lf=((CU-W2,CV-D2),(CU-W2,CV+D2)); Rt=((CU+W2,CV+D2),(CU+W2,CV-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(CU-W2,CU+W2,CV-D2,CV+D2,0,EAVE)
    s.roof_gable(CU-W2,CU+W2,CV-D2,CV+D2,EAVE,TOTAL,axis='v',over=0.35)
    # Stage 2: openings/features (bays hand-specified from evidence)
    FB=2; SB=3
    for i,(h0,h1) in enumerate([(0.9, 2.85)]):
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
    s.box(CU-0.55,CU+0.55,CV+D2-1.6,CV+D2-0.5,5.2,6.5,mat='trim')
    s.pyramid(CU,CV+D2-1.05,0.75,0.75,6.5,7.3)
    s.cyl(CU+1.8,CV,0.16,4.5,7.6,mat='trim')
    s.box(CU-1.5,CU+0.2,CV+D2,CV+D2+1.4,0,2.4,mat='wall')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'one-story school + belfry/photo.',photo_credit='NRHP nomination Photos/Text PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
