#!/usr/bin/env python3
"""Sculpt Robison Mansion (84000022), 12 Riverside Dr., Canon City.
Evidence (text+photos): The two-story carriage house, now converted into a restaurant, is at the far south end of the lot along Douglas Avenue. The house, constructed in 1884, is three stories with an irregular plan, a mansard roof and a symmetrical front facade facing north. Perhaps most distinctive is the front portico, added in 1890, extending almost the width of the first story. Each has a low mansard roof supported by columns with unadorned capitals with bracketed eaves. The tall, narrow doors and windows on the first and second stories of the front facade are double. The mansard roof exhibits a deep cornice with bracketing which is broken in the center by a gambrel roofed extension of the front wall.
MATCH: score 69.4 dist 0.6m area 70m2 margin 5.9; chosen GERS 874bdf3d-dabd-4cd1-99de-285b0c3e54a0 v4. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 9.3m at 8.2deg, v depth 7.5m, front facade at +v (street side inference where not documented).
Form: 2-story mansard roof, brick; mansion porch, dormers. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='84000022'; NAME='Robison Mansion'; GERS='874bdf3d-dabd-4cd1-99de-285b0c3e54a0'
ANG=8.2; EAVE=6.8; TOTAL=11.0; W=9.3; D=7.5
WALL=[0.6, 0.48, 0.38, 1]; ROOF=[0.32, 0.3, 0.3, 1]; ACCENT=[0.92,0.90,0.84,1]; TEXTURE='brick'
ANCHOR=(-105.244838775,38.43397405)
FOOTPRINTS=[{"gersId":'874bdf3d-dabd-4cd1-99de-285b0c3e54a0',"version":4,"outline":[[-105.2447925, 38.4340135], [-105.2448975, 38.4340015], [-105.2448851, 38.4339346], [-105.24478, 38.4339466], [-105.2447925, 38.4340135]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000005000000977329aeaa4f5ac0e1421ec18d374340d1579066ac4f5ac01d75745c8d374340c6f18d32ac4f5ac02acd412b8b374340c1adbb79aa4f5ac0ee9aeb8f8b374340977329aeaa4f5ac0e1421ec18d374340',-105.244838775,38.43397405)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_hip(-W2,W2,-D2,D2,EAVE,EAVE+1.4,2.1,over=0.4)
    s.roof_hip(-W2*0.72,W2*0.72,-D2*0.72,D2*0.72,EAVE+1.4,TOTAL,2.2,over=0.2)
    s.box(-1.0,1.0,D2-2.0,D2,0,EAVE+2.6,mat='wall')  # tower/steeple/cupola per evidence
    s.pyramid(0,D2-1.0,1.25,1.25,EAVE+2.6,TOTAL,mat='roof')
    # Stage 2: openings/features
    s.win(F,0.25,1.5,0.12,2.75,'door')
    s.win(Bk,0.25,1.0,0.9,2.8,'arch')
    s.win(F,0.75,1.5,0.12,2.75,'door')
    s.win(Bk,0.75,1.0,0.9,2.8,'arch')
    s.win(Lf,0.25,1.0,0.9,2.8,'arch'); s.win(Rt,0.25,1.0,0.9,2.8,'arch')
    s.win(Lf,0.75,1.0,0.9,2.8,'arch'); s.win(Rt,0.75,1.0,0.9,2.8,'arch')
    s.win(F,0.25,1.05,4.05,5.95,'arch')
    s.win(Bk,0.25,1.0,4.05,5.95,'arch')
    s.win(F,0.75,1.05,4.05,5.95,'arch')
    s.win(Bk,0.75,1.0,4.05,5.95,'arch')
    s.win(Lf,0.25,1.0,4.05,5.95,'arch'); s.win(Rt,0.25,1.0,4.05,5.95,'arch')
    s.win(Lf,0.75,1.0,4.05,5.95,'arch'); s.win(Rt,0.75,1.0,4.05,5.95,'arch')
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,EAVE-0.45,EAVE,mat='trim',off=0.09)  # cornice/eave band
    s.band(-W2,W2,-D2,D2,0.0,0.55,mat='trim',off=0.07)  # foundation/watertable
    s.band(-W2,W2,-D2,D2,3.5,3.75,mat='trim',off=0.05)  # stringcourse
    s.prism([(-2.55,D2),(2.55,D2),(2.55,D2+1.9),(-2.55,D2+1.9)],2.95,3.18,mat='roof',cap='roof')  # porch roof
    s.prism([(-2.55,D2),(2.55,D2),(2.55,D2+1.9),(-2.55,D2+1.9)],0.25,0.45,mat='trim',cap='trim')  # porch deck
    s.column(-2.3,D2+1.65,0.45,2.95,0.12)
    s.column(0,D2+1.65,0.45,2.95,0.12)
    s.column(2.3,D2+1.65,0.45,2.95,0.12)
    s.dormer(-2.3,D2*0.55,'N',EAVE+0.25,w=1.15,h=1.35,depth=1.25)
    s.dormer(2.3,D2*0.55,'N',EAVE+0.25,w=1.15,h=1.35,depth=1.25)
    s.steps(F,0.5,w=2.3,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.8m/total 11.0m from nomination stories/form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
