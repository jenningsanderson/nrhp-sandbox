#!/usr/bin/env python3
"""Koski, Charles, Homestead (82000367), SE of McCall, McCall, Idaho.
Evidence read/viewed: Hewn-log two-story home 28x42 ft, 5.5x29 ft porch on east side, eight rooms, doors east and west, sixteen windows, granite rock foundation, asphalt-shingle roof and walls, west porch reduced. Photo: shingled long facade, small gabled entry porch with steps, tall steep shingle roof, brick chimney near ridge, regular sash windows both floors.
MATCH: Chosen point-in-footprint candidate score 90, area 115.8 m2, 8.5x13.6 m vs documented 8.5x12.8 m house (porch within/against footprint). Rejected 372.7 m2 merged block 12.6 m away (barn/complex scale) and small outbuildings.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 0 deg, W=8.5m D=13.6m (documented/footprint dimensions above).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="82000367"; NAME='Koski, Charles, Homestead'; GERS="8ce5611c-05ed-47f8-a4fc-9878222bb036"
ANG=0; EAVE=5.6; TOTAL=8.3; W=8.5; D=13.6
WALL=[0.45, 0.38, 0.3, 1]; ROOF=[0.62, 0.58, 0.5, 1]; ACCENT=[0.55, 0.28, 0.2, 1]; TEXTURE="clapboard"
ANCHOR=(-116.08517979999999,44.887593800000005)
FOOTPRINTS=[
 {'gersId': '8ce5611c-05ed-47f8-a4fc-9878222bb036', 'version': 4, 'outline': [[-116.085223, 44.887643], [-116.085223, 44.88752], [-116.085115, 44.88752], [-116.085115, 44.887643], [-116.085223, 44.887643]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import P, UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000007d772b4b74055dc0fcc22b499e7146407d772b4b74055dc0e1455f419a7146408a592f8672055dc0e1455f419a7146408a592f8672055dc0fcc22b499e7146407d772b4b74055dc0fcc22b499e714640",-116.08517979999999,44.887593800000005)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
def build():
    s=UVSculptor(PTS,T,_th); s.B.c=tuple(T(0,0))
    # Stage-5: east 5.5x29ft porch open bays under full porch roof
    # (deck, posts, shed roof seated on house wall), not a solid block.
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_gable(-W2,W2,-D2,D2,EAVE,TOTAL,axis='v',over=0.35)
    s.box(W2,W2+1.7,-4.42,4.42,0,0.32,mat='trim')  # porch deck
    for i in range(4):
     a=-4.6+9.2*i/4; b=-4.6+9.2*(i+1)/4
     s.B.roof_quad('roof',(s.T(W2-0.15,a),3.15),(s.T(W2-0.15,b),3.15),(s.T(W2+2.0,b),2.6),(s.T(W2+2.0,a),2.6))  # full porch roof panels
    for v in (-4.42,4.42): s.B.g.triangle('wall',P(s.T(W2-0.15,v),3.15),P(s.T(W2+1.85,v),2.62),P(s.T(W2-0.15,v),2.62))
    for v in (-4.25,-2.15,0,2.15,4.25): s.column(W2+1.55,v,0.32,2.68,0.09)
    s.B.c=tuple(T(W2,0))
    s.rail(((W2+1.55,-4.25),(W2+1.55,-0.85)),0.32,1.05,n=7)
    s.rail(((W2+1.55,0.85),(W2+1.55,4.25)),0.32,1.05,n=7)
    s.B.c=tuple(T(0,0))
    s.win(((W2,-D2),(W2,D2)),0.5,1.05,0.32,2.42,'door')  # east door on house wall
    s.win(((-W2,D2),(-W2,-D2)),0.5,1.0,0.25,2.35,'door')
    for t in (0.18,0.82):
     s.win(((W2,-D2),(W2,D2)),t,0.95,0.95,2.45,mat='roof'); s.win(((W2,-D2),(W2,D2)),t,0.85,3.55,4.95,mat='roof')
     s.win(((-W2,D2),(-W2,-D2)),t,0.95,0.95,2.45,mat='roof'); s.win(((-W2,D2),(-W2,-D2)),t,0.85,3.55,4.95,mat='roof')
    for seg in (((-W2,-D2),(W2,-D2)),((W2,D2),(-W2,D2))):
     for t in (0.3,0.7):
      s.win(seg,t,0.9,0.95,2.45,mat='roof'); s.win(seg,t,0.8,3.55,4.95,mat='roof')
    s.chimney(0,3.4,7.0,8.95,0.75,mat='accent')  # brick, seated through ridge slope
    s.band(-W2,W2,-D2,D2,0.0,0.45,mat='roof')  # granite foundation
    s.steps(((W2+1.7,-1.0),(W2+1.7,1.0)),0.5,w=1.7,top=0.32,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.6m/total 8.3m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
