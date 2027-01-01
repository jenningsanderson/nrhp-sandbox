#!/usr/bin/env python3
"""Steamboat Springs Depot (78000884), 39265 Routt County Rd. 33B, Steamboat Springs, Colorado.
Evidence: Nomination + Photo 1 south facade viewed: two-story red brick depot plus long one-story wing (slightly T), north/south six bays east two west one, rock/mortar foundation, stretcher bond soldier heads rusticated quoins, medium hip roof two-story part bellcast hip wing, boxed cornice scrolled brackets, two capped chimneys, off-center south main door, stone sills, wing bay windows.
MATCH: score90 point-in-footprint margin90; 526m2/39.3x13.3m overall depot+wing rectangle.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at -30.6deg, W=39.3m D=13.3m centred CU=0.0 CV=-0.0 (footprint extents); front facade +v.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="78000884"; NAME='Steamboat Springs Depot'; GERS="298f6f48-e4dc-4bc6-bec0-49cb36756182"
ANG=-30.6; EAVE=6.9; TOTAL=9.6; W=39.3; D=13.3; CU=0.0; CV=-0.0
WALL=[0.58, 0.33, 0.27, 1]; ROOF=[0.34, 0.32, 0.3, 1]; ACCENT=[0.9, 0.88, 0.82, 1]; TEXTURE='brick'
ANCHOR=(-106.842733125,40.489296275)
FOOTPRINTS=[
 {'gersId': '298f6f48-e4dc-4bc6-bec0-49cb36756182', 'version': 2, 'outline': [[-106.8424933, 40.4892579], [-106.842892, 40.4894382], [-106.8429729, 40.4893346], [-106.8425743, 40.4891544], [-106.8424933, 40.4892579]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000058A60469EBB55AC0A2E7BB00A03E4440D88349F1F1B55AC0E13433E9A53E4440843A9B44F3B55AC08FE62384A23E4440CEBCC1BCECB55AC0E558839C9C3E444058A60469EBB55AC0A2E7BB00A03E4440",-106.842733125,40.489296275)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((CU-W2,CV+D2),(CU+W2,CV+D2)); Bk=((CU+W2,CV-D2),(CU-W2,CV-D2)); Lf=((CU-W2,CV-D2),(CU-W2,CV+D2)); Rt=((CU+W2,CV+D2),(CU+W2,CV-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(CU-W2,CU+W2,CV-D2,CV+D2,0,EAVE)
    s.roof_hip(CU-W2,CU+W2,CV-D2,CV+D2,EAVE,TOTAL,5.0,over=0.4)
    # Stage 2: openings/features (bays hand-specified from evidence)
    FB=6; SB=2
    for i,(h0,h1) in enumerate([(0.9, 2.9), (4.45, 6.35)]):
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
    s.chimney(CU-W2+3.0,CV,8.2,10.6,0.8); s.chimney(CU+W2-3.0,CV,8.2,10.6,0.8)
    s.brackets(F,EAVE-0.1,n=14); s.brackets(Bk,EAVE-0.1,n=14)
    s.box(CU-W2,CU-W2+13.0,CV+D2,CV+D2+1.7,2.9,3.15,mat='roof')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Overture 4.90m below two-story eave/photo; eave 6.9 total 9.6 form-based.',photo_credit='NRHP nomination Photos/Text PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
