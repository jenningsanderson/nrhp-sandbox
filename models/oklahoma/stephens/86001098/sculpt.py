#!/usr/bin/env python3
"""Johnson Hotel and Boarding House (86001098), 314 W. Mulberry, Duncan.
Evidence read/viewed: NPS nomination Text Section 7/description + Photos PDF (cache-ok3-2). 1934 Johnson Hotel/Boarding House, rectangular detached wood-frame two-story, gabled composition-shingle roof, clapboard, north front two-story porch on square wood columns, identical floors: two 1/1 windows flanking central panel door each floor; west six 1/1 (three/floor) + seventh, east paired+singles, rear enclosed/partial porches, exposed rafter eaves. Photo viewed: gabled front, two-story porch.
MATCH: Score 90.0 point-in-footprint dist 0 area 137 m2 bbox 16.4x8.4 m; identity confident.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 86.5deg, u -8.2..8.2 m, v -4.2..4.2 m; F=+v Bk=-v Lf=-u Rt=+u.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="86001098"; NAME="Johnson Hotel and Boarding House"; GERS="2ca08cd3-b49b-43f4-84b3-6d47d8df38e4"
ANG=86.52; EAVE=6.1; TOTAL=8.4; W=16.4; D=8.4
U0=-8.18; U1=8.18; V0=-4.18; V1=4.18
WALL=[0.82, 0.78, 0.7, 1]; ROOF=[0.34, 0.32, 0.31, 1]; ACCENT=[0.3, 0.28, 0.26, 1]; TEXTURE="clapboard"
ANCHOR=(-97.95149292,34.49509965)
FOOTPRINTS=[
 {'gersId': '2ca08cd3-b49b-43f4-84b3-6d47d8df38e4', 'version': 4, 'outline': [[-97.951533, 34.4951757], [-97.9515437, 34.4950281], [-97.9514529, 34.4950236], [-97.9514421, 34.4951712], [-97.951533, 34.4951757]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000002504abeae57c58c00fa3d6ea613f4140c00d8c17e67c58c0ee0cae145d3f4140cd4bb49ae47c58c0c55feeee5c3f414067e2676de47c58c0e6f516c5613f41402504abeae57c58c00fa3d6ea613f4140",-97.95149292,34.49509965)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V1),(U0,V0)); Rt=((U1,V0),(U1,V1))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(U0,U1-2.0,V0,V1,0,6.1)
    s.roof_gable(U0,U1-2.0,V0,V1,6.1,8.4,axis='u',over=0.45)
    s.win(Rt,0.24,0.95,1.15,3.0); s.win(Rt,0.76,0.95,1.15,3.0)
    s.win(Rt,0.24,0.95,4.15,6.0); s.win(Rt,0.76,0.95,4.15,6.0)
    s.win(Rt,0.5,1.15,0.2,2.75,'door'); s.win(Rt,0.5,1.15,3.25,5.8,'door')
    for t in (0.16,0.42,0.68,0.9):
        s.win(F,t,0.9,1.15,3.0); s.win(F,t,0.9,4.15,6.0)
        s.win(Bk,t,0.9,1.15,3.0); s.win(Bk,t,0.9,4.15,6.0)
    s.win(Lf,0.5,1.1,0.2,2.75,'door'); s.win(Lf,0.28,0.9,4.15,6.0); s.win(Lf,0.72,0.9,4.15,6.0)
    for lvl in (3.05,6.05):
        s.box(U1-2.0,U1,V0,V1,lvl-0.18,lvl,mat='trim')
    for v in (V0+0.35,0,V1-0.35):
        s.column(U1-0.3,v,0,3.05,0.13); s.column(U1-0.3,v,3.05,6.05,0.13)
    s.rail(((U1-0.3,V0+0.2),(U1-0.3,V1-0.2)),3.05,3.95,n=9)
    s.roof_shed_u(U1-2.0,U1+0.25,V0-0.2,V1+0.2,6.55,6.15,over=0.1)
    s.steps(Rt,0.5,w=2.0,top=0.35,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.1m/total 8.4m from nomination description + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
