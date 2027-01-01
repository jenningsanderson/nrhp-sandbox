#!/usr/bin/env python3
"""Sculpt United Methodist Church of La Junta (100011789), 601 San Juan Ave, La Junta.
Evidence (none digitized): No digitized nomination text retrieved; form inferred from building type (United Methodist Church of La Junta), footprint 38.0x30.7m and photo sheet where available. Inference flagged.
MATCH: score 90.0 dist 0.0m area 1166m2 margin 75.3; chosen GERS 0e9a4fa6-f54f-4107-bf82-87341a350815 v4. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 38.0m at 92.4deg, v depth 30.7m, front facade at +v (street side inference where not documented).
Form: 1-story gable roof, wood; . No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='100011789'; NAME='United Methodist Church of La Junta'; GERS='0e9a4fa6-f54f-4107-bf82-87341a350815'
ANG=92.4; EAVE=3.6; TOTAL=14.0; W=38.0; D=30.7
WALL=[0.86, 0.82, 0.74, 1]; ROOF=[0.32, 0.3, 0.3, 1]; ACCENT=[0.92,0.90,0.84,1]; TEXTURE='wood'
ANCHOR=(-103.54535143333334,37.98259876666667)
FOOTPRINTS=[{"gersId":'0e9a4fa6-f54f-4107-bf82-87341a350815',"version":4,"outline":[[-103.5452512, 37.9828267], [-103.5455756, 37.9828162], [-103.5455654, 37.9826214], [-103.5453771, 37.9826276], [-103.5453729, 37.9825482], [-103.5455445, 37.9825426], [-103.5455384, 37.9824253], [-103.5451558, 37.9824379], [-103.5451609, 37.9825334], [-103.5452143, 37.9825316], [-103.5452199, 37.9826375], [-103.5452412, 37.9826368], [-103.5452512, 37.9828267]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000d000000b4064a65e5e259c05b11eb43cdfd4240b8dfebb5eae259c0507dd6ebccfd424011b5238beae259c0c4acbc89c6fd4240301f5a75e7e259c0d012bfbdc6fd4240fb67bc63e7e259c030dfb023c4fd4240d0807a33eae259c0a2f6b6f4c3fd424094ade419eae259c0aa21bb1cc0fd4240620e27d5e3e259c0eb6c6d86c0fd4240b5238beae3e259c0251d8aa7c3fd4240f0f384cae4e259c0aea47098c3fd424038e801e2e4e259c05f29cb10c7fd4240a39b583be5e259c04deceb0ac7fd4240b4064a65e5e259c05b11eb43cdfd4240',-103.54535143333334,37.98259876666667)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_gable(-W2,W2,-D2,D2,EAVE,TOTAL,axis='u',over=0.45)
    # Stage 2: openings/features
    s.win(F,0.056,1.05,0.9,2.8,'rect')
    s.win(Bk,0.056,1.0,0.9,2.8,'rect')
    s.win(F,0.167,1.05,0.9,2.8,'rect')
    s.win(Bk,0.167,1.0,0.9,2.8,'rect')
    s.win(F,0.278,1.05,0.9,2.8,'rect')
    s.win(Bk,0.278,1.0,0.9,2.8,'rect')
    s.win(F,0.389,1.05,0.9,2.8,'rect')
    s.win(Bk,0.389,1.0,0.9,2.8,'rect')
    s.win(F,0.5,1.5,0.12,2.75,'door')
    s.win(Bk,0.5,1.0,0.9,2.8,'rect')
    s.win(F,0.611,1.05,0.9,2.8,'rect')
    s.win(Bk,0.611,1.0,0.9,2.8,'rect')
    s.win(F,0.722,1.05,0.9,2.8,'rect')
    s.win(Bk,0.722,1.0,0.9,2.8,'rect')
    s.win(F,0.833,1.05,0.9,2.8,'rect')
    s.win(Bk,0.833,1.0,0.9,2.8,'rect')
    s.win(F,0.944,1.05,0.9,2.8,'rect')
    s.win(Bk,0.944,1.0,0.9,2.8,'rect')
    s.win(Lf,0.056,1.0,0.9,2.8,'rect'); s.win(Rt,0.056,1.0,0.9,2.8,'rect')
    s.win(Lf,0.167,1.0,0.9,2.8,'rect'); s.win(Rt,0.167,1.0,0.9,2.8,'rect')
    s.win(Lf,0.278,1.0,0.9,2.8,'rect'); s.win(Rt,0.278,1.0,0.9,2.8,'rect')
    s.win(Lf,0.389,1.0,0.9,2.8,'rect'); s.win(Rt,0.389,1.0,0.9,2.8,'rect')
    s.win(Lf,0.5,1.0,0.9,2.8,'rect'); s.win(Rt,0.5,1.0,0.9,2.8,'rect')
    s.win(Lf,0.611,1.0,0.9,2.8,'rect'); s.win(Rt,0.611,1.0,0.9,2.8,'rect')
    s.win(Lf,0.722,1.0,0.9,2.8,'rect'); s.win(Rt,0.722,1.0,0.9,2.8,'rect')
    s.win(Lf,0.833,1.0,0.9,2.8,'rect'); s.win(Rt,0.833,1.0,0.9,2.8,'rect')
    s.win(Lf,0.944,1.0,0.9,2.8,'rect'); s.win(Rt,0.944,1.0,0.9,2.8,'rect')
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,EAVE-0.45,EAVE,mat='trim',off=0.09)  # cornice/eave band
    s.band(-W2,W2,-D2,D2,0.0,0.55,mat='trim',off=0.07)  # foundation/watertable
    s.box(-0.09,0.09,D2-0.12,D2+0.02,TOTAL-0.15,TOTAL+0.95,mat='trim')  # cross
    s.box(-0.42,0.42,D2-0.12,D2+0.02,TOTAL+0.45,TOTAL+0.62,mat='trim')
    s.steps(F,0.5,w=2.3,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.6m/total 14.0m from nomination stories/form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
