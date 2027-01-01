#!/usr/bin/env python3
"""Holdenville City Hall (81000463), 102 Creek St., Holdenville.
Evidence: 1910 two-story Georgian-inspired red-brick city hall, stone quoins/belt/keystones, second-story pediment, first-floor entry portico CITY HALL balcony, front three bays side nine bays, metal cornice, 1951 rear fire addition. Photos front/side viewed. Footprint polygon is diagonal/merged-scale 661m2; modelled on its principal axes, identity_held.
MATCH: score36.9 dist3.1 margin22.5 assumptive merged/diagonal footprint; GERS 332e7a3c-d101-4a88-b85c-839195540101 v2 score 36.9 dist 3.1m area 661.1m2.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u 15.0m at 198.2deg, v depth 42.0m, front at +v, centre offset (2.61,0.96).
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="81000463"; NAME='Holdenville City Hall'; GERS="332e7a3c-d101-4a88-b85c-839195540101"
ANG=198.2; EAVE=8.6; TOTAL=9.4; W=15.0; D=42.0; CU=2.61; CV=0.96
WALL=[0.5, 0.26, 0.21, 1]; ROOF=[0.38, 0.36, 0.34, 1]; ACCENT=[0.82, 0.78, 0.7, 1]; TEXTURE="brick"
ANCHOR=(-96.40223922,35.08401855)
FOOTPRINTS=[{'gersId': '332e7a3c-d101-4a88-b85c-839195540101', 'version': 2, 'outline': [[-96.4024712, 35.084084], [-96.4021989, 35.0837983], [-96.4021129, 35.0838531], [-96.402278, 35.0840263], [-96.4021335, 35.0841185], [-96.4022408, 35.0842311], [-96.4024712, 35.084084]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000070000003d659016c21958c0f50eb743c38a41402e7f74a0bd1958c0eefa16e7b98a41402fb3be37bc1958c08815c9b2bb8a41409e7939ecbe1958c07f40b15fc18a414011c8258ebc1958c08a3e1f65c48a41407b473250be1958c02ee7ad15c88a41403d659016c21958c0f50eb743c38a4140",-96.40223922,35.08401855)
T0,_th=uv_transform(ANG)
def T(u,v): return T0(u+CU,v+CV)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.box(-W2-.15,W2+.15,-D2-.15,D2+.15,EAVE,TOTAL,mat='roof')
    # Stage 2: openings/features
    for t in (.22,.5,.78): s.win(F,t,1.3,1.1,3.4,mat='roof'); s.win(F,t,1.3,5.0,7.8,mat='roof')
    s.win(F,.5,1.7,.2,3.6,'door')
    for seg in (Lf,Rt):
        for i in range(9):
            t=(i+.5)/9; s.win(seg,t,1.05,1.1,3.4,mat='roof'); s.win(seg,t,1.05,5.0,7.8,mat='roof')
    # Stage 3: materials/refinement
    s.box(-3.4,3.4,D2,D2+1.7,3.85,4.1,mat='trim')
    for u in (-3,-1.2,1.2,3): s.column(u,D2+1.45,0,3.9,.17)
    s.rail(((-3.3,D2+1.62),(3.3,D2+1.62)),4.1,4.95,n=11)
    s.roof_gable(-3.8,3.8,D2-2.2,D2+.25,8.6,10.05,axis='v',over=.12,mat='trim',gable='wall')  # pediment, not pyramid
    s.band(-W2,W2,-D2,D2,8.15,8.6,mat='trim',off=.15)
    s.band(-W2,W2,-D2,D2,4.35,4.65,mat='trim',off=.09)
    for u in (-W2+.3,W2-.3): s.box(u-.3,u+.3,D2-.05,D2+.22,0,8.6,mat='trim')
    s.steps(F,.5,w=3.4,top=.55,n=3)

    # Stage 5 fix (judge: pedimented 3-bay front/portico small vs long merged slab):
    # darken front/side glass, correct side to documented nine bays, enlarge
    # portico piers + CITY HALL sign panel (lettering not modelled), stone
    # lintels/quoins, side bay pilasters, and a transverse joint articulating
    # the 1951 rear fire addition within the merged footprint (held unchanged).
    s.box(-W2-.22,W2+.22,-.28,.28,0,8.85,mat='trim')
    for u in (-3.25,3.25): s.box(u-.28,u+.28,D2+1.15,D2+1.75,0,3.9,mat='trim')
    s.box(-3.3,3.3,D2+1.58,D2+1.8,3.02,3.82,mat='trim')
    for u in (-4.2,0,4.2):
        for h in (3.48,7.88): s.box(u-.82,u+.82,D2-.04,D2+.2,h,h+.24,mat='trim')
    for su in (-1,1):
        for k in range(6): s.box(su*W2-.32,su*W2+.32,D2-.12,D2+.24,k*1.43,k*1.43+.68,mat='trim')
        for i in range(1,9):
            v=-D2+i*D/9; s.box(su*W2-.06,su*W2+.2,v-.17,v+.17,0,8.6,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.6m/total 9.4m from story count, nomination dims and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
