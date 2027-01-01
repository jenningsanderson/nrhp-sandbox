#!/usr/bin/env python3
"""Sculpt Wasson--McKay Place (10000536), 259 Cardinal Way, Parachute.
Evidence (text-only (photos not digitized)): 1024-0018 United States Department of the Interior National Park Service Section num ber 7 Page 1 DESCRIPTION The sandstone and ornamental concrete block Wasson-McKay house sits on what was originally the west side of Brennan Lane, in the Hurlburt Addition, number three, in the town of Parachute, Colorado. Directly behind the home is the original log icehouse/cabin and root cellar. Contributing Resources - Buildings House, 1902,1909 addition (Photos: 1-18) Local builder William Wilkinson built the one and one-half story Wasson-McKay House from locally quarried sandstone in 1902. In 1909 the owner had a one-story ornamental concrete block addition built at the southwest corner creating an “L shaped plan. Both the original section and addition sit on a concrete foundation. A jerkinhead hipped roof with gabled dormers tops the 1902 section of the house.
MATCH: score 90.0 dist 0.0m area 113m2 margin 65.1; chosen GERS af2863a4-3a3e-4ad7-9647-aacbb55e84ce v4. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 9.1m at 47.4deg, v depth 12.4m, front facade at +v (street side inference where not documented).
Form: 1-story hip roof, stone; . No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='10000536'; NAME='Wasson--McKay Place'; GERS='af2863a4-3a3e-4ad7-9647-aacbb55e84ce'
ANG=47.4; EAVE=3.6; TOTAL=6.3; W=9.1; D=12.4
WALL=[0.6, 0.53, 0.45, 1]; ROOF=[0.32, 0.3, 0.3, 1]; ACCENT=[0.92,0.90,0.84,1]; TEXTURE='stone'
ANCHOR=(-108.0521534,39.449043724999996)
FOOTPRINTS=[{"gersId":'af2863a4-3a3e-4ad7-9647-aacbb55e84ce',"version":4,"outline":[[-108.0521751, 39.4491254], [-108.0522414, 39.4490694], [-108.0521756, 39.449023], [-108.0521902, 39.4490106], [-108.0521354, 39.4489719], [-108.0520785, 39.44902], [-108.0521275, 39.4490546], [-108.0521035, 39.4490749], [-108.0521751, 39.4491254]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000009000000980a3bd656035bc0c666ecf07cb94340d31f50ec57035bc03251291b7bb943408ce953d856035bc06e13ee9579b94340fd8a901557035bc05747e92d79b94340b07db72f56035bc057a945e977b94340c8940f4155035bc0fd9fc37c79b9434039ee940e56035bc0268f029f7ab943407520eba955035bc02c7a4c497bb94340980a3bd656035bc0c666ecf07cb94340',-108.0521534,39.449043724999996)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_hip(-W2,W2,-D2,D2,EAVE,TOTAL,4.2,over=0.45)
    # Stage 2: openings/features
    s.win(F,0.25,1.5,0.12,2.75,'door')
    s.win(Bk,0.25,1.0,0.9,2.8,'arch')
    s.win(F,0.75,1.5,0.12,2.75,'door')
    s.win(Bk,0.75,1.0,0.9,2.8,'arch')
    s.win(Lf,0.167,1.0,0.9,2.8,'arch'); s.win(Rt,0.167,1.0,0.9,2.8,'arch')
    s.win(Lf,0.5,1.0,0.9,2.8,'arch'); s.win(Rt,0.5,1.0,0.9,2.8,'arch')
    s.win(Lf,0.833,1.0,0.9,2.8,'arch'); s.win(Rt,0.833,1.0,0.9,2.8,'arch')
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,EAVE-0.45,EAVE,mat='trim',off=0.09)  # cornice/eave band
    s.band(-W2,W2,-D2,D2,0.0,0.55,mat='trim',off=0.07)  # foundation/watertable
    s.prism([(-2.5,D2),(2.5,D2),(2.5,D2+1.9),(-2.5,D2+1.9)],2.95,3.18,mat='roof',cap='roof')  # porch roof
    s.prism([(-2.5,D2),(2.5,D2),(2.5,D2+1.9),(-2.5,D2+1.9)],0.25,0.45,mat='trim',cap='trim')  # porch deck
    s.column(-2.25,D2+1.65,0.45,2.95,0.12)
    s.column(0,D2+1.65,0.45,2.95,0.12)
    s.column(2.25,D2+1.65,0.45,2.95,0.12)
    s.chimney(2.5,0,EAVE-0.4,TOTAL+0.55,0.75)
    s.dormer(-2.3,D2*0.55,'N',EAVE+0.25,w=1.15,h=1.35,depth=1.25)
    s.dormer(2.3,D2*0.55,'N',EAVE+0.25,w=1.15,h=1.35,depth=1.25)
    s.steps(F,0.5,w=2.3,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.6m/total 6.3m from nomination stories/form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
