#!/usr/bin/env python3
"""Vernal Presbyterian Church (02001389), 455 McInnis-Vernal Rd., Lucedale.
Evidence: 1906-08 one-story vernacular Gothic Revival frame church, white lap siding, steep 18/12 composition-shingle gable-front roof, south foyer tower ~55ft with open belfry and steep steeple to ~65ft, double entry flanked by two Gothic-arch 2/2 colored-glass windows, five Gothic windows each east/west sanctuary side, two on north; 1954/1974 Sunday-school/fellowship addition to north is a separate footprint and excluded. Photos 1-3 exterior viewed.
MATCH: Point-in-footprint score 90.0, 11.9x19.4m sanctuary; reject 277.2m2 footprint 16m north as the later Sunday-school/fellowship addition.
Frame: u width 11.9m at 180deg, v depth 19.4m, front facade at +v (unless build() notes otherwise).
Anchor = footprint ring vertex-mean, never NRHP point. No procedural generator;
explicit dimensions from evidence above. Stage-5 fix round addressing independent-judge largest discrepancy; still HELD pending re-judge."""
import math, sys
from pathlib import Path
REF="02001389"; NAME='Vernal Presbyterian Church'; GERS="15170e82-fc4e-438a-bea9-c7c017e5ade6"
ANG=180; EAVE=5.8; TOTAL=19.8; W=11.9; D=19.4
WALL=[0.95, 0.94, 0.9, 1]; ROOF=[0.45, 0.46, 0.47, 1]; ACCENT=[0.25, 0.35, 0.38, 1]; TEXTURE="clapboard"
ANCHOR=(-88.6117746,31.0347613)
FOOTPRINTS=[
 {'gersId': '15170e82-fc4e-438a-bea9-c7c017e5ade6', 'version': 4, 'outline': [[-88.6118345, 31.0346723], [-88.6117102, 31.0346747], [-88.6117147, 31.0348503], [-88.611839, 31.034848], [-88.6118345, 31.0346723]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000002104e44b282756c0bd93aa48e0083f404ce88942262756c0a57fee70e0083f40e0be6955262756c07bc102f3eb083f40b6dac35e282756c0bd546ccceb083f402104e44b282756c0bd93aa48e0083f40",-88.6117746,31.0347613)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage-5: entry moved into narrowed tower front; taller lancets; flared steeple skirt.
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_gable(-W2,W2,-D2,D2,EAVE,10.8,axis='v',over=0.35)
    s.walls(-1.35,1.35,D2-0.2,D2+1.35,0,12.6)                # narrowed foyer tower
    s.pyramid(0,D2+0.55,1.85,1.45,14.85,15.65)               # flared steeple skirt
    s.pyramid(0,D2+0.55,1.12,0.88,15.55,TOTAL)               # slim spire
    for seg in (Lf,Rt):
        for t in (0.14,0.32,0.5,0.68,0.86): s.win(seg,t,0.95,1.3,5.3,'gothic')
    for t in (0.16,0.84): s.win(F,t,0.95,1.4,5.2,'gothic')
    for t in (0.3,0.7): s.win(Bk,t,0.95,1.4,5.2,'gothic')
    Tf=((-1.35,D2+1.37),(1.35,D2+1.37))
    s.win(Tf,0.5,1.6,0.15,2.95,'door')                       # double entry in tower base
    s.win(Tf,0.5,0.6,7.4,9.6,'gothic')
    s.box(-1.55,1.55,D2-0.4,D2+1.55,12.6,13.0,mat='trim')    # belfry floor/cornice
    for u in (-1.3,1.3):
        for v in (D2-0.15,D2+1.25): s.column(u,v,13.0,15.1,0.13)
    s.rail(((-1.45,D2+1.4),(1.45,D2+1.4)),13.0,13.95,n=7)
    s.rail(((-1.45,D2-0.3),(-1.45,D2+1.4)),13.0,13.95,n=5)
    s.rail(((1.45,D2+1.4),(1.45,D2-0.3)),13.0,13.95,n=5)
    s.band(-W2,W2,-D2,D2,5.45,5.8,mat='trim',off=0.06)
    s.steps(Tf,0.5,w=2.2,top=0.55,n=4)
    s.column(0,D2+0.55,TOTAL-0.4,TOTAL+0.7,0.05,mat='accent')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.8m/total 19.8m from nomination form/photo proportion/footprint; Overture height not relied on.",photo_credit="NRHP nomination Text/Photos PDF (see README evidence label)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
