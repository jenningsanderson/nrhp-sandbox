#!/usr/bin/env python3
"""Gridley Store (03000752), 247 Water St., Austin.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF. 1863 one-story granite store, south-facing, wood-shingled front-gable roof, simple rectangle, two large front entries (left wider) double-leaf French doors 10+10 lights 5-light transoms, large quoins rear, stone band across front gable at eaves, two square wood bell-support posts above front ridge, rear entry + brick-framed 6-light window, brick flue rear gable, circular tie-rod plate + signs front. Photos 1-3 viewed.
MATCH: score 38.2 dist1.8m margin7.9; 7.9x11.1m fits one-story store; rejected 205.6m2 neighbour NW as oversize/other building. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 7.9m at 175.7deg, v depth 11.1m, front facade at +v.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="03000752"; NAME="Gridley Store"; GERS="692cb8d3-768d-4954-a06f-e37fa8c21dd0"
ANG=175.7; EAVE=3.6; TOTAL=6.2; W=7.9; D=11.1
WALL=[0.58, 0.54, 0.48, 1]; ROOF=[0.42, 0.36, 0.3, 1]; ACCENT=[0.88, 0.86, 0.8, 1]; TEXTURE="stone"
ANCHOR=(-117.062954625,39.489570924999995)
FOOTPRINTS=[
 {'gersId': '692cb8d3-768d-4954-a06f-e37fa8c21dd0', 'version': 1, 'outline': [[-117.0629954, 39.4896238], [-117.0630055, 39.4895235], [-117.0629138, 39.489518], [-117.0629038, 39.4896184], [-117.0629954, 39.4896238]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000001ab3db1d08445dc0ef2b20feabbe4340f67d384808445dc0cd8fbfb4a8be4340e55d9ac706445dc0d3669c86a8be4340d3f2a89d06445dc08ac2d3d0abbe43401ab3db1d08445dc0ef2b20feabbe4340",-117.062954625,39.489570924999995)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_gable(-W2,W2,-D2,D2,EAVE,TOTAL,axis='v',over=0.35)
    # Stage 2: openings/features
    s.win(F,0.32,1.9,0.15,2.75,'door'); s.win(F,0.72,1.45,0.15,2.75,'door')
    s.win(Bk,0.35,1.05,0.15,2.5,'door'); s.win(Bk,0.72,0.8,1.5,2.7)
    # Stage 3: materials/refinement
    s.box(-0.75,-0.55,D2-1.2,D2-1.0,5.6,6.75,mat='accent'); s.box(0.55,0.75,D2-1.2,D2-1.0,5.6,6.75,mat='accent')  # bell posts
    s.chimney(0,-D2+0.7,5.4,6.9,0.6)
    s.win(F,0.5,0.42,4.35,4.77,'disc')  # tie-rod plate
    s.box(-1.7,1.7,D2,D2+0.09,3.85,4.2,mat='trim')  # GRIDLEY STORE sign board
    s.band(-W2,W2,-D2,D2,3.35,3.6,mat='trim',off=0.06)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.6m/total 6.2m from nomination form + photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
