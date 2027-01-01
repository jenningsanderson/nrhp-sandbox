#!/usr/bin/env python3
"""Englewood Post Office (11000465), 3332 S. Broadway, Englewood, Colorado.
Evidence: Section 7 read, Photos PDF placeholder (text-only): 1937 one-story flat-roof red brick post office 62x68ft main volume raised above grade full basement, gray limestone water table, simple decorative details, faces west Broadway, secondary service volumes east.
MATCH: score90 point-in margin72; 459m2 vs documented main 392m2 incl service volumes.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at -89.8deg, W=21.5m D=26.6m centred CU=0.19 CV=-3.38 (footprint extents); front facade +v.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="11000465"; NAME='Englewood Post Office'; GERS="22d41ccc-384c-486e-bf35-13bf7f832a5f"
ANG=-89.8; EAVE=5.4; TOTAL=5.9; W=21.5; D=26.6; CU=0.19; CV=-3.38
WALL=[0.58, 0.35, 0.29, 1]; ROOF=[0.36, 0.34, 0.32, 1]; ACCENT=[0.82, 0.8, 0.75, 1]; TEXTURE='brick'
ANCHOR=(-104.98719539999999,39.656188029999996)
FOOTPRINTS=[
 {'gersId': '22d41ccc-384c-486e-bf35-13bf7f832a5f', 'version': 1, 'outline': [[-104.9871773, 39.6562833], [-104.9873904, 39.6562829], [-104.9873897, 39.6560888], [-104.987185, 39.6560893], [-104.9871851, 39.6561366], [-104.9871449, 39.6561367], [-104.9871451, 39.6561866], [-104.9870796, 39.6561868], [-104.9870798, 39.6562448], [-104.9871771, 39.6562445], [-104.9871773, 39.6562833]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000B000000A1B6B2E92D3F5AC09A34571701D4434099188167313F5AC04736FC1301D44340107A9164313F5AC0CDA2C1B7FAD343408386FE092E3F5AC0B560F3BBFAD343404EE6690A2E3F5AC0B55ABB48FCD34340727ACD612D3F5AC0491A9249FCD34340073AA4622D3F5AC0668929ECFDD343401F23EA4F2C3F5AC09008D7EDFDD34340B4E2C0502C3F5AC0C51561D4FFD343400CF7DBE82D3F5AC006D7DCD1FFD34340A1B6B2E92D3F5AC09A34571701D44340",-104.98719539999999,39.656188029999996)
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
    for i,(h0,h1) in enumerate([(0.9, 4.85)]):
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
    s.band(CU-W2,CU+W2,CV-D2,CV+D2,0.9,1.2,mat='trim',off=0.1)
    s.steps(F,0.5,w=3.2,top=0.9,n=5)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Overture 6.7m incl raised basement/parapet; eave 5.4 total 5.9.',photo_credit='NRHP nomination Photos/Text PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
