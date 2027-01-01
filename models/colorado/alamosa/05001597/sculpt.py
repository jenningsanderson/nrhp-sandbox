#!/usr/bin/env python3
"""Howard Store (05001597), 8681 Main St., Hooper.
Evidence (text+photos): 1891 false-front commercial store 2165 sq ft elongated 24-4x88-5ft wood frame 2 gabled sections corrugated metal roofs, square brick chimney + gabled cupola on ridge, wood false front decorative cornice brackets, recessed central double doors angled bays plate glass, shed awning. Photo 1 viewed: white false-front store.
MATCH: point-in score90; chosen GERS b18c8bee-f384-4bf7-a578-e7fd47ec8c4c v1 score90.0 dist0.0m area144.8m2. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 7.6m at 0.7deg, v depth 19.1m, front facade at +v (street side inference where not documented).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='05001597'; NAME='Howard Store'; GERS='b18c8bee-f384-4bf7-a578-e7fd47ec8c4c'
ANG=0.7; EAVE=4.2; TOTAL=6.2; W=7.6; D=19.1
WALL=[0.92, 0.9, 0.85, 1]; ROOF=[0.35, 0.35, 0.38, 1]; ACCENT=[0.92,0.90,0.84,1]; TEXTURE='wood/metal'
ANCHOR=(-105.877519525, 37.746486175)
FOOTPRINTS=[{"gersId":'b18c8bee-f384-4bf7-a578-e7fd47ec8c4c',"version":1,"outline":[[-105.8774779, 37.7465728], [-105.8775638, 37.7465719], [-105.8775612, 37.7463996], [-105.8774752, 37.7464004], [-105.8774779, 37.7465728]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('010300000001000000050000009edd109928785ac0a50a90b28fdf4240d3495b012a785ac0694e03ab8fdf4240448f73f629785ac0addfa7058adf424045c3bd8d28785ac054dc5d0c8adf42409edd109928785ac0a50a90b28fdf4240',-105.877519525,37.746486175)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_gable(-W2,W2,-D2,D2,EAVE,5.8,axis="u",over=0.4)
    s.prism([(-W2,D2-0.35),(W2,D2-0.35),(W2,D2+0.15),(-W2,D2+0.15)],0,6.2,mat="wall",cap="wall")  # false front
    # Stage 2: openings/features
    s.win(F,0.12,1.25,0.9,3.75,"rect")
    s.win(F,0.5,1.7,0.12,2.90,"door")
    s.win(F,0.88,1.25,0.9,3.75,"rect")
    s.win(Bk,0.12,1.05,0.9,3.75,"rect")
    s.win(Bk,0.88,1.05,0.9,3.75,"rect")
    s.win(Lf,0.18,1.0,0.9,3.75,"rect"); s.win(Rt,0.18,1.0,0.9,3.75,"rect")
    s.win(Lf,0.34,1.0,0.9,3.75,"rect"); s.win(Rt,0.34,1.0,0.9,3.75,"rect")
    s.win(Lf,0.5,1.0,0.9,3.75,"rect"); s.win(Rt,0.5,1.0,0.9,3.75,"rect")
    s.win(Lf,0.66,1.0,0.9,3.75,"rect"); s.win(Rt,0.66,1.0,0.9,3.75,"rect")
    s.win(Lf,0.82,1.0,0.9,3.75,"rect"); s.win(Rt,0.82,1.0,0.9,3.75,"rect")
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,0.0,0.55,mat="trim",off=0.07)  # foundation/watertable
    s.prism([(-2.7,D2),(2.7,D2),(2.7,D2+1.9),(-2.7,D2+1.9)],3.05,3.25,mat="roof",cap="roof")  # porch/canopy roof
    s.prism([(-2.7,D2),(2.7,D2),(2.7,D2+1.9),(-2.7,D2+1.9)],0.28,0.48,mat="trim",cap="trim")  # porch deck
    s.column(-2.7,D2+1.65,0.48,3.05,0.12)
    s.column(0.0,D2+1.65,0.48,3.05,0.12)
    s.column(2.7,D2+1.65,0.48,3.05,0.12)
    s.prism([(2.0,-0.4),(2.8,-0.4),(2.8,0.4),(2.0,0.4)],3.7,6.3,mat="wall",cap="trim")  # chimney
    s.steps(F,0.5,w=2.4,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.2m/total 6.2m from nomination stories/form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
