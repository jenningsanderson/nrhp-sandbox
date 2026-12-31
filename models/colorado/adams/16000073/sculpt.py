#!/usr/bin/env python3
"""Colorado Sanitary Canning Factory (16000073), 224 N. Main St., Brighton, Colorado.
Evidence: Section7 (photos embedded): 1908 massive two-story ornamental concrete block factory, long west facade 120ft two-story +20ft one-story south, rock/panel/plain block silver paint, 8 tall fixed windows first story, square second windows, concrete coping/sills/lintels.
MATCH: score33.4 dist6.6 margin10.9 assumptive; 42.8x22.1m matches 140ft west wall.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 76.6deg, W=42.8m D=22.1m centred CU=0.0 CV=-0.0 (footprint extents); front facade N side.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="16000073"; NAME='Colorado Sanitary Canning Factory'; GERS="16dc2d3d-a940-4ee1-930b-15b9b7c47a5a"
ANG=76.6; EAVE=8.0; TOTAL=8.8; W=42.8; D=22.1; CU=0.0; CV=-0.0
WALL=[0.72, 0.7, 0.66, 1]; ROOF=[0.4, 0.38, 0.36, 1]; ACCENT=[0.55, 0.52, 0.48, 1]; TEXTURE="concrete"
ANCHOR=(-104.82022505,39.9901724)
FOOTPRINTS=[
 {'gersId': '16dc2d3d-a940-4ee1-930b-15b9b7c47a5a', 'version': 2, 'outline': [[-104.8200408, 39.9903373], [-104.8202929, 39.9903832], [-104.8204093, 39.9900075], [-104.8201572, 39.9899616], [-104.8200408, 39.9903373]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000af58688c7b345ac025c1655fc3fe434006a9caad7f345ac000416fe0c4fe43406435029681345ac0b9a5d590b8fe43400de59f747d345ac0de25cc0fb7fe4340af58688c7b345ac025c1655fc3fe4340",-104.82022505,39.9901724)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((W2+CU,D2+CV),(-W2+CU,D2+CV)); Bk=((-W2+CU,-D2+CV),(W2+CU,-D2+CV)); Lf=((W2+CU,-D2+CV),(W2+CU,D2+CV)); Rt=((-W2+CU,D2+CV),(-W2+CU,-D2+CV))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(CU-W2,CU+W2,CV-D2,CV+D2,0,EAVE)
    s.box(CU-W2,CU+W2,CV-D2,CV+D2,EAVE-0.15,EAVE,mat='roof')
    s.band(CU-W2,CU+W2,CV-D2,CV+D2,EAVE-0.55,EAVE,mat='trim',off=0.12)
    s.box(CU-W2,CU-W2+6.1,CV-D2,CV+D2,0,4.4,mat='wall')
    # STAGE2 openings/features
    for i in range(8):
        t=0.2+i*0.102
        s.win(F,t,1.7,1.5,4.6); s.win(F,t,1.5,5.5,7.3)
    s.win(F,0.08,2.2,0.4,3.6,'door')
    for seg in (Lf,Rt):
        for t in (0.3,0.55,0.8):
            s.win(seg,t,1.6,1.6,4.4); s.win(seg,t,1.4,5.5,7.2)
    for t in (0.2,0.4,0.6,0.8):
        s.win(Bk,t,1.6,1.6,4.4); s.win(Bk,t,1.4,5.5,7.2)
    # STAGE3 materials/refinement
    s.band(CU-W2,CU+W2,CV-D2,CV+D2,7.55,8.0,mat='trim',off=0.13)
    s.band(CU-W2,CU+W2,CV-D2,CV+D2,0.0,0.9,mat='accent',off=0.09)
    s.band(CU-W2,CU+W2,CV-D2,CV+D2,4.85,5.15,mat='trim',off=0.08)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 8.0m/total 8.8m; Overture 5.65m low for massive 2-story.',photo_credit="NRHP nomination Photos/Text PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
