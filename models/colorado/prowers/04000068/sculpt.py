#!/usr/bin/env python3
"""Holly SS Ranch Barn (04000068), 407 West Vinson, Holly, Colorado.
Evidence: Section7: 1879 1.5-story limestone barn L plan tack room NE, gabled wood-shingle/metal roof, 68ft long 28.5ft wide tack 13x21ft, 2ft stone walls, arched limestone doorways sliding wood doors, south rectilinear entry, hayloft.
MATCH: score39.4 dist0.6 margin39.4; 20.6x12.8m vs 68ft x 41.5ft north width.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 82.6deg, W=20.6m D=12.8m centred CU=0.0 CV=-0.0 (footprint extents); front facade W side.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="04000068"; NAME='Holly SS Ranch Barn'; GERS="94de2216-8104-46c7-95f2-8712f7089233"
ANG=82.6; EAVE=4.8; TOTAL=8.8; W=20.6; D=12.8; CU=0.0; CV=-0.0
WALL=[0.72, 0.66, 0.56, 1]; ROOF=[0.45, 0.4, 0.36, 1]; ACCENT=[0.5, 0.42, 0.34, 1]; TEXTURE="stone"
ANCHOR=(-102.1230701,38.048830249999995)
FOOTPRINTS=[
 {'gersId': '94de2216-8104-46c7-95f2-8712f7089233', 'version': 4, 'outline': [[-102.1229824, 38.0489153], [-102.1231275, 38.0489301], [-102.1231578, 38.0487452], [-102.1230127, 38.0487304], [-102.1229824, 38.0489153]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000f37e92f1de8759c013e346db420643403f6f2a52e18759c01fa56d5743064340d4cf40d1e18759c022eb5f483d06434088dfa870df8759c0162939cc3c064340f37e92f1de8759c013e346db42064340",-102.1230701,38.048830249999995)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2+CU,D2+CV),(-W2+CU,-D2+CV)); Bk=((W2+CU,-D2+CV),(W2+CU,D2+CV)); Lf=((W2+CU,D2+CV),(-W2+CU,D2+CV)); Rt=((-W2+CU,-D2+CV),(W2+CU,-D2+CV))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(CU-W2,CU+W2,CV-D2,CV+D2,0,EAVE)
    s.roof_gable(CU-W2,CU+W2,CV-D2,CV+D2,EAVE,TOTAL,axis='u',over=0.35)
    s.walls(CU+W2-6.4,CU+W2,CV+D2-4.0,CV+D2+0.2,0,4.2)
    s.roof_gable(CU+W2-6.4,CU+W2,CV+D2-4.0,CV+D2+0.2,4.2,6.2,axis='u',over=0.3)
    # STAGE2 openings/features
    s.win(F,0.5,2.6,0.2,3.6,'door')
    s.win(F,0.5,1.4,5.2,7.0)
    for seg in (Lf,Rt):
        for t in (0.25,0.55,0.85):
            s.win(seg,t,2.2,0.3,3.4,'arch')
    s.win(Bk,0.5,2.6,0.2,3.6,'arch'); s.win(Bk,0.5,1.4,5.2,7.0)
    # STAGE3 materials/refinement
    s.band(CU-W2,CU+W2,CV-D2,CV+D2,4.45,4.8,mat='trim',off=0.09)
    s.chimney(CU+2,CV,7.8,9.6,0.45)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 4.8m/total 8.8m ridge from 1.5-story loft form; Overture 3.51m low.',photo_credit="NRHP nomination Photos/Text PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
