#!/usr/bin/env python3
"""Odd Fellows Hall (78001079), 516 Main St., Salmon, Idaho.
Evidence read/viewed: NPS nomination Section 7 text + Photos PDF (cache-tranche1-1).
1874 two-story Greek Revival frame hall, lodge upstairs/store down, gable returns, 1888 wood front mimicking cast iron, Ionic pilasters, inset double doors, balcony. Photo front from west: steep front gable, two tall upper windows, balcony, storefronts flanking doors. Signage not modelled.
MATCH: Chosen top candidate 71dfe25e (440.4 m2, 1.1 m): SE neighbour in the Main St row, consistent with 516 Main St SE of 510-514; square outline is a merged envelope (frame hall + rear/adjacent), narrow 10.6 m-front hall modelled in its SE half, steep front gable/balcony kept. Duplicate claim by 82000352 (200 Main St, NW end of commercial row) rejected by address - 71dfe25e belongs to 516 Main. Merged-envelope flagged. Re-root fix 2026-12-30: previous footprint was selected from buggy match candidates (~80-140 m SE of the NRHP point); corrected match data (true score/distM) used here. Chosen GERS `71dfe25e-1431-4754-ba1e-14e02317268f` v1, score 38.9, dist 1.1 m, area 440.4 m2, Overture release 2026-12-16.0. Anchor = footprint ring vertex-mean (-113.892986050, 45.175589850), never the NRHP point.
Frame: u width 10.6m at 152deg, v depth 21.6m, front facade at +v; model centre offset OU=-5.0 OV=0.0 within footprint envelope.
Anchor = footprint ring vertex-mean (-113.892986050, 45.175589850), never the NRHP point.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="78001079"; NAME="Odd Fellows Hall"; GERS="71dfe25e-1431-4754-ba1e-14e02317268f"
ANG=152; EAVE=6.4; TOTAL=9.2; W=10.6; D=21.6
WALL=[0.93, 0.91, 0.86, 1]; ROOF=[0.45, 0.44, 0.43, 1]; ACCENT=[0.85, 0.82, 0.76, 1]; TEXTURE="clapboard"
ANCHOR=(-113.892986050,45.175589850)
FOOTPRINTS=[
 {'gersId': '71dfe25e-1431-4754-ba1e-14e02317268f', 'version': 1, 'outline': [[-113.893035, 45.1757192], [-113.8931664, 45.1755478], [-113.8929371, 45.1754605], [-113.8928057, 45.1756319], [-113.893035, 45.1757192]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000bccb457c27795cc0c0a37cf77d964640b57867a329795cc03ff1ad5978964640a578a6e125795cc0b29e5a7d75964640accb84ba23795cc03251291b7b964640bccb457c27795cc0c0a37cf77d964640",-113.892986050,45.175589850)
T,_th=uv_transform(ANG)
OU=-5.0; OV=0.0  # model centre offset within footprint envelope (m, u/v)
_T=T; T=lambda u,v,_T=_T: _T(u+OU,v+OV)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_gable(-W2,W2,-D2,D2,EAVE,TOTAL,axis='v',over=0.35)
    for t in (0.22,0.78): s.win(F,t,1.25,3.9,5.9)
    for t in (0.2,0.8): s.win(F,t,2.0,0.65,2.95)
    s.win(F,0.5,1.7,0.15,2.9,'door')
    for t in (0.25,0.5,0.75):
        s.win(Lf,t,0.95,1.1,2.8); s.win(Rt,t,0.95,1.1,2.8)
        s.win(Lf,t,0.95,4.0,5.8); s.win(Rt,t,0.95,4.0,5.8)
    s.box(-W2,W2,D2,D2+0.85,3.25,3.45,mat='trim')
    s.rail(((-W2,D2+0.82),(W2,D2+0.82)),3.45,4.35,n=15)
    for u in (-W2+0.25,-W2*0.36,W2*0.36,W2-0.25):
        s.box(u-0.16,u+0.16,D2,D2+0.22,0.15,3.3,mat='trim')
    s.band(-W2,W2,-D2,D2,3.18,3.42,mat='trim',off=0.08)
    s.band(-W2,W2,-D2,D2,EAVE-0.35,EAVE,mat='trim',off=0.08)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.4m/total 9.2m from nomination form + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
