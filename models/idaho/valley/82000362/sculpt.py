#!/usr/bin/env python3
"""Hill, Matt N., Homestead Barn (82000362), SE of McCall, McCall, Idaho.
Evidence read/viewed: Frame basilica-plan barn 50x60 ft: 15-ft aisles either side of 20-ft centre nave, steeply sloping roof, pointed hay hood on north, corrugated metal replacing shingles, rock foundation, two windows east and three west (boarded), painted red. Photos (NE/SW): very steep metal roof planes down to low aisle eaves, horizontal siding, gable-end doors.
MATCH: Chosen top candidate score 34.2, dist 5.8 m, area 335.7 m2, 17.3x19.3 m vs documented 15.2x18.3 m; margin over next (23.3, a small 58.5 m2 outbuilding, rejected on size).
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 0 deg, W=17.3m D=19.3m (documented/footprint dimensions above).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="82000362"; NAME='Hill, Matt N., Homestead Barn'; GERS="1bc9168f-3c57-4aef-9292-833bbc65e447"
ANG=0; EAVE=2.4; TOTAL=8.6; W=15.2; D=18.3  # Stage-5: documented 50x60ft inset in oversize outline
WALL=[0.55, 0.16, 0.12, 1]; ROOF=[0.38, 0.36, 0.35, 1]; ACCENT=[0.3, 0.2, 0.15, 1]; TEXTURE="clapboard"
ANCHOR=(-116.058114,44.883708999999996)
FOOTPRINTS=[
 {'gersId': '1bc9168f-3c57-4aef-9292-833bbc65e447', 'version': 4, 'outline': [[-116.058202, 44.883639], [-116.057982, 44.883639], [-116.057982, 44.883814], [-116.058202, 44.883814], [-116.058202, 44.883639]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import P, UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000f4a3e194b9035dc02e3c2f151b7146406d7022fab5035dc02e3c2f151b7146406d7022fab5035dc09cdf30d120714640f4a3e194b9035dc09cdf30d120714640f4a3e194b9035dc02e3c2f151b714640",-116.058114,44.883708999999996)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
def build():
    s=UVSculptor(PTS,T,_th); s.B.c=tuple(T(0,0))
    # Stage-5 basilica section: 20ft nave (u -3.05..3.05) breaks roof at
    # 5.6m; 15ft aisle slopes fall to 2.4m eaves. Pointed north hay hood.
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    for i in range(6):
     a=-D2-0.3+(D+0.6)*i/6; b=-D2-0.3+(D+0.6)*(i+1)/6
     s.B.roof_quad('roof',(s.T(3.05,a),5.6),(s.T(3.05,b),5.6),(s.T(W2+0.3,b),EAVE),(s.T(W2+0.3,a),EAVE))  # east aisle slope panels
    for v in (-D2,D2): s.B.g.triangle('wall',P(s.T(3.05,v),5.6),P(s.T(W2,v),EAVE),P(s.T(3.05,v),EAVE))
    s.roof_shed_u(-W2,-3.05,-D2,D2,EAVE,5.6,over=0.3)  # west aisle slope
    s.roof_gable(-3.05,3.05,-D2,D2,5.6,TOTAL,axis='v',over=0.3)  # nave roof
    for t in (0.35,0.65): s.win(((W2,-D2),(W2,D2)),t,0.9,1.0,2.1,mat='roof')
    for t in (0.25,0.5,0.75): s.win(((-W2,D2),(-W2,-D2)),t,0.9,1.0,2.1,mat='roof')
    s.win(((-W2,-D2),(W2,-D2)),0.5,3.2,0.1,2.3,'door')
    s.win(((-W2,D2),(W2,D2)),0.5,3.2,0.1,2.3,'door')
    s.box(-0.8,0.8,D2-0.25,D2+0.6,5.85,7.2,mat='accent')  # hood body seated in gable
    s.roof_gable(-1.05,1.05,D2-0.35,D2+1.0,7.15,8.55,axis='v',over=0.08,gable='accent')  # pointed hood
    s.band(-W2,W2,-D2,D2,0.0,0.45,mat='roof')  # rock foundation
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 2.4m/total 8.6m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
