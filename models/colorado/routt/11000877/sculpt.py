#!/usr/bin/env python3
"""Steamboat Apartments (11000877), 302 11th St., Steamboat Springs, Colorado.
Evidence: Section 7 read; Text PDF photo viewed was garage, main building text-described: single-story apartment building nearest 11th St 24x64ft, concrete slab, lower red brick veneer, upper stained brown vertical board-and-batten, metal belt course, inverted-pitch asphalt butterfly roof wide overhangs exposed rafter tails, three solid wood doors north elevation. Second identical building east not modelled.
MATCH: score90 point-in-footprint margin55.6; 144m2/17.2x8.4m vs documented 143m2 19.5x7.3m — excellent area fit.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at -15.3deg, W=17.2m D=8.4m centred CU=0.0 CV=-0.0 (footprint extents); front facade +v.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="11000877"; NAME='Steamboat Apartments'; GERS="f1dc33eb-a4b3-4567-a3e2-180e8e02ff54"
ANG=-15.3; EAVE=3.1; TOTAL=4.4; W=17.2; D=8.4; CU=0.0; CV=-0.0
WALL=[0.55, 0.38, 0.28, 1]; ROOF=[0.32, 0.3, 0.28, 1]; ACCENT=[0.9, 0.88, 0.82, 1]; TEXTURE='wood'
ANCHOR=(-106.8355835,40.489733975)
FOOTPRINTS=[
 {'gersId': 'f1dc33eb-a4b3-4567-a3e2-180e8e02ff54', 'version': 1, 'outline': [[-106.8354724, 40.4897499], [-106.8356682, 40.4897909], [-106.8356946, 40.489718], [-106.8354988, 40.4896771], [-106.8354724, 40.4897499]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000007BAD3A6178B55AC011DCED1FB03E4440A95379967BB55AC070B0DC77B13E4440671C34057CB55AC09B215514AF3E44403976F5CF78B55AC0D10C3DBDAD3E44407BAD3A6178B55AC011DCED1FB03E4440",-106.8355835,40.489733975)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((CU-W2,CV+D2),(CU+W2,CV+D2)); Bk=((CU+W2,CV-D2),(CU-W2,CV-D2)); Lf=((CU-W2,CV-D2),(CU-W2,CV+D2)); Rt=((CU+W2,CV+D2),(CU+W2,CV-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(CU-W2,CU+W2,CV-D2,CV+D2,0,EAVE)
    s.roof_shed_v(CU-W2,CU+W2,CV-D2,CV,EAVE,TOTAL-0.9,over=0.7)
    s.roof_shed_v(CU-W2,CU+W2,CV,CV+D2,TOTAL-0.9,EAVE,over=0.7)
    # Stage 2: openings/features (bays hand-specified from evidence)
    FB=3; SB=2
    for i,(h0,h1) in enumerate([(0.9, 2.55)]):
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
    s.band(CU-W2,CU+W2,CV-D2,CV+D2,1.35,1.55,mat='trim',off=0.09)
    for t in (0.22,0.5,0.78): s.win(F,t,1.0,0.15,2.35,'door')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'one-story butterfly roof form; total is eave high edges.',photo_credit='NRHP nomination Photos/Text PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
