#!/usr/bin/env python3
"""Handy Chapel (94001012), 202 White Ave., Grand Junction, Colorado.
Evidence: Section 7 + Photo 1 historic viewed: Handy Chapel brick stone foundation white stucco, main gable asphalt narrow eaves, two-story bell tower SW open upper shake lower no bell, south entrance stoop, arched windows additions.
MATCH: score64 dist1m name margin44; 170m2.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at -88.9deg, W=13.0m D=16.1m centred CU=-0.66 CV=-1.66 (footprint extents); front facade +v.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="94001012"; NAME='Handy Chapel'; GERS="1447a4d0-9ebd-4f04-9c69-1ce37ee69179"
ANG=-88.9; EAVE=4.2; TOTAL=7.4; W=13.0; D=16.1; CU=-0.66; CV=-1.66
WALL=[0.9, 0.86, 0.78, 1]; ROOF=[0.44, 0.4, 0.36, 1]; ACCENT=[0.9, 0.88, 0.82, 1]; TEXTURE='stucco-brick'
ANCHOR=(-108.56927203999999,39.069458850000004)
FOOTPRINTS=[
 {'gersId': '1447a4d0-9ebd-4f04-9c69-1ce37ee69179', 'version': 2, 'outline': [[-108.5691968, 39.0694095], [-108.5691985, 39.0694823], [-108.5692467, 39.0694816], [-108.5692465, 39.0694754], [-108.5692893, 39.0694748], [-108.5692905, 39.0695233], [-108.569386, 39.0695219], [-108.5693832, 39.0694044], [-108.5692414, 39.0694065], [-108.5692415, 39.0694088], [-108.5691968, 39.0694095]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000B000000393F6AB86D245BC00F441669E2884340AA9B8BBF6D245BC04F13C7CBE4884340C7F6B5896E245BC03ED6E7C5E48843403337DF886E245BC03270E591E48843409D5D633C6F245BC0B5F2DC8CE48843401ADB6B416F245BC0AEE7B523E68843403733FAD170245BC08A6DF717E688434014B93BC670245BC069194E3EE2884340DF217B736E245BC09ED0EB4FE2884340AA81E6736E245BC0FD063763E2884340393F6AB86D245BC00F441669E2884340",-108.56927203999999,39.069458850000004)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((CU-W2,CV+D2),(CU+W2,CV+D2)); Bk=((CU+W2,CV-D2),(CU-W2,CV-D2)); Lf=((CU-W2,CV-D2),(CU-W2,CV+D2)); Rt=((CU+W2,CV+D2),(CU+W2,CV-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(CU-W2,CU+W2,CV-D2,CV+D2,0,EAVE)
    s.roof_gable(CU-W2,CU+W2,CV-D2,CV+D2,EAVE,TOTAL,axis='u',over=0.35)
    # Stage 2: openings/features (bays hand-specified from evidence)
    FB=3; SB=4
    for i,(h0,h1) in enumerate([(0.9, 3.65)]):
        for j in range(FB):
            t=(j+0.5)/FB
            if i==0 and abs(t-0.5)<0.51/FB: continue
            s.win(F,t,1.05,h0,h1,'gothic')
            s.win(Bk,t,1.05,h0,h1,'gothic')
        for j in range(SB):
            t=(j+0.5)/SB
            s.win(Lf,t,1.05,h0,h1,'gothic')
            s.win(Rt,t,1.05,h0,h1,'gothic')
    s.win(F,0.5,1.4,0.15,2.6,'door')
    # Stage 3: materials/refinement
    s.band(CU-W2,CU+W2,CV-D2,CV+D2,0.0,0.55,mat='trim',off=0.07)
    s.box(CU-W2,CU-W2+3.4,CV+D2-3.4,CV+D2,0,8.6,mat='wall'); s.pyramid(CU-W2+1.7,CV+D2-1.7,2.1,2.1,8.6,10.8)
    s.steps(F,0.5,w=2.4,top=0.7,n=4)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Overture 3.91m ~eave; gable/tower form.',photo_credit='NRHP nomination Photos/Text PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
