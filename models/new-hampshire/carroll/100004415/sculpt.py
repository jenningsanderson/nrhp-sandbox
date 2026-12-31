#!/usr/bin/env python3
"""New England Masonic Charitable Institute (100004415), 30 Town House Rd., Effingham.
Evidence: text+embedded photos (Photos PDF not digitized). 1858 Italianate hall 2.5-story 5x3 bays, timber frame clapboard, granite pier/brick-infill foundation, heavy corner quoins, asphalt roof, widely projecting boxed eaves paired scroll brackets, wide gable returns, 2.5-story full-height entrance vestibule/stair tower projecting center SE facade (v=-) with heavy bracketed flat entrance hood + railing, double doors 10-light transom/sidelights, regular 6/6 sash hood moldings/bracketed sills/louvered shutters, paired 4/4 attic gable windows, 3-stage bell tower: plank base, square tower Masonic seal SE/clock NE+NW, belt course, upper square windows, bracket cornice, open octagonal belfry posts/scroll arches/bell/weathervane. First floor is Effingham Public Library (candidate name). Embedded photos viewed: white, dark shutters/roof.
MATCH assumptive: 06a73938-e264-4c7a-9e01-8dd28f3c1b2d v2 score 30.2 dist 9.8m area 312.1m2 name=Effingham Public Library evidence=['dist 9.8m']. Overture 2026-12-16.0. Anchor = primary footprint ring vertex-mean, never NRHP point [-71.01135502999995, 43.73948867400003].
Frame: u at 55deg from east, v 90deg CCW; explicit dimensions in build(), no generator."""
import math, sys
from pathlib import Path
REF="100004415"; NAME="New England Masonic Charitable Institute"; GERS="06a73938-e264-4c7a-9e01-8dd28f3c1b2d"
ANG=55; EAVE=7.8; TOTAL=16.5
WALL=[0.94, 0.92, 0.88, 1]; ROOF=[0.32, 0.32, 0.34, 1]; ACCENT=[0.18, 0.22, 0.2, 1]; TEXTURE="clapboard"
ANCHOR=(-71.0115095, 43.7395645)
FOOTPRINTS=[{'gersId': '06a73938-e264-4c7a-9e01-8dd28f3c1b2d', 'version': 2, 'outline': [[-71.0114876, 43.7395053], [-71.0114267, 43.739569], [-71.0114544, 43.7395828], [-71.0114013, 43.7396383], [-71.0115299, 43.7397025], [-71.0116937, 43.7395311], [-71.0115661, 43.7394674], [-71.0115163, 43.7395196], [-71.0114876, 43.7395053]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000009000000cf937c36bcc051c0fd5b131ca8de454047b30d37bbc051c056116e32aade45404d593cabbbc051c0915731a6aade454071a884ccbac051c03dafc277acde454046dbe7e7bcc051c07d224f92aede45406ec4ee96bfc051c0fd6f80f4a8de4540814fbd7fbdc051c0a5ba25dea6de4540bdf7dcaebcc051c021600894a8de4540cf937c36bcc051c0fd5b131ca8de4540",-71.0115095,43.7395645)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)

    s.walls(-11.5,11.7,-2.4,10.1,0,7.8)  # main block, SE facade v=-2.4
    s.roof_gable(-11.5,11.7,-2.4,10.1,7.8,10.6,axis='u',over=0.55)
    s.walls(-4.4,4.2,-5.2,-2.4,0,10.2)  # projecting entrance vestibule/tower base
    s.roof_gable(-4.4,4.2,-5.2,-2.4,10.2,11.6,axis='v',over=0.3)

    F=((-11.5,-2.4),(11.7,-2.4))  # SE facade
    for t in (0.1,0.26,0.74,0.9):
        s.win(F,t,1.05,1.5,4.0); s.win(F,t,1.05,4.8,7.2)
    Bk=((11.7,10.1),(-11.5,10.1))
    for t in (0.1,0.26,0.42,0.58,0.74,0.9):
        s.win(Bk,t,1.05,1.5,4.0); s.win(Bk,t,1.05,4.8,7.2)
    s.win(Bk,0.5,1.6,1.2,3.9,'door')
    for seg in (((-11.5,10.1),(-11.5,-2.4)),((11.7,-2.4),(11.7,10.1))):
        for t in (0.2,0.5,0.8):
            s.win(seg,t,1.05,1.5,4.0); s.win(seg,t,1.05,4.8,7.2)
        for t in (0.42,0.58): s.win(seg,t,0.75,8.4,9.7)
    PF=((-4.4,-5.2),(4.2,-5.2))
    s.win(PF,0.5,1.8,1.1,3.9,'door')
    for t in (0.32,0.68): s.win(PF,t,0.45,1.4,3.9)
    for t in (0.3,0.5,0.7): s.win(PF,t,0.8,4.8,7.2)
    s.win(PF,0.5,1.1,8.2,9.9,'disc')  # Masonic seal / tower window SE

    s.box(-2.6,2.4,-6.3,-5.2,4.15,4.45,mat='trim')  # entrance hood
    s.brackets(((-2.6,-6.25),(2.4,-6.25)),4.15,n=5)
    s.rail(((-2.6,-6.2),(2.4,-6.2)),4.45,5.15,n=9)
    s.steps(((-4.4,-6.3),(4.2,-6.3)),0.5,w=2.6,top=1.1,n=4)
    s.walls(-2.3,2.1,-5.0,-0.8,10.2,13.4)  # bell tower upper stage
    for seg in (((-2.3,-5.0),(2.1,-5.0)),((2.1,-0.8),(-2.3,-0.8))):
        s.win(seg,0.5,1.25,11.2,12.9)  # upper square windows SE/NW
    for seg in (((2.1,-5.0),(2.1,-0.8)),((-2.3,-0.8),(-2.3,-5.0))):
        s.win(seg,0.5,1.55,11.15,12.95,'disc')  # clock faces NE/SW stage5
    s.band(-2.3,2.1,-5.0,-0.8,10.15,10.55,mat='trim',off=0.1)
    s.band(-2.3,2.1,-5.0,-0.8,13.05,13.4,mat='trim',off=0.12)
    # stage5: open OCTAGONAL belfry - 8 posts on a circle, octagonal base/cornice
    # plates, scroll-arch frames on the four cardinal faces, steep octagonal cap
    s.cyl(-0.1,-2.9,1.85,13.4,13.68,mat='trim',seg=8)
    for k in range(8):
        a=math.radians(22.5+45*k)
        s.column(-0.1+1.62*math.cos(a),-2.9+1.62*math.sin(a),13.68,15.25,0.11)
    for seg in (((-1.25,-1.42),(1.05,-1.42)),((1.05,-4.38),(-1.25,-4.38)),
                ((1.38,-4.05),(1.38,-1.75)),((-1.58,-1.75),(-1.58,-4.05))):
        s.win(seg,0.5,1.35,14.05,15.2,'arch',mat='trim')  # scroll-arch belfry openings
    s.cyl(-0.1,-2.9,0.62,13.85,15.0,mat='accent',seg=10)  # bell, visible through arches
    s.cyl(-0.1,-2.9,1.95,15.25,15.55,mat='trim',seg=8)  # bracketed octagonal cornice
    s.cone(-0.1,-2.9,2.02,15.55,16.95,seg=8)  # steep octagonal belfry cap (was wide flat pyramid)
    s.cone(-0.1,-2.9,0.09,16.95,17.75,mat='accent',seg=6)  # weathervane
    for (cu,cv) in ((-11.5,-2.4),(11.7,-2.4),(-11.5,10.1),(11.7,10.1)):  # heavy corner quoins stage5
        for i in range(6): s.box(cu-0.32,cu+0.32,cv-0.32,cv+0.32,0.55+i*1.18,1.05+i*1.18,mat='trim')
    s.band(-11.5,11.7,-2.4,10.1,7.35,7.8,mat='trim',off=0.14)
    s.brackets(((-11.5,-2.95),(11.7,-2.95)),7.35,n=18)
    s.brackets(((11.7,10.65),(-11.5,10.65)),7.35,n=18)

    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.8m/total 16.5m belfry roof (weathervane 17.4m) from 2.5-story + 3-stage tower form/photos.",photo_credit="NRHP nomination (see README evidence)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
