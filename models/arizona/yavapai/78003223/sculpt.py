#!/usr/bin/env python3
"""Detwiler House (78003223), 310 N. Alarcon, Prescott.
Evidence: c.1900 Detwiler frame cottage ~30x45ft, horizontal siding below eaves, shingles above, truncated-hip roof with single off-center front gable over bay window full gable width, fan window in gable, jigsaw brackets under gable, irregular plan deeper than wide. Inventory text + front photo viewed.
MATCH: Nearest 131m2 at 14.1m matches 30x45ft (125m2) and latitude ordering; margin small over neighbours, identity_held assumptive. GERS 232e3145-2c9c-40ed-baef-4f3f95b6ce75 v2 score 25.9 dist 14.1m area 131.0m2.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u=9.1m at 180deg, v depth 13.7m, front facade at +v, modelled rect centre offset (0,0)m from anchor.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="78003223"; NAME='Detwiler House'; GERS="232e3145-2c9c-40ed-baef-4f3f95b6ce75"
ANG=180; EAVE=4.2; TOTAL=7.6; W=9.1; D=13.7; CU=0; CV=0
WALL=[0.78, 0.72, 0.6, 1]; ROOF=[0.42, 0.36, 0.3, 1]; ACCENT=[0.22, 0.24, 0.2, 1]; TEXTURE="siding"
ANCHOR=(-112.46606100,34.54565750)
FOOTPRINTS=[{'gersId': '232e3145-2c9c-40ed-baef-4f3f95b6ce75', 'version': 2, 'outline': [[-112.46599, 34.545612], [-112.46599, 34.545703], [-112.466132, 34.545703], [-112.466132, 34.545612], [-112.46599, 34.545612]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000d690b8c7d21d5cc00f27309dd6454140d690b8c7d21d5cc0202a8d98d94541409fe74f1bd51d5cc0202a8d98d94541409fe74f1bd51d5cc00f27309dd6454140d690b8c7d21d5cc00f27309dd6454140",-112.46606100,34.54565750)
T,_th=uv_transform(ANG)
u0,u1,v0,v1=CU-W/2,CU+W/2,CV-D/2,CV+D/2
F=((u0,v1),(u1,v1)); Bk=((u1,v0),(u0,v0)); Lf=((u0,v0),(u0,v1)); Rt=((u1,v1),(u1,v0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1 massing
    s.walls(u0,u1,v0,v1,0,EAVE); s.roof_hip(u0,u1,v0,v1,EAVE,TOTAL-0.5,2.6,over=0.5)
    s.walls(0.4,4.4,v1-1.2,v1+1.35,0,4.2)  # full-width front bay under gable, proud of front wall
    # Stage 2 openings/features on modelled walls
    s.win(F,0.24,1.15,0.18,2.75,'door'); s.win(((0.4,v1+1.35),(4.4,v1+1.35)),0.5,3.1,0.95,3.25)  # bay window full gable width, on bay wall
    for t in (0.22,0.5,0.78): s.win(Lf,t,1.15,1.05,2.9); s.win(Rt,t,1.15,1.05,2.9); s.win(Bk,t,1.15,1.05,2.9)
    # Stage 3 materials/refinement
    s.roof_gable(0.2,4.6,v1-4.5,v1+1.35,4.2,TOTAL,axis='v',over=0.3,gable='trim')  # off-center front gable over bay
    s.win(((0.4,v1+1.35),(4.4,v1+1.35)),0.5,1.55,4.75,6.3,'disc')  # fan window, legible in gable
    s.brackets(((0.4,v1+1.35),(4.4,v1+1.35)),4.12,n=8)  # jigsaw brackets under gable
    s.box(0.3,4.5,v1+1.3,v1+1.52,4.18,4.42,mat='accent')  # gable trim board framing bay/fan window
    s.band(u0,u1,v0,v1,3.7,4.2,mat='trim',off=0.07)  # shingle band above siding
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.2m/total 7.6m from nomination form, photo proportion and footprint scale.",photo_credit="NRHP nomination Photos PDF (see README evidence note)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
