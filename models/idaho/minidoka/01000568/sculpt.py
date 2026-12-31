#!/usr/bin/env python3
"""Empire School (01000568), 300 South 50 East, Rupert.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF. 1917 1.5-story 40x44ft vernacular/Craftsman school, concrete foundation, first story smooth concrete block with rusticated corner quoins, upper half-story clapboard, north main elevation centered enclosed projecting entry porch with pair of 5-panel doors, no first-story north windows, four paired double-hung sash in north gable, east/west side rows of six 1/1 sash offset rear with concrete lintels/sills (east small square stair window front-high, west single standard window front), rear two first-floor doors + offset second-floor door with small balcony + small windows, wood-shingle gabled roof, brick chimney near rear peak, bell cupola near front peak (bell missing), bracketed shallow eaves. Photos 1-2 viewed (front+side looking SW, rear looking N).
MATCH: Top candidate score 38.4, dist 1.6 m, area 169.2 m2, Overture height 5.13 m; 12.6x13.4 m outline matches nomination 40x44 ft (12.2x13.4 m). Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 12.6m at -2.6deg, v depth 13.4m.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="01000568"; NAME="Empire School"; GERS="06bbb872-16de-4539-be93-e06d7042e9d0"
ANG=-2.6; EAVE=4.7; TOTAL=7.6; W=12.6; D=13.4
WALL=[0.82, 0.78, 0.7, 1]; ROOF=[0.42, 0.36, 0.3, 1]; ACCENT=[0.55, 0.52, 0.48, 1]; TEXTURE="clapboard"
ANCHOR=(-113.658017625,42.5759145)
FOOTPRINTS=[
 {'gersId': '06bbb872-16de-4539-be93-e06d7042e9d0', 'version': 4, 'outline': [[-113.6580982, 42.5758564], [-113.6579445, 42.5758513], [-113.6579371, 42.5759726], [-113.6580907, 42.5759777], [-113.6580982, 42.5758564]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000009da3e9471e6a5cc09d989aa9b549454051853fc31b6a5cc0f66dd27eb5494540ced435a41b6a5cc030325c78b9494540509374281e6a5cc0d75c24a3b94945409da3e9471e6a5cc09d989aa9b5494540",-113.658017625,42.5759145)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-W2,W2,-D2,5.6,0,EAVE)
    s.roof_gable(-W2,W2,-D2,5.6,EAVE,TOTAL,axis='v',over=0.45)
    s.walls(-1.6,1.6,5.6,D2,0,3.0)  # enclosed north entry porch, inside footprint
    s.roof_gable(-1.6,1.6,5.6,D2,3.0,3.9,axis='v',over=0.25)
    s.band(-W2,W2,-D2,5.6,0,3.1,mat='accent',off=0.05)  # concrete-block first story
    F=((-W2,5.6),(W2,5.6)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,5.6)); Rt=((W2,5.6),(W2,-D2))
    s.win(((-1.6,D2),(1.6,D2)),0.5,1.7,0.1,2.5,'door')  # paired 5-panel doors
    for u in (-2.6,2.6): s.win(F,(u+W2)/W,1.7,4.85,6.25)  # paired gable sash
    for t in (0.18,0.32,0.46,0.60,0.74,0.88):  # six side windows, offset rear
        s.win(Lf,t,0.95,1.15,2.85); s.win(Rt,t,0.95,1.15,2.85)
    s.win(Rt,0.94,0.6,2.2,2.9)  # east small square stair window, front-high
    s.win(Lf,0.94,0.95,1.15,2.85)  # west single standard window, front
    s.win(Bk,0.22,1.05,0.1,2.45,'door'); s.win(Bk,0.78,1.05,0.1,2.45,'door')
    s.win(Bk,0.34,1.0,3.35,5.55,'door')  # rear second-floor door, offset west
    s.win(Bk,0.13,0.6,4.6,5.5); s.win(Bk,0.68,0.95,4.3,5.7); s.win(Bk,0.87,0.6,4.6,5.5)
    s.brackets(((-W2,6.05),(W2,6.05)),4.7,n=11)
    s.brackets(((-W2-0.45,-D2),(-W2-0.45,5.6)),4.7,n=11)
    s.brackets(((W2+0.45,5.6),(W2+0.45,-D2)),4.7,n=11)
    s.box(-0.75,0.75,3.45,4.95,7.15,8.15,mat='wall')  # bell cupola near front peak
    s.pyramid(0,4.2,0.95,0.95,8.15,8.95)
    s.chimney(0,-4.6,6.9,8.35,w=0.75,mat='accent')  # brick chimney near rear peak
    s.box(-3.4,-1.2,-D2-0.75,-D2,3.25,3.42,mat='trim')  # rear balcony
    s.rail(((-3.4,-D2-0.75),(-1.2,-D2-0.75)),3.42,4.25,n=7)
    s.steps(((-1.6,D2),(1.6,D2)),0.5,w=2.2,top=0.35,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.7m/total 7.6m from nomination form + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
