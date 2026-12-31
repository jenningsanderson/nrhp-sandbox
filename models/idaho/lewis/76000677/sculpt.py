#!/usr/bin/env python3
"""St. Joseph's Mission (76000677), S of Culdesac off U.S. 95, Culdesac.
Evidence read/viewed: NPS nomination Section 7 + Photos (see README). 1874 wood-frame horizontal lap siding church original sanctuary 60x26ft longitudinal peak roof lean-to sacristy rear, 1904 nave extension bell tower incorporated new front choir loft, stone perimeter foundation, paired gothic front windows central door, stained glass choir windows, concrete front porch/steps 1955. Photo 1 viewed: white church steep gable, square tower with pyramidal spire cross, paired lancet windows, side lancets.
MATCH: Corrected rematch score36.3 dist3.7m area113.2m2 22.8x7.9m long nave+tower footprint matching 60ft+extension; second candidate 24.4m rejected. Original candidates ~350m away (matcher bug) rejected.
Anchor = footprint ring vertex-mean, never NRHP point. Frame: u width 22.8m at 0deg, v depth 7.9m.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="76000677"; NAME="St. Joseph's Mission"; GERS="d6973bf0-fd0c-4d63-91dd-a513b5269272"
ANG=0; EAVE=4.5; TOTAL=7.6; W=22.8; D=7.9
WALL=[0.92, 0.9, 0.85, 1]; ROOF=[0.36, 0.33, 0.3, 1]; ACCENT=[0.28, 0.36, 0.44, 1]; TEXTURE="clapboard"
ANCHOR=(-116.710154717,46.314648500)
FOOTPRINTS=[
 {'gersId': 'd6973bf0-fd0c-4d63-91dd-a513b5269272', 'version': 4, 'outline': [[-116.7100494, 46.3146891], [-116.7103424, 46.314681], [-116.71034, 46.3146384], [-116.7100764, 46.3146457], [-116.7100748, 46.314618], [-116.7100453, 46.3146188], [-116.7100494, 46.3146891]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000d8e20973712d5dc02f7480bb47284740943df83f762d5dc017d68d77472847409a42e735762d5dc06b0833124628474055ea48e4712d5dc0dca96f4f46284740aeed92dd712d5dc0d15d1267452847406d8bd761712d5dc0775ac86d45284740d8e20973712d5dc02f7480bb47284740",-116.710154717,46.314648500)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)

    s.walls(-14.4,6.0,-3.4,4.0,0,EAVE)  # nave, tower east +u
    s.roof_gable(-14.4,6.0,-3.4,4.0,EAVE,TOTAL,axis='u',over=0.4)
    s.walls(6.0,8.4,-3.3,4.5,0,7.4)  # bell tower/narthex
    s.walls(-14.4,-11.5,-3.4,-1.0,0,3.2)  # lean-to sacristy hint rear/west
    s.roof_shed_u(-14.4,-11.5,-3.4,-1.0,3.2,4.1,over=0.25)

    s.win(((8.4,4.5),(8.4,-3.3)),0.5,1.35,0.55,3.3,'door')
    s.win(((8.4,4.5),(8.4,-3.3)),0.32,0.75,3.8,6.4,'gothic')
    s.win(((8.4,4.5),(8.4,-3.3)),0.68,0.75,3.8,6.4,'gothic')
    for t in (0.16,0.38,0.60,0.82):
        s.win(((-14.4,4.0),(6.0,4.0)),t,0.95,1.7,4.1,'gothic')
        s.win(((6.0,-3.4),(-14.4,-3.4)),t,0.95,1.7,4.1,'gothic')
    s.win(((-14.4,-3.4),(-14.4,4.0)),0.5,1.0,1.8,4.0,'gothic')
    s.win(((6.0,4.5),(8.4,4.5)),0.5,0.8,4.6,6.6,'gothic')
    s.win(((8.4,-3.3),(6.0,-3.3)),0.5,0.8,4.6,6.6,'gothic')

    s.band(-14.4,8.4,-3.4,4.5,0,0.75,mat='trim',off=0.07)
    s.box(5.8,8.6,-3.55,4.7,7.4,7.85,mat='trim')
    s.pyramid(7.2,0.6,1.55,4.05,7.85,10.6)
    s.box(7.08,7.32,0.48,0.72,10.6,11.5,mat='trim')
    s.box(6.85,7.55,0.48,0.72,11.05,11.25,mat='trim')
    s.box(8.4,9.3,-1.6,2.2,0,0.55,mat='trim')  # concrete front porch
    s.steps(((9.3,2.2),(9.3,-1.6)),0.5,w=2.0,top=0.55,n=3)
    for u in (8.55,): s.column(u,2.0,0.55,3.2,0.12); s.column(u,-1.4,0.55,3.2,0.12)
    s.roof_hip(8.3,9.45,-1.9,2.5,3.2,3.95,0.8,over=0.15)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.5m/total 7.6m from nomination form, stories and photo proportion; Overture height 3.0811386108398438 noted not solely relied on.",photo_credit="NRHP nomination Photos PDF / Text photo pages")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
