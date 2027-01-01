#!/usr/bin/env python3
"""Benevolent and Protective Order of Elks Lodge (04000260), 107 S. Cascade Ave., Montrose, Colorado.
Evidence: Section 7 + Photo 1 distant viewed: brick Elks lodge two floors+basement stone trim asphalt roof, projecting stairwell, one-story service area SE corner, eight double-hung south windows red brick lintels/sills, parapet mission gable detail in photo.
MATCH: score90 point-in margin74; 344m2.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at -49.2deg, W=26.6m D=12.9m centred CU=0.0 CV=0.0 (footprint extents); front facade +v.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="04000260"; NAME='Benevolent and Protective Order of Elks Lodge'; GERS="6f068eaf-fcf1-42c5-8391-fc50c7ebeb96"
ANG=-49.2; EAVE=7.4; TOTAL=8.6; W=26.6; D=12.9; CU=0.0; CV=0.0
WALL=[0.6, 0.4, 0.33, 1]; ROOF=[0.42, 0.4, 0.38, 1]; ACCENT=[0.84, 0.78, 0.68, 1]; TEXTURE='brick'
ANCHOR=(-107.87529215,38.4786614)
FOOTPRINTS=[
 {'gersId': '6f068eaf-fcf1-42c5-8391-fc50c7ebeb96', 'version': 2, 'outline': [[-107.8753352, 38.47879], [-107.8754479, 38.4787144], [-107.8752491, 38.4785328], [-107.8751364, 38.4786084], [-107.8753352, 38.47879]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000006842EE7D05F85AC06FD39FFD483D434085F6A05607F85AC0E80F7283463D43409F16CD1404F85AC01B081390403D434082621A3C02F85AC0A2CB400A433D43406842EE7D05F85AC06FD39FFD483D4340",-107.87529215,38.4786614)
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
    FB=5; SB=4
    for i,(h0,h1) in enumerate([(0.9, 3.15), (4.7, 6.85)]):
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
    s.box(CU-3,CU+3,CV+D2-0.3,CV+D2+0.4,7.4,9.2,mat='wall')
    s.box(CU+W2-6,CU+W2,CV-D2-3,CV-D2,0,3.4,mat='wall')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Overture 6.79m ~eave; parapet total.',photo_credit='NRHP nomination Photos/Text PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
