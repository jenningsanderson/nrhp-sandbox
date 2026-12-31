#!/usr/bin/env python3
"""US Post Office and Immigration Station--Nogales Main (85003107), Hudgin St. and Morley Ave., Nogales.
Evidence: NPS nomination Text (Section 7/form) read + Photos PDF viewed, cache-az2-1. US Post Office/Immigration Station: 2.5 stories + basement, reinforced poured concrete stucco, flat asphalt roof, rectangular, ornate carved stone arch main central entry, eagle bas-relief panels, stepped pediment over entry, flat window surrounds; photo tall windows + grille vents above, central entry. Overture height 9.87m corroborates eave.
MATCH: GERS 01984e1d-ae0b-4077-9a72-b0c7587186fd v2 score 36.9 dist 3.1m area 906.8m2 margin 33.9; ['dist 3.1m']. Anchor=footprint ring vertex-mean, never NRHP point [-110.93736034299997, 31.33766362600005].
Frame: u front width 27m at 52.2deg, v depth 26m, front +v, centre offset (0,-2). No generator; explicit dimensions."""
import math, sys
from pathlib import Path
REF="85003107"; NAME='US Post Office and Immigration Station--Nogales Main'; GERS="01984e1d-ae0b-4077-9a72-b0c7587186fd"
ANG=52.2; EAVE=9.8; TOTAL=10.6; W=27; D=26; CU=0; CV=-2
WALL=[0.9, 0.86, 0.78, 1]; ROOF=[0.5, 0.48, 0.46, 1]; ACCENT=[0.32, 0.3, 0.28, 1]; TEXTURE="stucco"
ANCHOR=(-110.93722603,31.33745113)
FOOTPRINTS=[{'gersId': '01984e1d-ae0b-4077-9a72-b0c7587186fd', 'version': 2, 'outline': [[-110.9373121, 31.337671], [-110.9374992, 31.3374636], [-110.9373134, 31.3373413], [-110.9372631, 31.337397], [-110.937111, 31.3372969], [-110.9370198, 31.337398], [-110.9371676, 31.3374953], [-110.937122, 31.3375459], [-110.9373121, 31.337671]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000900000049e9e3ebfcbb5bc0c0ce4d9b71563f40ad01a5fcffbb5bc02697b50364563f4090c657f1fcbb5bc01217dbff5b563f40d88f5e1efcbb5bc0bdc458a65f563f40336e6aa0f9bb5bc0cc8af21659563f40162de521f8bb5bc05ebc1fb75f563f40bb37d08dfabb5bc0c00d8c1766563f402d978dcef9bb5bc01d66796869563f4049e9e3ebfcbb5bc0c0ce4d9b71563f40",-110.93722603,31.33745113)
T,_th=uv_transform(ANG)
U0=CU-W/2; U1=CU+W/2; V0=CV-D/2; V1=CV+D/2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.box(U0,U1,V0,V1,EAVE-0.18,EAVE,mat='roof'); s.band(U0,U1,V0,V1,EAVE-0.55,EAVE+0.25,mat='wall',off=0.08)
    # openings on modelled walls (segments F/Bk/Lf/Rt are modelled rect, not footprint bbox)
    for t in (.18,.38,.62,.82): s.win(F,t,1.4,5.4,8.2); s.win(F,t,1.4,1.2,4.2); s.win(F,t,1.4,8.6,9.4)
    s.win(F,.5,1.8,0.3,3.6,'door'); s.win(F,.5,1.4,5.4,8.2)
    for i in range(5):
     t=.14+i*.18; s.win(Rt,t,1.3,5.4,8.2); s.win(Rt,t,1.3,1.2,4.2); s.win(Lf,t,1.2,5.4,8.2)
    for t in (.25,.5,.75): s.win(Bk,t,1.3,5.4,8.0)
    # features/materials refinement
    s.box(-2.2,2.2,V1,V1+0.7,4.1,4.45,mat='trim'); s.box(-2.6,2.6,V1-0.1,V1+0.35,9.7,10.55,mat='wall')
    s.steps(F,.5,w=3.2,top=0.5,n=3); s.band(U0,U1,V0,V1,9.35,9.8,mat='trim',off=0.1)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 9.8m/total 10.6m from nomination form/photo proportion"+(" and Overture height" if False else "")+"; inference flagged in README.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
