#!/usr/bin/env python3
"""Jones County Courthouse and Confederate Monument at Ellisville (94001307), Bounded by Court, Holly, Calhoun and Ivy Sts., Ellisville.
Evidence: 1908 two-story Classical Revival courthouse, beige brick, stone columns, glazed white terra-cotta trim, square plan, low hipped roof hidden by parapet, west tetrastyle two-story Ionic portico with balcony/pediment/cartouche 1908/anthemion, entablature/frieze, central double-leaf entrance/transom, 1/1 sash, north/south distyle-in-antis Ionic porticos/balconies, rear east seven windows per floor, corner pilasters/terra-cotta capitals, belt course/plaques. Confederate monument on west lawn: marble soldier on pedestal/tempietto of four Tuscan columns/stepped granite base (modelled simplified west of portico).
MATCH: Score 103.5 point-in-footprint, named 'Jones County Courthouse', 985.0m2, 36.5x28.3m.
Frame: u width 28.3m at 90deg, v depth 36.5m, front facade at +v.
Anchor = footprint ring vertex-mean, never NRHP point. No procedural generator;
explicit dimensions from evidence above. Status held awaiting independent judge."""
import math, sys
from pathlib import Path
REF="94001307"; NAME="Jones County Courthouse and Confederate Monument at Ellisville"; GERS="47c61e8d-c080-42f1-94e4-7d18ed74aa65"
ANG=90; EAVE=10.6; TOTAL=13.4; W=28.3; D=36.5
WALL=[0.78, 0.7, 0.56, 1]; ROOF=[0.45, 0.46, 0.48, 1]; ACCENT=[0.9, 0.88, 0.83, 1]; TEXTURE="brick"
ANCHOR=(-89.19526215, 31.60424493)
FOOTPRINTS=[
 {
  "gersId": "47c61e8d-c080-42f1-94e4-7d18ed74aa65",
  "version": 2,
  "outline": [
   [
    -89.1953684,
    31.604246
   ],
   [
    -89.1954178,
    31.6041723
   ],
   [
    -89.1952578,
    31.6040947
   ],
   [
    -89.1951043,
    31.6040201
   ],
   [
    -89.1949566,
    31.6042409
   ],
   [
    -89.1951119,
    31.6043163
   ],
   [
    -89.1952659,
    31.604391
   ],
   [
    -89.1953102,
    31.6043247
   ],
   [
    -89.195336,
    31.6043372
   ],
   [
    -89.1953647,
    31.6042945
   ],
   [
    -89.1953901,
    31.6042565
   ],
   [
    -89.1953684,
    31.604246
   ]
  ]
 }
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000c000000002b76ea804c56c023bda8ddaf9a3f409a03a9b9814c56c02ba62d09ab9a3f407d52921a7f4c56c0db2f44f3a59a3f40c6f3be967c4c56c06ca0af0fa19a3f40eb483f2b7a4c56c0d6671888af9a3f40de639fb67c4c56c092f01879b49a3f4089a18b3c7f4c56c02aff5a5eb99a3f40d0645af67f4c56c03eaa0606b59a3f40d0ee9062804c56c097c1bdd7b59a3f40be52f1da804c56c016a75a0bb39a3f40945d7a45814c56c03be5d18db09a3f40002b76ea804c56c023bda8ddaf9a3f40",-89.19526215,31.60424493)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # STAGE1
    s.box(-W2,W2,-D2+4,D2-4.5,0,1.2,mat='trim')
    s.walls(-W2,W2,-D2+4,D2-4.5,1.2,EAVE)
    s.roof_hip(-W2,W2,-D2+4,D2-4.5,EAVE,TOTAL,6.0,over=.4)
    s.box(-W2,W2,-D2+4,D2-4.5,10.6,11.3,mat='wall')     # parapet
    # STAGE2
    Lf=((-W2,-D2+4),(-W2,D2-4.5)); Rt=((W2,D2-4.5),(W2,-D2+4)); Bk=((W2,-D2+4),(-W2,-D2+4))
    Fm=((-W2,D2-4.5),(W2,D2-4.5))
    for t in (.14,.3,.7,.86):
        s.win(Fm,t,1.25,2.0,5.0); s.win(Fm,t,1.25,6.4,9.6)
    s.win(Fm,.5,2.0,1.2,4.6,'door'); s.win(Fm,.5,1.5,6.2,9.6,'door')
    for seg in (Lf,Rt):
        for t in (.2,.4,.6,.8):
            s.win(seg,t,1.2,2.0,5.0); s.win(seg,t,1.2,6.4,9.6)
    for i in range(7):
        t=.1+i*.133
        s.win(Bk,t,1.2,2.0,5.0); s.win(Bk,t,1.2,6.4,9.6)
    # STAGE3
    s.box(-7.5,7.5,D2-4.5,D2,5.9,6.2,mat='trim')        # portico balcony
    s.box(-7.5,7.5,D2-4.5,D2,10.2,10.7,mat='trim')
    s.pyramid(0,D2-2.2,8.2,3.0,10.7,12.9,mat='trim')    # pediment mass
    for u in (-6.6,-2.2,2.2,6.6): s.column(u,D2-.6,1.2,10.2,.34)
    s.rail(((-7.2,D2-.45),(7.2,D2-.45)),6.2,7.15,n=13)
    for u in (-W2-.01,W2+.01):
        pass
    s.band(-W2,W2,-D2+4,D2-4.5,5.65,6.0,mat='trim',off=.09)
    s.band(-W2,W2,-D2+4,D2-4.5,9.95,10.6,mat='trim',off=.1)
    # Confederate monument, simplified, west lawn
    s.box(-3.2,3.2,D2+7,D2+13.4,0,.7,mat='trim')
    s.box(-2.2,2.2,D2+8,D2+12.4,.7,1.4,mat='trim')
    for u,v in ((-1.7,D2+8.7),(1.7,D2+8.7),(-1.7,D2+11.7),(1.7,D2+11.7)):
        s.column(u,v,1.4,5.6,.2)
    s.pyramid(0,D2+10.2,2.6,2.6,5.6,7.0,mat='trim')
    s.box(-.55,.55,D2+9.65,D2+10.75,1.4,4.6,mat='trim')
    s.cyl(0,D2+10.2,.34,4.6,6.3,mat='trim',seg=8)
    s.steps(Fm,.5,w=4.0,top=1.2,n=4)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 10.6m/total 13.4m from nomination form/photo proportion/footprint; Overture height not relied on.",photo_credit="NRHP nomination Text/Photos PDF (see README evidence label)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
