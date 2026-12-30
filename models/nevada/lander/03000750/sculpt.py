#!/usr/bin/env python3
"""Lander County Courthouse (03000750), 122 Main St., Austin.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF. 1871 two-story brick Greek Revival courthouse, NE-facing, standing-seam metal front-gable roof, symmetrical five-bay front, cast-iron balcony over centered double-leaf entry with second-story door+6-light transom, 6/6 windows jack-arched taller above, circular louvered vent + flagpole in front gable, corbelled brick tympanum band, inscription below gable, six interior brick chimneys (2 each SE/SW/NW), granite foundation. Photos 1-2 viewed.
MATCH: score 90.0 point-in-footprint, margin 56.9 over 299.5m2 neighbour; 9.9x15.7m rectangle fits five-bay front/deep plan. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 9.9m at -51.9deg, v depth 15.7m, front facade at +v.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="03000750"; NAME="Lander County Courthouse"; GERS="f6ea89f7-adfb-43fa-a517-5fb71a7f819a"
ANG=-51.9; EAVE=7.2; TOTAL=9.6; W=9.9; D=15.7
WALL=[0.56, 0.33, 0.27, 1]; ROOF=[0.62, 0.63, 0.65, 1]; ACCENT=[0.2, 0.22, 0.25, 1]; TEXTURE="brick"
ANCHOR=(-117.07056,39.49180155)
FOOTPRINTS=[
 {'gersId': 'f6ea89f7-adfb-43fa-a517-5fb71a7f819a', 'version': 1, 'outline': [[-117.070668, 39.4917934], [-117.0705968, 39.4917228], [-117.070452, 39.4918097], [-117.0705232, 39.4918803], [-117.070668, 39.4917934]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000eb3713d385445dc0bfb10c16f3be4340f2cc70a884445dc04959d0c5f0be434005fc1a4982445dc083adc89ef3be4340fe66bd7383445dc0f90505eff5be4340eb3713d385445dc0bfb10c16f3be4340",-117.07056,39.49180155)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_gable(-W2,W2,-D2,D2,EAVE,TOTAL,axis='v',over=0.35)
    # Stage 2: openings/features
    for t in (0.1,0.3,0.7,0.9):
        s.win(F,t,0.95,1.1,3.1); s.win(F,t,0.95,4.3,6.7)
    s.win(F,0.5,1.5,0.25,2.9,'door'); s.win(F,0.5,1.4,3.9,6.5,'door')
    for t in (0.15,0.35,0.55,0.75,0.92):
        s.win(Lf,t,0.9,1.1,3.0); s.win(Lf,t,0.9,4.3,6.6)
        s.win(Rt,t,0.9,1.1,3.0); s.win(Rt,t,0.9,4.3,6.6)
    s.win(Bk,0.35,0.9,4.3,6.6); s.win(Bk,0.65,0.9,4.3,6.6); s.win(Bk,0.5,1.1,0.25,2.7,'door')
    # Stage 3: materials/refinement
    s.box(-1.15,1.15,D2,D2+0.95,3.55,3.72,mat='trim')  # balcony deck
    s.rail(((-1.15,D2+0.92),(1.15,D2+0.92)),3.72,4.55,n=9)
    s.win(F,0.5,0.85,7.75,8.6,'disc')  # circular gable vent
    s.column(0,D2+0.25,8.1,11.4,0.045,mat='trim')  # gable flagpole
    s.band(-W2,W2,-D2,D2,6.95,7.2,mat='trim',off=0.07)
    s.box(-3.4,3.4,D2,D2+0.09,6.55,6.9,mat='accent')  # inscription band (lettering not modelled)
    for u,v in ((-W2+0.5,-3),( -W2+0.5,3),(W2-0.5,-3),(W2-0.5,3),(-2.5,-D2+0.6),(2.5,-D2+0.6)):
        s.chimney(u,v,7.6,9.3,0.65)
    s.steps(F,0.5,w=2.4,top=0.35,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.2m/total 9.6m from nomination form + photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
