#!/usr/bin/env python3
"""Egyptian Theater (93000575), 452 Main St., Delta, Colorado.
Evidence: NPS Section 7 + Photos viewed: 1933 Egyptian Revival brick theatre, battered upper facade bays, stucco 2nd story, blue ceramic tile 1st story, vulture/sun-disk frieze, glass doors+ticket booth, marquee+neon sign, hieroglyph panels over 2nd-story windows.
MATCH: named Egyptian Theatre candidate score60.5 dist3.0 chosen; point-in 8.1m strip (score90) and 7.5m strip rejected as split/adjacent row buildings.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 0.9deg, W=36.7m D=14.1m centred CU=0.0 CV=0.01 (footprint extents); front facade W side.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="93000575"; NAME='Egyptian Theater'; GERS="be10ffe1-569b-4d42-b1fc-402f88f3dc97"
ANG=0.9; EAVE=9.0; TOTAL=10.2; W=36.7; D=14.1; CU=0.0; CV=0.01
WALL=[0.78, 0.7, 0.58, 1]; ROOF=[0.35, 0.32, 0.3, 1]; ACCENT=[0.2, 0.35, 0.55, 1]; TEXTURE="stucco"
ANCHOR=(-108.070433,38.74074865)
FOOTPRINTS=[
 {'gersId': 'be10ffe1-569b-4d42-b1fc-402f88f3dc97', 'version': 2, 'outline': [[-108.0702238, 38.7408147], [-108.0706448, 38.74081], [-108.0706432, 38.7406824], [-108.0702202, 38.7406875], [-108.0702238, 38.7408147]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000a719f78b7e045bc0b2721e04d35e43407a68c47185045bc05f46b1dcd25e4340d46b0e6b85045bc0845c4eaece5e434030a1dd7c7e045bc02b8716d9ce5e4340a719f78b7e045bc0b2721e04d35e4340",-108.070433,38.74074865)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2+CU,D2+CV),(-W2+CU,-D2+CV)); Bk=((W2+CU,-D2+CV),(W2+CU,D2+CV)); Lf=((W2+CU,D2+CV),(-W2+CU,D2+CV)); Rt=((-W2+CU,-D2+CV),(W2+CU,-D2+CV))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(CU-W2,CU+W2,CV-D2,CV+D2,0,EAVE)
    s.box(CU-W2,CU+W2,CV-D2,CV+D2,EAVE-0.15,EAVE,mat='roof')
    s.band(CU-W2,CU+W2,CV-D2,CV+D2,EAVE-0.55,EAVE,mat='trim',off=0.12)
    s.box(CU-W2,CU-W2+1.2,CV-D2,CV-D2+3.4,0,9.8,mat='wall')
    s.box(CU-W2,CU-W2+1.2,CV+D2-3.4,CV+D2,0,9.8,mat='wall')
    # STAGE2 openings/features
    s.win(F,0.5,3.4,0.3,3.6,'door')
    for t in (0.22,0.78):
        s.win(F,t,2.0,0.8,3.4); s.win(F,t,1.7,5.6,8.2)
    s.win(F,0.5,1.8,5.8,8.0)
    # STAGE3 materials/refinement
    s.band(CU-W2,CU+W2,CV-D2,CV+D2,3.7,4.1,mat='accent',off=0.1)
    s.box(CU-W2-2.6,CU-W2,CV-4.6,CV+4.6,3.9,4.5,mat='accent')
    s.box(CU-W2-0.5,CU-W2+0.1,CV-1.0,CV+1.0,4.5,8.6,mat='accent')
    s.box(CU-W2-0.35,CU-W2+0.05,CV-2.2,CV+2.2,8.35,9.15,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 9.0m/total 10.2m parapet from facade photo proportion (2-story front, tall auditorium); no Overture height on chosen candidate.',photo_credit="NRHP nomination Photos/Text PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
