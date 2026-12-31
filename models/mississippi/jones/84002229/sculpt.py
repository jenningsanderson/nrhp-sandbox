#!/usr/bin/env python3
"""Amos Deason House (84002229), 410 N. Deason St., Ellisville.
Evidence: One-story frame Greek Revival, brick pier/infill foundation, hipped roof with central brick chimney, rusticated/notched wood siding resembling stone, full-width recessed gallery breaking forward centre into semi-octagonal bay under smaller hipped roof, molded entablature/cornice, chamfered posts/railing, semi-octagonal entrance vestibule with double-leaf doors/sidelights/panels, five-bay north facade, recessed end bays with side entrances, 9/6 sash, rear board-and-batten, late-19th-c. three-room gabled rear addition.
MATCH: Score 105.2 point-in-footprint, named 'Amos Deason Home', 330.3m2, 21.5x20.6m.
Frame: u width 20.6m at 0deg, v depth 21.5m, front facade at +v.
Anchor = footprint ring vertex-mean, never NRHP point. No procedural generator;
explicit dimensions from evidence above. Status held awaiting independent judge."""
import math, sys
from pathlib import Path
REF="84002229"; NAME="Amos Deason House"; GERS="58d3bfcc-16b0-4919-b87f-1ba49a290b01"
ANG=0; EAVE=4.9; TOTAL=8.2; W=20.6; D=21.5
WALL=[0.84, 0.82, 0.76, 1]; ROOF=[0.42, 0.42, 0.44, 1]; ACCENT=[0.9, 0.88, 0.83, 1]; TEXTURE="wood"
ANCHOR=(-89.19700916, 31.6095769)
FOOTPRINTS=[
 {
  "gersId": "58d3bfcc-16b0-4919-b87f-1ba49a290b01",
  "version": 2,
  "outline": [
   [
    -89.197014,
    31.6096323
   ],
   [
    -89.1970544,
    31.609632
   ],
   [
    -89.1970534,
    31.6095195
   ],
   [
    -89.1971262,
    31.609519
   ],
   [
    -89.1971256,
    31.6094536
   ],
   [
    -89.1969074,
    31.609455
   ],
   [
    -89.1969089,
    31.6096318
   ],
   [
    -89.1969447,
    31.6096316
   ],
   [
    -89.1969587,
    31.6096478
   ],
   [
    -89.1969983,
    31.6096464
   ],
   [
    -89.197014,
    31.6096323
   ]
  ]
 }
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b000000aab69be09b4c56c0d415c7dc109c3f401be20e8a9c4c56c05798bed7109c3f403324dd859c4c56c037c64e78099c3f40d38b35b79d4c56c0664aeb6f099c3f40154db1b49d4c56c0f16db026059c3f40c9d57e219a4c56c039622d3e059c3f40a572c9279a4c56c0039a63d4109c3f40b767f1bd9a4c56c0b09b08d1109c3f4069caa9f89a4c56c00f14d3e0119c3f4087f7c19e9b4c56c0c71f56c9119c3f40aab69be09b4c56c0d415c7dc109c3f40",-89.19700916,31.6095769)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # STAGE1
    s.box(-W2,W2,-D2,D2,0,.8,mat='accent')
    s.walls(-W2,W2,-D2+5,D2-2.6,.8,EAVE)
    s.roof_hip(-W2,W2,-D2+5,D2-2.6,EAVE,TOTAL,4.6,over=.5)
    s.walls(-7,7,-D2,-D2+5,.8,4.4)              # rear gabled addition
    s.roof_gable(-7,7,-D2,-D2+5,4.4,7.0,axis='v',over=.35)
    # STAGE2
    Lf=((-W2,-D2+5),(-W2,D2-2.6)); Rt=((W2,D2-2.6),(W2,-D2+5)); Bk=((7,-D2),(-7,-D2))
    Fm=((-W2,D2-2.6),(W2,D2-2.6))
    for t in (.12,.3,.7,.88): s.win(Fm,t,1.05,1.5,4.0)
    s.win(Fm,.5,1.6,.8,3.7,'door')
    for seg in (Lf,Rt):
        for t in (.3,.6,.85): s.win(seg,t,.95,1.5,4.0)
    for t in (.25,.5,.75): s.win(Bk,t,.95,1.5,3.9)
    # STAGE3
    s.cyl(0,D2-1.2,3.4,.8,4.55,mat='wall',seg=8)        # semi-octagonal vestibule/bay
    s.cone(0,D2-1.2,3.9,4.55,6.1,mat='roof',seg=8)
    s.box(-W2,W2,D2-2.6,D2,4.45,4.75,mat='trim')
    for i in range(8): s.column(-W2+.8+i*(W-1.6)/7,D2-.35,.8,4.45,.11)
    s.rail(((-W2+.5,D2-.3),(W2-.5,D2-.3)),.8,1.75,n=15)
    s.chimney(0,1,7.2,8.9,.8)
    s.band(-W2,W2,-D2+5,D2-2.6,4.55,4.9,mat='trim',off=.08)
    s.steps(((-W2,D2),(W2,D2)),.5,w=2.8,top=.8,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.9m/total 8.2m from nomination form/photo proportion/footprint; Overture height not relied on.",photo_credit="NRHP nomination Text/Photos PDF (see README evidence label)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
