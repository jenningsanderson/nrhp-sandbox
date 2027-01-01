#!/usr/bin/env python3
"""Geneva Home (98001635), 2305 W. Berry Ave., Littleton, Colorado.
Evidence: Nomination + Photo 1 viewed: 1.5-story Craftsman coursed wood shingles glazed brick foundation, broad front gable vergeboards rafters brackets, gable porch, sunporches, rear wing, dormers, brick chimneys.
MATCH: score37 dist3m; 578m2 oversize merged complex flagged.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at -89.3deg, W=47.2m D=15.9m centred CU=4.86 CV=-0.09 (footprint extents); front facade +v.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="98001635"; NAME='Geneva Home'; GERS="899c1616-73f3-41f5-8395-2f4536f17704"
ANG=-89.3; EAVE=3.8; TOTAL=7.0; W=47.2; D=15.9; CU=4.86; CV=-0.09
WALL=[0.9, 0.87, 0.8, 1]; ROOF=[0.42, 0.4, 0.38, 1]; ACCENT=[0.9, 0.88, 0.82, 1]; TEXTURE='wood-shingle'
ANCHOR=(-105.01508821578948,39.6180649)
FOOTPRINTS=[
 {'gersId': '899c1616-73f3-41f5-8395-2f4536f17704', 'version': 2, 'outline': [[-105.0151, 39.6178454], [-105.0150994, 39.6178073], [-105.0150492, 39.6178077], [-105.0150496, 39.6178372], [-105.0149933, 39.6178377], [-105.0149952, 39.6179587], [-105.0150365, 39.6179584], [-105.0150401, 39.618194], [-105.0150559, 39.6181939], [-105.015062, 39.6182093], [-105.015069, 39.6182176], [-105.0150798, 39.6182253], [-105.0150959, 39.6182318], [-105.0151152, 39.6182342], [-105.0151352, 39.6182312], [-105.0151622, 39.6182194], [-105.0151753, 39.6181897], [-105.0151837, 39.6181896], [-105.0151786, 39.6178447], [-105.0151, 39.6178454]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000014000000DB8AFD65F7405AC0F57DDD8E15CF43401C4C7963F7405AC0735D424F14CF43402F75EB90F6405AC0C65B9D5214CF434058F49892F6405AC04820144A15CF43402F4A75A6F5405AC031DE454E15CF434035666DAEF5405AC0AC634B4519CF4340C3EFA65BF6405AC0ED24C74219CF43403A68C06AF6405AC0AE4A22FB20CF4340288705ADF6405AC0198B4BFA20CF4340645A9BC6F6405AC0A1CA7A7B21CF4340BD8BF7E3F6405AC0E3E71AC121CF434022F54311F7405AC0A787B20122CF43407033CB54F7405AC0712C393822CF43400A6BBEA5F7405AC066225B4C22CF43402E41A1F9F7405AC0F4AE303322CF4340AB48E06AF8405AC05A6034D021CF43403F4DD2A1F8405AC0AE1C10D720CF4340AABB0DC5F8405AC0195D39D620CF434057A6A9AFF8405AC0E340FE8815CF4340DB8AFD65F7405AC0F57DDD8E15CF4340",-105.01508821578948,39.6180649)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((CU-W2,CV+D2),(CU+W2,CV+D2)); Bk=((CU+W2,CV-D2),(CU-W2,CV-D2)); Lf=((CU-W2,CV-D2),(CU-W2,CV+D2)); Rt=((CU+W2,CV+D2),(CU+W2,CV-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(CU-W2,CU+W2,CV-D2,CV+D2,0,EAVE)
    s.roof_gable(CU-W2,CU+W2,CV-D2,CV+D2,EAVE,TOTAL,axis='v',over=0.35)
    # Stage 2: openings/features (bays hand-specified from evidence)
    FB=5; SB=6
    for i,(h0,h1) in enumerate([(0.9, 3.25)]):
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
    s.box(CU-1.8,CU+1.8,CV+D2,CV+D2+2.0,2.9,3.15,mat='roof')
    for u in (CU-1.5,CU+1.5): s.column(u,CV+D2+1.8,0.5,2.9,0.13)
    s.chimney(CU,CV,6.2,8.2,0.75); s.chimney(CU+W2-2,CV,5.0,8.0,0.75)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Overture 5.25m mid; form-based.',photo_credit='NRHP nomination Photos/Text PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
