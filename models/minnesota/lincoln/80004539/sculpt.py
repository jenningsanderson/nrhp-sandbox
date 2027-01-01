#!/usr/bin/env python3
"""Drammen Farmers' Club (80004539), Co. Hwy. 13, Lake Benton.
Evidence: 1921 one-story frame hall, rectangular, gable roof wide eaves exposed rafter tails, clapboard, 1/1 double-hung, poured concrete foundation, south+east entries in lower vestibule with similar pitched roof, stage north end. Photos: south gable front (paired windows, door, DRAMMEN FARMERS CLUB sign in gable), long side 6 windows + vestibule viewed.
MATCH: score 33.5 just under 34, dist 6.5m nearest by far (only candidate), area 250m2; footprint 11.4x23.4m with south vestibule notch matches hall+vestibule plan - assumptive, identity_held.
Frame: u width 11.4m at -1.7deg, v depth 23.4m. Anchor = footprint ring vertex-mean, never NRHP point.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="80004539"; NAME="Drammen Farmers' Club"; GERS="e1da3bfe-77f7-44c8-ada1-6881f707e41e"
ANG=-1.7; EAVE=3.5; TOTAL=6.3; W=11.4; D=23.4
WALL=[0.9, 0.87, 0.8, 1]; ROOF=[0.42, 0.4, 0.38, 1]; ACCENT=[0.3, 0.34, 0.36, 1]; TEXTURE="clapboard"
ANCHOR=(-96.38279065, 44.32772511)
FOOTPRINTS=[
 {'gersId': 'e1da3bfe-77f7-44c8-ada1-6881f707e41e', 'version': 4, 'outline': [[-96.3827507, 44.3276878], [-96.3827185, 44.3276871], [-96.3827109, 44.3278654], [-96.382853, 44.3278684], [-96.3828605, 44.3276902], [-96.3828391, 44.3276897], [-96.3828405, 44.3276571], [-96.382752, 44.3276552], [-96.3827507, 44.3276878]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000090000005ac1cafc7e1858c02b2680acf1294640bf44bc757e1858c019e9a0a6f1294640a8d4db557e1858c0b73e517ef72946403b8bdea9801858c028b27b97f7294640899b53c9801858c01f1ca2c0f12946405388916f801858c0375e70bcf129464065c57075801858c0af66f8aaf0294640a19e3e027f1858c0a32e089bf02946405ac1cafc7e1858c02b2680acf1294640",-96.38279065,44.32772511)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: massing - long hall, ridge N-S, lower south vestibule
    s.walls(-W2,W2,-8.5,D2,0,EAVE)
    s.roof_gable(-W2,W2,-8.5,D2,EAVE,TOTAL,axis='v',over=0.65)
    s.walls(0.5,W2,-D2,-8.5,0,2.7)
    s.roof_gable(0.5,W2,-D2,-8.5,2.7,4.2,axis='v',over=0.45)
    F=((-W2,-8.5),(W2,-8.5)); E=((W2,-8.5),(W2,D2)); Wf=((-W2,D2),(-W2,-8.5)); Bk=((W2,D2),(-W2,D2))
    # Stage 2: openings
    s.win(F,0.32,1.7,1.1,2.6); s.win(F,0.72,1.0,0.2,2.4,'door')
    s.win(F,0.32,1.2,4.0,5.0)  # gable sign window area (lettering not modelled)
    for t in (0.14,0.3,0.46,0.62,0.78,0.92): s.win(E,t,0.9,1.2,2.7); s.win(Wf,t,0.9,1.2,2.7)
    s.win(Bk,0.5,0.9,1.2,2.7)
    s.win(((0.5,-D2),(W2,-D2)),0.5,0.9,0.2,2.3,'door')
    # Stage 3: foundation, eave brackets/rafter tails, chimney, steps
    s.band(-W2,W2,-8.5,D2,0,0.6,mat='trim',off=0.05)
    s.brackets(E,3.45,n=14); s.brackets(Wf,3.45,n=14)
    s.chimney(2.5,8.5,5.2,6.9,0.6)
    s.steps(F,0.72,w=1.8,top=0.35,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.5m/total 6.3m from nomination form + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
