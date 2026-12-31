#!/usr/bin/env python3
"""Woolworth Building (09000110), 207 Yazoo Ave., Clarksdale.
Evidence: 1955 two-story buff/blond brick International Style store, flat composition roof, precast coping, 75-ft glass/aluminum storefront on east-facing front facade, red brick accents, terrazzo entrances, two aluminum columns, cantilevered metal canopy, second-story horizontal steel window band front/side, north side three steel windows, alley elevation red brick, second-floor rear stockroom 40x140 ft; plan dimension 140 ft deep.
MATCH: Primary fragment score 33.3, dist 6.7m, only 180.2m2: far too small alone for 75-ft front/140-ft-deep store. Footprint is fragmented/merged: east front fragment plus west block named 'Carnegie Public Library of Clarksdale' (1461.3m2) listed as secondary FOOTPRINT; documented 22.9x42.7m mass modelled extending west from the front fragment. Southern 307/250m2 fragments rejected as neighbouring storefronts.
Frame: u width 22.9m at -90deg, v depth 42.7m, front facade at +v.
Anchor = footprint ring vertex-mean, never NRHP point. No procedural generator;
explicit dimensions from evidence above. Status held; stage-5 fix round pending re-judge."""
import math, sys
from pathlib import Path
REF="09000110"; NAME="Woolworth Building"; GERS="854362b7-6f11-4369-9996-9472d6472e5d"
ANG=-90; EAVE=7.6; TOTAL=8.2; W=22.9; D=42.7
WALL=[0.78, 0.7, 0.58, 1]; ROOF=[0.42, 0.42, 0.43, 1]; ACCENT=[0.55, 0.3, 0.24, 1]; TEXTURE="brick"
ANCHOR=(-90.57428018, 34.20373703)
FOOTPRINTS=[
 {
  "gersId": "854362b7-6f11-4369-9996-9472d6472e5d",
  "version": 4,
  "outline": [
   [
    -90.5741736,
    34.2037132
   ],
   [
    -90.574206,
    34.2038208
   ],
   [
    -90.5742835,
    34.2038048
   ],
   [
    -90.5742761,
    34.2037803
   ],
   [
    -90.5743816,
    34.2037586
   ],
   [
    -90.574355,
    34.2036702
   ],
   [
    -90.5742898,
    34.2036837
   ],
   [
    -90.5743005,
    34.2037191
   ],
   [
    -90.5742724,
    34.2037249
   ],
   [
    -90.5742633,
    34.2036947
   ],
   [
    -90.5741736,
    34.2037132
   ]
  ]
 },
 {
  "gersId": "ee9b9409-5316-4543-ae51-0245d9188580",
  "version": 4,
  "outline": [
   [
    -90.5748352,
    34.2039005
   ],
   [
    -90.5750589,
    34.2038511
   ],
   [
    -90.5750391,
    34.2037898
   ],
   [
    -90.575016,
    34.2037183
   ],
   [
    -90.5750555,
    34.2037099
   ],
   [
    -90.5750425,
    34.203668
   ],
   [
    -90.5749713,
    34.2034386
   ],
   [
    -90.5746362,
    34.2035097
   ],
   [
    -90.5746955,
    34.2037008
   ],
   [
    -90.5746784,
    34.2037044
   ],
   [
    -90.5747033,
    34.2037847
   ],
   [
    -90.5747261,
    34.2037799
   ],
   [
    -90.574753,
    34.2038632
   ],
   [
    -90.5747263,
    34.2038692
   ],
   [
    -90.5747413,
    34.2039156
   ],
   [
    -90.5747694,
    34.2039094
   ],
   [
    -90.5747793,
    34.20394
   ],
   [
    -90.5748434,
    34.2039258
   ],
   [
    -90.5748352,
    34.2039005
   ]
  ]
 }
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b000000808ea042bfa456c0bbe12d46131a4140b0ca85cabfa456c04e1fcbcc161a41407ac8940fc1a456c048629346161a4140f7178bf0c0a456c0d7080e79151a414025db0aabc2a456c0aea305c3141a4140d252793bc2a456c0bb1578dd111a41404a5b012ac1a456c0381db74e121a4140e564e256c1a456c00809ac77131a4140b53f06e1c0a456c0c07053a8131a4140c132dbbac0a456c02c6ffdaa121a4140808ea042bfa456c0bbe12d46131a4140",-90.57428018,34.20373703)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-W2,W2,-37.7,5,0,EAVE)
    s.box(-W2,W2,-37.7,5,EAVE,TOTAL,mat='wall')
    Lf=((-W2,-37.7),(-W2,5)); Rt=((W2,5),(W2,-37.7)); Bk=((W2,-37.7),(-W2,-37.7))
    Fm=((-W2,5),(W2,5))
    for t in (.13,.32,.68,.87): s.win(Fm,t,4.1,.12,3.85,mat='roof')  # 75-ft glass storefront
    s.win(Fm,.5,2.6,0,3.85,'door')
    for u in (-3.85,3.85): s.column(u,5.18,0,3.95,.19,mat='trim')  # two aluminum columns
    s.box(-W2+1,W2-1,5,5.18,5.02,7.08,mat='roof')   # horizontal steel window band, dark glass
    for i in range(9): s.box(-W2+1.6+i*2.45,(-W2+1.6+i*2.45)+.14,5.18,5.3,5.02,7.08,mat='trim')  # band mullions
    s.box(W2,W2+.18,-32,5,5.02,7.08,mat='roof')     # side steel window band (u+ = north)
    for t in (.25,.5,.75): s.win(((W2+.18,5),(W2+.18,-37.7)),t,1.9,5.02,7.08,mat='trim')
    for t in (.2,.4,.6,.8):
        s.win(Lf,t,1.4,1.4,3.6,mat='roof'); s.win(Lf,t,1.4,5.0,6.8,mat='roof')
        s.win(Bk,t,1.3,1.4,3.6,mat='roof'); s.win(Bk,t,1.3,5.0,6.8,mat='roof')
    s.roof_shed_v(-W2,W2,5,7.85,4.42,3.92,over=.05,mat='accent')  # deeper cantilevered canopy, no posts
    s.box(-W2,W2,5,5.2,4.45,5.0,mat='trim')         # sign band (lettering not modelled)
    s.band(-W2,W2,-37.7,5,7.3,7.6,mat='trim',off=.08)
    s.band(-W2,W2,-37.7,5,7.6,8.2,mat='trim',off=.15)  # precast coping
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.6m/total 8.2m from nomination form/photo proportion/footprint; Overture height not relied on.",photo_credit="NRHP nomination Text/Photos PDF (see README evidence label)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
