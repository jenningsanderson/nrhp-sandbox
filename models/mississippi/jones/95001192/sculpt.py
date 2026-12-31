#!/usr/bin/env python3
"""New Orleans and Northeastern Railroad Depot (95001192), Maple St., Laurel.
Evidence: 1913 one-story rectangular brick Craftsman depot, multi-hipped asphalt roof, two shed dormers west slope, overhanging eaves/beaded board/knee braces, west main facade fourteen bays with paired 2/1 sash, freight doors, observation bay window, asterisk-pattern square windows, concrete lintels/sills, east elevation similar with rectangular addition, north three asterisk windows, south two 2/1 windows.
MATCH: Corrected match: nearest/form/name convergence, score 21.8, dist 18.2m, 915.6m2, 65.8x13.9m, named 'Laurel'. Higher-score road-name candidates rejected: Scotsman General Store 268m, 320 Fifth Street 209.3m, Post Office 298.8m. Assumptive flagged.
Frame: u width 65.8m at 60deg, v depth 13.9m, front facade at +v.
Anchor = footprint ring vertex-mean, never NRHP point. No procedural generator;
explicit dimensions from evidence above. Status held awaiting independent judge."""
import math, sys
from pathlib import Path
REF="95001192"; NAME="New Orleans and Northeastern Railroad Depot"; GERS="fc626a4a-d8a2-4fb3-95f2-eafa5748d566"
ANG=60; EAVE=4.8; TOTAL=7.6; W=65.8; D=13.9
WALL=[0.56, 0.34, 0.26, 1]; ROOF=[0.4, 0.4, 0.42, 1]; ACCENT=[0.84, 0.8, 0.72, 1]; TEXTURE="brick"
ANCHOR=(-89.12803015, 31.6923359)
FOOTPRINTS=[
 {
  "gersId": "fc626a4a-d8a2-4fb3-95f2-eafa5748d566",
  "version": 3,
  "outline": [
   [
    -89.1278964,
    31.6926158
   ],
   [
    -89.1282859,
    31.6921263
   ],
   [
    -89.1281639,
    31.692056
   ],
   [
    -89.1277744,
    31.6925455
   ],
   [
    -89.1278964,
    31.6926158
   ]
  ]
 }
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000acd161742f4856c060b1e1444fb13f406d4210d6354856c095336f302fb13f40c8c15bd6334856c02600ff942ab13f400751ad742d4856c0f27d71a94ab13f40acd161742f4856c060b1e1444fb13f40",-89.12803015,31.6923359)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # STAGE1
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_hip(-W2,W2,-D2,D2,EAVE,TOTAL,6.5,over=.75)
    s.walls(-8,8,-D2-3.2,-D2,0,4.2)             # east rectangular addition
    s.roof_hip(-8,8,-D2-3.2,-D2,4.2,5.8,2.4,over=.35)
    # STAGE2
    for i in range(14):
        t=.045+i*.07
        if i in (3,10): s.win(F,t,2.7,0,3.8,'door')
        elif i==7: s.win(F,t,1.0,2.6,3.9)
        else: s.win(F,t,1.35,1.2,3.9)
    for i in range(11): s.win(Bk,.07+i*.086,1.25,1.2,3.9)
    for t in (.3,.5,.7): s.win(Rt,t,.85,2.6,3.9)
    for t in (.35,.65): s.win(Lf,t,1.1,1.2,3.9)
    # STAGE3
    s.cyl(4.6,D2+.7,2.5,0,4.3,mat='wall',seg=8)         # observation bay
    s.cone(4.6,D2+.7,2.9,4.3,5.6,mat='roof',seg=8)
    for u in (-16,16): s.dormer(u,D2-1.6,'S',5.7,w=2.6,h=1.25,depth=1.7)
    s.brackets(F,4.65,n=21)
    s.band(-W2,W2,-D2,D2,4.45,4.8,mat='trim',off=.07)
    s.chimney(-22,0,6.4,8.2,.7); s.chimney(24,0,6.4,8.2,.7)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.8m/total 7.6m from nomination form/photo proportion/footprint; Overture height not relied on.",photo_credit="NRHP nomination Text/Photos PDF (see README evidence label)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
