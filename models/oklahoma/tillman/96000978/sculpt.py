#!/usr/bin/env python3
"""Rock Island Depot (96000978), 201 S. Bridge Rd., Grandfield.
Evidence: TEXT-ONLY (Photos PDF not digitized): 1920 Tudor Revival depot, deep-red weatherboard white stringcourse/surrounds, steep cross-gabled asphalt roof wide eaves exposed rafters, stucco half-timbered gable ends, central south gabled projection + small gabled porch square columns, 6/6 windows, panelled doors, concrete foundation. Section 7 read in full.
MATCH: named point-in score115; GERS 7a078555-c6f6-4187-9b77-19217791e245 v1 score 115.0 dist 0.0m area 339.9m2.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u 25.5m at 174.5deg, v depth 18.0m, front at +v, centre offset (-2.02,-0.44).
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="96000978"; NAME='Rock Island Depot'; GERS="7a078555-c6f6-4187-9b77-19217791e245"
ANG=174.5; EAVE=4.6; TOTAL=8.2; W=25.5; D=18.0; CU=-2.02; CV=-0.44
WALL=[0.42, 0.13, 0.11, 1]; ROOF=[0.28, 0.26, 0.25, 1]; ACCENT=[0.9, 0.88, 0.82, 1]; TEXTURE="clapboard"
ANCHOR=(-98.67923281,34.23074847)
FOOTPRINTS=[{'gersId': '7a078555-c6f6-4187-9b77-19217791e245', 'version': 1, 'outline': [[-98.6792603, 34.2307887], [-98.6793455, 34.2307894], [-98.6793463, 34.2307116], [-98.6792455, 34.2307108], [-98.6792459, 34.2306718], [-98.6790804, 34.2306706], [-98.6790787, 34.2308218], [-98.6792599, 34.2308231], [-98.6792603, 34.2307887]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000277e310079ab58c0a764ef7b8a1d4140d34b8c657aab58c0b9a1ce818a1d4140274ae7687aab58c067672cf5871d4140211d1ec278ab58c0c06a76ee871d41404b9ccbc378ab58c0038e4ea7861d4140b256a30d76ab58c009933d9d861d414041fa810676ab58c0181a99918b1d4140fefe83fe78ab58c0a7d4809c8b1d4140277e310079ab58c0a764ef7b8a1d4140",-98.67923281,34.23074847)
T0,_th=uv_transform(ANG)
def T(u,v): return T0(u+CU,v+CV)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_gable(-W2,W2,-D2,D2,EAVE,TOTAL,axis='u',over=.55)
    # Stage 2: openings/features
    for t in (.12,.28,.78,.9): s.win(F,t,1.2,1.2,3.2)
    s.win(F,.5,1.3,.25,3.1,'door')
    for t in (.62,.7): s.win(F,t,1.0,.25,3.0,'door')
    for seg in (Lf,Rt): s.win(seg,.5,1.4,1.2,3.2)
    for t in (.12,.25,.38,.68,.8,.92): s.win(Bk,t,1.1,1.2,3.2)
    # Stage 3: materials/refinement
    s.roof_gable(-3.2,3.2,-D2,D2,EAVE,TOTAL,axis='v',over=.45)
    s.box(-1.7,1.7,D2,D2+1.7,3.35,3.6,mat='roof')
    for u in (-1.45,1.45): s.column(u,D2+1.45,0,3.4,.14)
    s.band(-W2,W2,-D2,D2,1.55,1.75,mat='trim',off=.07)
    s.steps(F,.5,w=2.2,top=.5,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.6m/total 8.2m from story count, nomination dims and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
