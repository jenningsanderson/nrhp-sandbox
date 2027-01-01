#!/usr/bin/env python3
"""Universal Laboratories Building (96000191), 901 First St. N., Dassel.
Evidence: NPS nomination Section 7 + Photos PDF viewed. 1937 wood-frame industrial building, silver-painted pressed-metal siding resembling brick, composition shingles, concrete foundation: two gable blocks - two-story south block N-S ridge abutting taller north block E-W ridge; small gable freight-elevator wing east at junction; irregular rectangular mostly-boarded windows mainly on two-story block; personnel door south, sliding equipment door west over loading dock; 1952/53 rooftop monitor west of north block; painted UNIVERSAL LABORATORIES lettering (not modelled). Photo viewed.
MATCH: Point-in-footprint score90 dist0 area274m2, margin56.8 over west neighbour (rejected, separate seed-company building). Outline L-shape matches two blocks+east wing.
Frame: u width 22.4m at 271.15deg, v depth 15.18m, front facade at +v, centre offset (1.78,-1.89).
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="96000191"; NAME='Universal Laboratories Building'; GERS="29bb3174-e428-43c1-8ade-a6b04bc1b828"
ANG=271.15; EAVE=7.0; TOTAL=10.5; W=22.4; D=15.18; CU=1.78; CV=-1.89
WALL=[0.72, 0.72, 0.7, 1]; ROOF=[0.25, 0.24, 0.23, 1]; ACCENT=[0.45, 0.46, 0.48, 1]; TEXTURE="metal"
ANCHOR=(-94.3078084625,45.0862353125)
FOOTPRINTS=[{'gersId': '29bb3174-e428-43c1-8ade-a6b04bc1b828', 'version': 4, 'outline': [[-94.3079258, 45.0861162], [-94.3077864, 45.0861182], [-94.3077895, 45.086228], [-94.3077358, 45.0862288], [-94.3077372, 45.0862761], [-94.3077801, 45.0862755], [-94.3077814, 45.0863209], [-94.3079315, 45.0863188], [-94.3079258, 45.0861162]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000090000000f266a0eb59357c0f1530bdb058b4640d489bac5b29357c0924bd2eb058b46405723bbd2b29357c0efffe384098b4640bd337ff1b19357c096fc998b098b4640cf705ef7b19357c095f661180b8b464004f74dabb29357c0187959130b8b46404bd4c1b0b29357c00b3b31900c8b4640207a5226b59357c0d683937e0c8b46400f266a0eb59357c0f1530bdb058b4640",-94.3078084625,45.0862353125)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
# shift frame origin to building centre within footprint
_T0=T
def T(u,v): return _T0(u+CU,v+CV)
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(0,11,-5,5,0,6.6); s.roof_gable(0,11,-5,5,6.6,9.2,axis='u',over=0.3)
    s.walls(-11,0,-5,5,0,7.6); s.roof_gable(-11,0,-5,5,7.6,TOTAL,axis='v',over=0.3)
    s.walls(-2,2,5,7.4,0,5.2); s.roof_gable(-2,2,5,7.4,5.2,7.0,axis='v',over=0.2)
    # Stage 2: openings/features
    for t in (0.12,0.3,0.55,0.75,0.92): s.win(((-11,5),(11,5)),t,0.9,1.4,3.2); s.win(((-11,5),(11,5)),t,0.9,4.2,6.0)
    for t in (0.25,0.55,0.82): s.win(((11,-5),(-11,-5)),t,0.9,1.4,3.2); s.win(((11,-5),(-11,-5)),t,0.9,4.2,6.0)
    s.win(((11,-5),(11,5)),0.3,1.1,0.2,2.6,'door'); s.win(((11,-5),(-11,-5)),0.5,2.2,0.6,3.4,'door')
    # Stage 3: materials/refinement
    s.box(-8.5,-5.5,-3.5,-1.2,9.0,10.2,mat='wall'); s.roof_gable(-8.5,-5.5,-3.5,-1.2,10.2,11.0,axis='u',over=0.15)
    s.chimney(7,0,8.6,10.6,0.7)
    s.box(3.5,7.5,-6.6,-5,0,0.7,mat='trim')
    s.band(0,11,-5,5,3.55,3.75,mat='trim',off=0.05)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.0m/total 10.5m from nomination dimensions/storeys + photo proportion; Overture height not used as authority.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
