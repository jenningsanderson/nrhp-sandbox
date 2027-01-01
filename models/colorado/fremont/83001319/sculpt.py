#!/usr/bin/env python3
"""Sculpt First Presbyterian Church (83001319), Macon and 7th Sts., Canon City.
Evidence (text+photos): Constructed in 1900-1902, the church is of rough cut coursed reddish and buff stone. with an arched stained glass window on the east transcept wall. The dominant feature of the building is the over-sized tower on the southwest corner of the church. The base, which contains the formal entrance to the building, is in stone; the upper half of which is shingled and has arched louvered openings. The tower is capped by a classical entablature and topped by a fancdfully detailed spire. The stone entrance on the south side of the tower is pedimented, as is the identical opening on the west side that contains a three-light window instead of an entrance.
MATCH: score 61.4 dist 3.6m area 1068m2 margin 46.8; chosen GERS a95cde2c-ace6-40eb-8378-12681dd9b888 v2. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 42.4m at 120.6deg, v depth 25.2m, front facade at +v (street side inference where not documented).
Form: 1-story gable roof, stone; church steeple tower, rose window. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='83001319'; NAME='First Presbyterian Church'; GERS='a95cde2c-ace6-40eb-8378-12681dd9b888'
ANG=120.6; EAVE=3.6; TOTAL=12.2; W=42.4; D=25.2
WALL=[0.55, 0.5, 0.44, 1]; ROOF=[0.32, 0.3, 0.3, 1]; ACCENT=[0.92,0.90,0.84,1]; TEXTURE='stone'
ANCHOR=(-105.2387137,38.4429711)
FOOTPRINTS=[{"gersId":'a95cde2c-ace6-40eb-8378-12681dd9b888',"version":2,"outline":[[-105.2387122, 38.4431928], [-105.2389617, 38.4430781], [-105.2387152, 38.4427494], [-105.2384657, 38.4428641], [-105.2387122, 38.4431928]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000005000000ff09890f474f5ac04de9aa8aba384340c89f03264b4f5ac073897ec8b6384340b8431e1c474f5ac06ca92803ac384340f0ada305434f5ac0470955c5af384340ff09890f474f5ac04de9aa8aba384340',-105.2387137,38.4429711)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_gable(-W2,W2,-D2,D2,EAVE,TOTAL,axis='u',over=0.45)
    s.box(-1.6,1.6,D2-3.2,D2,0,EAVE+2.6,mat='wall')  # tower/steeple/cupola per evidence
    s.pyramid(0,D2-1.6,1.85,1.85,EAVE+2.6,TOTAL,mat='roof')
    # Stage 2: openings/features
    s.win(F,0.056,1.05,0.9,2.8,'gothic')
    s.win(Bk,0.056,1.0,0.9,2.8,'gothic')
    s.win(F,0.167,1.05,0.9,2.8,'gothic')
    s.win(Bk,0.167,1.0,0.9,2.8,'gothic')
    s.win(F,0.278,1.05,0.9,2.8,'gothic')
    s.win(Bk,0.278,1.0,0.9,2.8,'gothic')
    s.win(F,0.389,1.05,0.9,2.8,'gothic')
    s.win(Bk,0.389,1.0,0.9,2.8,'gothic')
    s.win(F,0.5,1.5,0.12,2.75,'door')
    s.win(Bk,0.5,1.0,0.9,2.8,'gothic')
    s.win(F,0.611,1.05,0.9,2.8,'gothic')
    s.win(Bk,0.611,1.0,0.9,2.8,'gothic')
    s.win(F,0.722,1.05,0.9,2.8,'gothic')
    s.win(Bk,0.722,1.0,0.9,2.8,'gothic')
    s.win(F,0.833,1.05,0.9,2.8,'gothic')
    s.win(Bk,0.833,1.0,0.9,2.8,'gothic')
    s.win(F,0.944,1.05,0.9,2.8,'gothic')
    s.win(Bk,0.944,1.0,0.9,2.8,'gothic')
    s.win(Lf,0.071,1.0,0.9,2.8,'gothic'); s.win(Rt,0.071,1.0,0.9,2.8,'gothic')
    s.win(Lf,0.214,1.0,0.9,2.8,'gothic'); s.win(Rt,0.214,1.0,0.9,2.8,'gothic')
    s.win(Lf,0.357,1.0,0.9,2.8,'gothic'); s.win(Rt,0.357,1.0,0.9,2.8,'gothic')
    s.win(Lf,0.5,1.0,0.9,2.8,'gothic'); s.win(Rt,0.5,1.0,0.9,2.8,'gothic')
    s.win(Lf,0.643,1.0,0.9,2.8,'gothic'); s.win(Rt,0.643,1.0,0.9,2.8,'gothic')
    s.win(Lf,0.786,1.0,0.9,2.8,'gothic'); s.win(Rt,0.786,1.0,0.9,2.8,'gothic')
    s.win(Lf,0.929,1.0,0.9,2.8,'gothic'); s.win(Rt,0.929,1.0,0.9,2.8,'gothic')
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,EAVE-0.45,EAVE,mat='trim',off=0.09)  # cornice/eave band
    s.band(-W2,W2,-D2,D2,0.0,0.55,mat='trim',off=0.07)  # foundation/watertable
    s.box(-0.09,0.09,D2-0.12,D2+0.02,TOTAL-0.15,TOTAL+0.95,mat='trim')  # cross
    s.box(-0.42,0.42,D2-0.12,D2+0.02,TOTAL+0.45,TOTAL+0.62,mat='trim')
    s.steps(F,0.5,w=2.3,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.6m/total 12.2m from nomination stories/form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
