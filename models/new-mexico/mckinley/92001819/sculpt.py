#!/usr/bin/env python3
"""Vogt, Evon Zartman, Ranch House (92001819), 1 mi. S of Ramah, 500 ft. E of NM 53, Ramah.
Evidence: Single-story irregular vernacular bungalow, sandstone/adobe walls, asphalt gable roofs, enclosed wooden south front porch with awning windows, bay window east kitchen, large external sandstone/lava chimney west gable, varied windows, faces south. Photos viewed.
MATCH: score 38.2 nearest 1.8m; footprint 79m2 is part of irregular house, model at fuller house extent centred near anchor. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 16m at 180deg, v depth 10m, front facade at +v, centre offset (0,1.5).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="92001819"; NAME='Vogt, Evon Zartman, Ranch House'; GERS="d160bc3a-5715-4647-b447-4d0fe8828834"
ANG=180; EAVE=3.3; TOTAL=5.9; W=16; D=10; CU=0; CV=1.5
WALL=[0.74, 0.6, 0.44, 1]; ROOF=[0.34, 0.31, 0.29, 1]; ACCENT=[0.24, 0.15, 0.09, 1]; TEXTURE='stone'
ANCHOR=(-108.48395182,35.12080447)
FOOTPRINTS=[
 {'gersId': 'd160bc3a-5715-4647-b447-4d0fe8828834', 'version': 4, 'outline': [[-108.4839499, 35.1208752], [-108.4840077, 35.1207505], [-108.4839538, 35.1207338], [-108.4838959, 35.1208584], [-108.4839499, 35.1208752]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000005000000c2590009f91e5bc0e072abd6788f4140c8a06efbf91e5bc0e23c9cc0748f414098f15b19f91e5bc0ca428534748f4140c84a8226f81e5bc034b9bd49788f4140c2590009f91e5bc0e072abd6788f4140',-108.48395182,35.12080447)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=CU-W/2,CU+W/2,CV-D/2,CV+D/2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    # Stage 6 fix round (see README); stage 5: (judge HELD): irregular L volumes/intersecting gables, enclosed porch with awning-window band, prism bay window, large external chimney, varied sparse windows
    s=UVSculptor(PTS,T,_th)
    # irregular L: main bungalow + offset kitchen wing, intersecting gables, low eaves
    s.walls(U0+1,CU+3.5,V0+1,V1-1.5,0,3.15)
    s.roof_gable(U0+1,CU+3.5,V0+1,V1-1.5,3.15,5.5,axis='u',over=0.45)
    s.walls(CU+2,U1+0.5,V0-1.5,V1-3.5,0,2.95)
    s.roof_gable(CU+2,U1+0.5,V0-1.5,V1-3.5,2.95,5.0,axis='v',over=0.4)
    # enclosed south porch: solid base, awning-window band, shed roof
    s.box(U0+1.4,CU+2.8,V1-1.5,V1+0.9,0,0.85,mat='wall')
    s.walls(U0+1.4,CU+2.8,V1-1.5,V1+0.9,0.85,2.75)
    s.roof_shed_v(U0+1.2,CU+3.0,V1-1.7,V1+1.15,3.35,2.85,over=0.12)
    for t in (0.18,0.42,0.66,0.88): s.win(((U0+1.4,V1+0.9),(CU+2.8,V1+0.9)),t,1.35,1.15,2.5,'rect')
    s.win(((U0+1.4,V1+0.9),(CU+2.8,V1+0.9)),0.54,1.25,0.12,2.55,'door')
    # bay window on kitchen wing (prism bay + hip cap)
    s.prism([(U1+0.5,CV-2.2),(U1+1.9,CV-1.2),(U1+1.9,CV+1.2),(U1+0.5,CV+2.2)],0.55,2.7,mat='wall')
    s.pyramid(U1+1.15,CV,1.05,1.75,2.7,3.45)
    s.win(((U1+1.9,CV-1.2),(U1+1.9,CV+1.2)),0.5,1.5,0.95,2.45,'rect')
    # large external sandstone/lava chimney at west gable
    s.box(U0-0.15,U0+1.25,CV-0.85,CV+0.85,0,5.9,mat='accent')  # dark lava chimney
    s.box(U0-0.32,U0+1.42,CV-1.02,CV+1.02,5.9,6.25,mat='accent')
    # varied windows, sparse rear
    s.win(Lf,0.62,0.85,1.2,2.35,'rect'); s.win(Rt,0.3,1.15,1.0,2.5,'rect')
    s.win(Bk,0.35,0.95,1.15,2.4,'rect'); s.win(Bk,0.72,0.7,1.45,2.3,'rect')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.3m/total 5.9m from nomination form + photo proportion; Overture height not relied on.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=6,wall_color_from_stage=6))  # stage 6: light texture + wall baseColorFactor
if __name__=="__main__":
    main()
