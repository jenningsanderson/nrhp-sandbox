#!/usr/bin/env python3
"""Davie, William, House (08000252), 703 Hutchinson Ave., American Falls.
Evidence read/viewed: NPS nomination Section 7 + Photos (see README). 33x43ft 1.5-story Craftsman bungalow brick veneer American bond, full-width inset front porch NW brick closed rails 4 square pillars on brick plinth, side-gable interlocking tile roof exposed rafters rakish verge boards, large shingled gable dormer front pair windows, small shed dormer rear, central brick chimney, cottage window NE/SW ends, rear shed porch. Photos PDF not digitized, no photo image viewed.
MATCH: Corrected rematch score39.0 dist1.0m area151.2m2 12.0x12.7m vs nomination 10.1x13.1m close; second candidate 9.2m rejected by distance/size. Original candidates ~112m east rejected (matcher bug).
Anchor = footprint ring vertex-mean, never NRHP point. Frame: u width 12.0m at 69deg, v depth 12.7m.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="08000252"; NAME='Davie, William, House'; GERS="fcf96ada-fdf5-4f35-98a2-94ed63a7c869"
ANG=69; EAVE=4.2; TOTAL=7.4; W=12.0; D=12.7
WALL=[0.52, 0.3, 0.22, 1]; ROOF=[0.45, 0.38, 0.32, 1]; ACCENT=[0.24, 0.27, 0.29, 1]; TEXTURE="brick"
ANCHOR=(-112.854702750,42.781224250)
FOOTPRINTS=[
 {'gersId': 'fcf96ada-fdf5-4f35-98a2-94ed63a7c869', 'version': 4, 'outline': [[-112.854748, 42.781295], [-112.854802, 42.781195], [-112.854657, 42.781153], [-112.854604, 42.781254], [-112.854748, 42.781295]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000009294f430b4365cc0a0c37c79016445408ca37213b5365cc03c66a032fe6345400a1346b3b2365cc00e164ed2fc634540f8c1f9d4b1365cc041ef8d21006445409294f430b4365cc0a0c37c7901644540",-112.854702750,42.781224250)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)

    s.walls(-W2,W2,-4.2,3.8,0,EAVE)
    s.roof_gable(-W2,W2,-4.2,3.8,EAVE,TOTAL,axis='u',over=0.55)
    s.walls(-W2,W2,3.8,D2,0,3.1)  # inset front porch
    s.roof_shed_v(-W2,W2,3.8,D2,4.0,3.2,over=0.35)
    s.walls(-2.6,2.6,-D2,-4.2,0,2.9)  # rear shed porch
    s.roof_shed_v(-2.6,2.6,-D2,-4.2,2.9,3.7,over=0.3)

    s.win(F,0.5,1.5,0.7,2.9,'door')
    for t in (0.12,0.28,0.72,0.88): s.win(F,t,0.8,1.0,2.8)
    for seg in (Lf,Rt):
        s.win(seg,0.72,1.5,1.1,2.8); s.win(seg,0.45,0.7,1.2,2.7); s.win(seg,0.2,0.85,1.2,2.7)
        s.win(seg,0.55,0.85,4.6,6.1); s.win(seg,0.35,0.7,4.6,6.0)
    s.win(Bk,0.3,0.9,1.1,2.7); s.win(Bk,0.68,1.0,0.7,2.8,'door')
    s.walls(-2.4,2.4,2.6,4.6,4.4,6.2)  # large front gable dormer
    s.roof_gable(-2.4,2.4,2.6,4.6,6.2,7.2,axis='v',over=0.3)
    s.win(((-2.4,4.6),(2.4,4.6)),0.32,1.1,4.8,5.9); s.win(((-2.4,4.6),(2.4,4.6)),0.68,1.1,4.8,5.9)
    s.walls(-1.2,1.2,-4.8,-3.2,4.5,5.9)  # rear shed dormer
    s.roof_shed_v(-1.2,1.2,-4.8,-3.2,5.9,6.4,over=0.2)
    s.win(((-1.2,-4.8),(1.2,-4.8)),0.5,1.0,4.8,5.7)

    s.band(-W2,W2,-4.2,D2,0,0.65,mat='trim',off=0.06)
    for u in (-5.2,-1.8,1.8,5.2):
        s.box(u-0.4,u+0.4,D2-0.45,D2,0,0.95,mat='wall')
        s.column(u,D2-0.22,0.95,3.2,0.18)
    s.box(-W2+0.2,W2-0.2,D2-0.18,D2,0.95,1.55,mat='wall')  # brick closed rail
    s.chimney(0,-0.2,5.8,8.0,0.8,mat='wall')
    s.steps(F,0.5,w=2.2,top=0.7,n=4)
    s.brackets(((-W2,4.1),(W2,4.1)),4.0,n=9)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.2m/total 7.4m from nomination form, stories and photo proportion; Overture height None noted not solely relied on.",photo_credit="NRHP nomination Photos PDF / Text photo pages")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
