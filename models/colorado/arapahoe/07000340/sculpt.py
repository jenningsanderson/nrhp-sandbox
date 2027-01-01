#!/usr/bin/env python3
"""Commandant of Cadets Building, US Air Force Academy (07000340), 1016 Boston St., Aurora, Colorado.
Evidence: Section 7 + Photo 1 viewed: 1942 one-story frame H-plan, horizontal drop siding corner boards, gabled composition roof overhanging eaves, 8/8 double-hung sash, concrete block foundation, projecting gabled wings flanking center, multi-story stepped brick chimney center facade.
MATCH: name-convergence assumptive: score30 dist24m name Commandant of Cadets, 717m2 H-plan; next candidate 9618m2 campus rejected. Flagged <34.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 35.6deg, W=34.4m D=28.4m centred CU=-1.63 CV=1.34 (footprint extents); front facade +v.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="07000340"; NAME='Commandant of Cadets Building, US Air Force Academy'; GERS="b2f71d15-3926-42e4-8946-2439e79e1b63"
ANG=35.6; EAVE=3.4; TOTAL=5.6; W=34.4; D=28.4; CU=-1.63; CV=1.34
WALL=[0.86, 0.82, 0.72, 1]; ROOF=[0.36, 0.34, 0.32, 1]; ACCENT=[0.58, 0.34, 0.28, 1]; TEXTURE='wood'
ANCHOR=(-104.87794245333333,39.72992630666667)
FOOTPRINTS=[
 {'gersId': 'b2f71d15-3926-42e4-8946-2439e79e1b63', 'version': 1, 'outline': [[-104.8780981, 39.7298019], [-104.8780334, 39.7297329], [-104.8777622, 39.7298835], [-104.8777071, 39.729914], [-104.8777357, 39.7299444], [-104.8777677, 39.7299785], [-104.8778751, 39.7299189], [-104.8779523, 39.7300013], [-104.8778521, 39.7300569], [-104.877909, 39.7301176], [-104.878225, 39.7299423], [-104.8781636, 39.7298769], [-104.8780487, 39.7299407], [-104.8780268, 39.7299174], [-104.87798, 39.7298674], [-104.8780981, 39.7298019]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000010000000818B5FC232385AC082870E266ADD4340ED7200B331385AC05A283EE367DD434090AA81412D385AC0EC3191D26CDD4340E37D665A2C385AC03F726BD26DDD434007825BD22C385AC0FDF26ED16EDD43400D3F93582D385AC03E247CEF6FDD4340411E0B1B2F385AC0BC1D86FB6DDD4340ACFCD75E30385AC0CCC4BEAE70DD4340650E93BA2E385AC00DDC268172DD43404DF73AA92F385AC0F41D577E74DD4340E561A1D634385AC0C73BD1BF6EDD434068A219D533385AC08DCD339B6CDD4340E6B22CF331385AC07A4265B26EDD4340BDC0519731385AC003E4F0EE6DDD4340B1A206D330385AC052B5824B6CDD4340818B5FC232385AC082870E266ADD4340",-104.87794245333333,39.72992630666667)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((CU-W2,CV+D2),(CU+W2,CV+D2)); Bk=((CU+W2,CV-D2),(CU-W2,CV-D2)); Lf=((CU-W2,CV-D2),(CU-W2,CV+D2)); Rt=((CU+W2,CV+D2),(CU+W2,CV-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(CU-W2,CU+W2,CV-D2,CV+D2,0,EAVE)
    s.roof_gable(CU-W2,CU+W2,CV-D2,CV+D2,EAVE,TOTAL,axis='u',over=0.35)
    # Stage 2: openings/features (bays hand-specified from evidence)
    FB=6; SB=4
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
    s.chimney(CU,CV+D2-0.4,0,9.5,1.1,mat='accent')
    s.box(CU-W2,CU-W2+7,CV+D2,CV+D2+2.5,0,3.4,mat='wall'); s.box(CU+W2-7,CU+W2,CV+D2,CV+D2+2.5,0,3.4,mat='wall')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Overture 4.6m between eave/ridge; form-based eave/total.',photo_credit='NRHP nomination Photos/Text PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
