#!/usr/bin/env python3
"""Finstad's Auto Marine Shop (83000906), 3475 Finstad Ln., Ranier.
Evidence: 1911 Finstad's Auto Marine Shop (name in nomination Finsted's): rectangular gable-roofed 1.75-storey concrete-block boat works, 6/6 double-hung windows singly/grouped, large double doorway on alley side; photos show S gable front with large sliding/double door, sign boards above, two upper windows flanking boarded centre, E long side large shop windows + gabled dormer, dark roof. Photos viewed.
MATCH: chosen candidate idx0 score 90.0 dist 0.0m area 218.8m2 margin_vs_other 64.7 sources OpenStreetMap name=None; footprint 15.5x17.4m at 0deg. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u 15.5m at 0deg, v depth 17.4m, centre offset (0.0,0.0).
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="83000906"; NAME="Finstad's Auto Marine Shop"; GERS="c59ee435-f55e-4c7e-b6de-bedcaa841ca6"
ANG=0; EAVE=5.6; TOTAL=8.6; W=15.5; D=17.4; CU=0.0; CV=0.0
WALL=[0.62, 0.6, 0.55, 1]; ROOF=[0.22, 0.22, 0.24, 1]; ACCENT=[0.35, 0.3, 0.25, 1]; TEXTURE="concrete_block"
ANCHOR=(-93.34761995,48.61578470)
FOOTPRINTS=[{'gersId': 'c59ee435-f55e-4c7e-b6de-bedcaa841ca6', 'version': 1, 'outline': [[-93.3475144, 48.6158484], [-93.3476995, 48.6158632], [-93.3477255, 48.615721], [-93.3475404, 48.6157062], [-93.3475144, 48.6158484]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000e6b809ad3d5657c09fa5d01ed44e48407a5567b5405657c0ab67f79ad44e48400e9f7422415657c0ef3a1bf2cf4e48407b02171a3e5657c0e378f475cf4e4840e6b809ad3d5657c09fa5d01ed44e4840",-93.34761995,48.61578470)
_T,_th=uv_transform(ANG)
def T(u,v):
    x,y=_T(u,v); cx,cy=_T(CU,CV); return [x+cx,y+cy]
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE); s.roof_gable(-W2,W2,-D2,D2,EAVE,TOTAL,axis='v',over=0.35)
    # Stage 2: openings/features
    s.win(Bk,0.5,3.4,0.1,3.4,'door'); s.win(Bk,0.82,1.0,1.2,3.0)
    s.win(Bk,0.28,1.0,4.2,5.9); s.win(Bk,0.72,1.0,4.2,5.9); s.win(Bk,0.5,1.2,4.4,6.0)
    for t in (0.2,0.42,0.64,0.86): s.win(Rt,t,1.7,1.0,3.2)
    for t in (0.3,0.6): s.win(Lf,t,1.1,1.2,3.0); s.win(F,t,1.1,1.2,3.0)
    # Stage 3: materials/refinement
    s.box(-2.2,2.2,-D2-0.14,-D2,3.7,4.5,mat='trim'); s.box(-1.4,1.4,-D2-0.14,-D2,6.1,7.0,mat='accent')  # sign boards, lettering not modelled
    s.dormer(W2-0.2,0,'E',5.4,w=2.2,h=1.5,depth=1.6)
    s.band(-W2,W2,-D2,D2,3.55,3.75,mat='trim',off=0.06)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.6m/total 8.6m from nomination form + photo proportion; Overture height None noted not solely relied on.",photo_credit="NRHP nomination Photos/Text PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
