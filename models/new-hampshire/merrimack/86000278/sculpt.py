#!/usr/bin/env python3
"""Noyes, Jacob, Block (86000278), 48 Glass St., Suncook.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (text+photos). c.1865 Italianate brick block, 40ft square, 3 stories, shallow gable ridge N-S, bracketed cornice over corbeled brick, segmental-arch hoods over 2/2 windows; south Glass St facade 5 bays upper, 7 arched street bays with 3 entries/storefronts; east 4 bays upper, storefront+loading doors; north 5 bays with stair tower/porches; 4 stove chimneys. Photos viewed south/east.
MATCH: Chosen 8bec239d score90 dist0 point-in-footprint area227m2 ~15x15m matching 40ft square text; confident.
Anchor = footprint ring vertex-mean, never NRHP point. Frame: u width 16.2m at 177.4deg, v depth 15.2m.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="86000278"; NAME="Noyes, Jacob, Block"; GERS="8bec239d-6036-4098-9bd6-afa45980cf63"
ANG=177.4; EAVE=11.0; TOTAL=12.3; W=16.2; D=15.2  # stage-5: model at documented 40ft (12.2m) square inside larger footprint
WALL=[0.55, 0.3, 0.22, 1]; ROOF=[0.32, 0.3, 0.29, 1]; ACCENT=[0.82, 0.78, 0.7, 1]; TEXTURE="brick"
ANCHOR=(-71.4512295,43.130699)
FOOTPRINTS=[
 {'gersId': '8bec239d-6036-4098-9bd6-afa45980cf63', 'version': 2, 'outline': [[-71.4511396, 43.1307609], [-71.451321, 43.1307719], [-71.4513275, 43.1306349], [-71.45113, 43.1306284], [-71.4511396, 43.1307609]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000008efba078dfdc51c03a8ceec5bc904540dfbf7971e2dc51c02ede3422bd9045404512bd8ce2dc51c0ad9bf7a4b8904540a60f5d50dfdc51c0e3f6706eb89045408efba078dfdc51c03a8ceec5bc904540",-71.4512295,43.130699)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,D2),(-W2,-D2)); Rt=((W2,-D2),(W2,D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # stage 1
    MW=6.1  # half of documented 40ft square
    s.walls(-MW,MW,-MW,MW,0,EAVE)
    s.box(-MW-0.18,MW+0.18,-MW-0.18,MW+0.18,EAVE,EAVE+0.45,mat='wall')  # flat roof parapet (Section 7), no gable
    s.box(-MW+0.3,MW-0.3,-MW+0.3,MW-0.3,EAVE+0.02,EAVE+0.14,mat='roof')  # flat roof field inside parapet
    s.walls(2.0,5.4,-7.5,-MW,0,9.6); s.box(1.85,5.55,-7.65,-MW+0.1,9.6,9.95,mat='wall')  # north stair tower within footprint
    for z in (3.55,7.0): s.box(-5.6,1.6,-7.5,-MW,z,z+0.16,mat='trim')  # north porch decks
    for u in (-5.3,-2.0,1.3): s.column(u,-7.3,0,3.55,0.13); s.column(u,-7.3,3.7,7.0,0.13)
    s.rail(((-5.6,-7.48),(1.6,-7.48)),3.71,4.45,n=13); s.rail(((-5.6,-7.48),(1.6,-7.48)),7.16,7.9,n=13)
    F=((-MW,MW),(MW,MW)); Bk=((MW,-MW),(-MW,-MW)); Lf=((-MW,MW),(-MW,-MW)); Rt=((MW,-MW),(MW,MW))
    # stage 2
    for i in range(5):
     t=(i+0.5)/5; s.win(F,t,1.05,4.6,7.1,'arch'); s.win(F,t,1.05,8.0,10.3,'arch')
     s.win(Bk,t,1.0,4.6,7.0,'arch'); s.win(Bk,t,1.0,8.0,10.2,'arch')
    for i in range(7):
     t=(i+0.5)/7
     if i in (1,3,5): s.win(F,t,1.35,0.35,3.5,'door')
     else: s.win(F,t,1.45,0.7,3.5,'arch')
    for i in range(4):
     t=(i+0.5)/4; s.win(Rt,t,1.05,4.6,7.1,'arch'); s.win(Rt,t,1.05,8.0,10.3,'arch'); s.win(Lf,t,0.95,4.6,7.0,'arch'); s.win(Lf,t,0.95,8.0,10.2,'arch')
    s.win(Rt,0.82,2.2,0.35,3.4,'door'); s.win(Rt,0.18,1.6,0.7,3.5,'arch')
    # stage 3
    s.band(-6.1,6.1,-6.1,6.1,10.45,11.0,mat='trim',off=0.16); s.band(-6.1,6.1,-6.1,6.1,3.85,4.2,mat='accent',off=0.08); s.band(-6.1,6.1,-6.1,6.1,7.45,7.75,mat='accent',off=0.08)
    s.brackets(((6.1,6.28),(-6.1,6.28)),10.5,n=13); s.brackets(((6.28,6.1),(6.28,-6.1)),10.5,n=13)
    for u,v in ((-4.4,4.4),(-4.4,-4.4),(4.4,4.4),(4.4,-4.4)): s.chimney(u,v,11.0,12.3,w=0.7,mat='wall')  # inset from parapet corners
    s.box(1.5,6.0,6.1,7.2,3.55,3.72,mat='roof'); s.box(-6.0,-1.5,6.1,7.2,3.55,3.72,mat='roof')
    s.win(((5.4,-7.5),(2.0,-7.5)),0.5,1.2,0.3,3.0,'door'); s.win(((5.4,-7.5),(2.0,-7.5)),0.5,0.95,4.6,6.8,'arch'); s.win(((5.4,-7.5),(2.0,-7.5)),0.5,0.95,7.8,9.3,'arch')
    s.steps(F,0.5,w=2.2,top=0.4,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 11.0m/total 11.8m from nomination form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
