#!/usr/bin/env python3
"""Stranges Grocery (13000079), 226 Pitkin Ave., Grand Junction, Colorado.
Evidence: Section 7 read, Photos PDF not digitized (text-only): two-story rusticated random ashlar stone grocery 25x75ft low front-gable behind stone parapet south, three stone arches main level center glazed double doors arched transom, Italianate/Romanesque second windows.
MATCH: score39 dist1m margin7; 166m2 vs 25x75ft 174m2 excellent.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at -89.2deg, W=21.0m D=8.0m centred CU=4.22 CV=0.0 (footprint extents); front facade +v.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="13000079"; NAME='Stranges Grocery'; GERS="1c0fb2da-b501-425d-8b05-3c80b7eaafa3"
ANG=-89.2; EAVE=6.8; TOTAL=8.2; W=21.0; D=8.0; CU=4.22; CV=0.0
WALL=[0.7, 0.58, 0.46, 1]; ROOF=[0.44, 0.42, 0.4, 1]; ACCENT=[0.9, 0.88, 0.82, 1]; TEXTURE='ashlar-stone'
ANCHOR=(-108.568813725,39.064646124999996)
FOOTPRINTS=[
 {'gersId': '1c0fb2da-b501-425d-8b05-3c80b7eaafa3', 'version': 2, 'outline': [[-108.5687652, 39.0645135], [-108.5687684, 39.0646848], [-108.5687735, 39.0646847], [-108.5687738, 39.0647035], [-108.5688558, 39.0647026], [-108.5688555, 39.0646838], [-108.5688604, 39.0646837], [-108.5688572, 39.0645124], [-108.5687652, 39.0645135]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000964627A666245BC0435376FA41884340E33F93B366245BC02F466E97478843403755F7C866245BC09A86979647884340967439CA66245BC0E7374C3448884340F448282268245BC0AB7BBF2C488843409529E62068245BC05ECA0A8F47884340547F733568245BC0CA0A348E478843400686072868245BC0DE173CF141884340964627A666245BC0435376FA41884340",-108.568813725,39.064646124999996)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((CU-W2,CV+D2),(CU+W2,CV+D2)); Bk=((CU+W2,CV-D2),(CU-W2,CV-D2)); Lf=((CU-W2,CV-D2),(CU-W2,CV+D2)); Rt=((CU+W2,CV+D2),(CU+W2,CV-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(CU-W2,CU+W2,CV-D2,CV+D2,0,EAVE)
    s.roof_gable(CU-W2,CU+W2,CV-D2,CV+D2,EAVE,TOTAL,axis='v',over=0.25)
    s.box(CU-W2,CU+W2,CV+D2-0.25,CV+D2+0.05,EAVE,TOTAL+0.5,mat='wall')
    # Stage 2: openings/features (bays hand-specified from evidence)
    FB=3; SB=5
    for i,(h0,h1) in enumerate([(0.45, 3.1), (4.4, 6.25)]):
        for j in range(FB):
            t=(j+0.5)/FB
            if i==0 and abs(t-0.5)<0.51/FB: continue
            s.win(F,t,1.05,h0,h1,'arch')
            s.win(Bk,t,1.05,h0,h1,'arch')
        for j in range(SB):
            t=(j+0.5)/SB
            s.win(Lf,t,1.05,h0,h1,'arch')
            s.win(Rt,t,1.05,h0,h1,'arch')
    s.win(F,0.5,1.4,0.15,2.6,'door')
    # Stage 3: materials/refinement
    s.band(CU-W2,CU+W2,CV-D2,CV+D2,0.0,0.55,mat='trim',off=0.07)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Overture 5.51m below eave; form-based.',photo_credit='NRHP nomination Photos/Text PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
