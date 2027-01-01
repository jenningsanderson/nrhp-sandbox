#!/usr/bin/env python3
"""Warshauer Mansion (74000564), 515 River St., Antonito.
Evidence (text+photos): Two-story pressed-brick mansion full basement, bellcast gables red tile bargeboards, 5 chimneys, flat lintels, 6-light transoms, second-floor balustrades, brackets/dentils/stringcourse. Photo 1 viewed: large brick house twin front gables, chimneys.
MATCH: dist1m score39; chosen GERS e48f783b-3e95-42ad-82a5-5db746d2c739 v4 score39.0 dist1.0m area550.0m2. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 28.0m at 90.2deg, v depth 22.6m, front facade at +v (street side inference where not documented).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='74000564'; NAME='Warshauer Mansion'; GERS='e48f783b-3e95-42ad-82a5-5db746d2c739'
ANG=90.2; EAVE=7.2; TOTAL=10.0; W=28.0; D=22.6
WALL=[0.45, 0.22, 0.18, 1]; ROOF=[0.62, 0.36, 0.28, 1]; ACCENT=[0.92,0.90,0.84,1]; TEXTURE='brick'
ANCHOR=(-106.0105742, 37.07632491)
FOOTPRINTS=[{"gersId":'e48f783b-3e95-42ad-82a5-5db746d2c739',"version":4,"outline":[[-106.0105771, 37.0763788], [-106.0104873, 37.076379], [-106.0104877, 37.0764701], [-106.0107425, 37.0764694], [-106.0107415, 37.0762349], [-106.0105711, 37.0762354], [-106.010571, 37.0762162], [-106.0104932, 37.0762164], [-106.0104937, 37.0763246], [-106.0105769, 37.0763243], [-106.0105771, 37.0763788]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000b0000008aa5924bad805ac0ca0dd0c7c68942407ea1ecd2ab805ac0f48c7dc9c6894240a8209ad4ab805ac0994fb1c5c9894240598b4f01b0805ac08712d2bfc989424070cd1dfdaf805ac02c28b110c289424019326832ad805ac014e6e214c28942404ed2fc31ad805ac07336d373c189424025b5abebab805ac09db58075c18942401994c4edab805ac0ad702601c5894240f5e5bb4aad805ac0ef31a2fec48942408aa5924bad805ac0ca0dd0c7c6894240',-106.0105742,37.07632491)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_gable(-W2,W2,-D2,D2,EAVE,10.0,axis="u",over=0.4)
    # Stage 2: openings/features
    s.win(F,0.12,1.25,0.9,3.15,"rect")
    s.win(F,0.31,1.25,0.9,3.15,"rect")
    s.win(F,0.5,1.7,0.12,2.90,"door")
    s.win(F,0.69,1.25,0.9,3.15,"rect")
    s.win(F,0.88,1.25,0.9,3.15,"rect")
    s.win(Bk,0.12,1.05,0.9,3.15,"rect")
    s.win(Bk,0.373,1.05,0.9,3.15,"rect")
    s.win(Bk,0.627,1.05,0.9,3.15,"rect")
    s.win(Bk,0.88,1.05,0.9,3.15,"rect")
    s.win(Lf,0.18,1.0,0.9,3.15,"rect"); s.win(Rt,0.18,1.0,0.9,3.15,"rect")
    s.win(Lf,0.308,1.0,0.9,3.15,"rect"); s.win(Rt,0.308,1.0,0.9,3.15,"rect")
    s.win(Lf,0.436,1.0,0.9,3.15,"rect"); s.win(Rt,0.436,1.0,0.9,3.15,"rect")
    s.win(Lf,0.564,1.0,0.9,3.15,"rect"); s.win(Rt,0.564,1.0,0.9,3.15,"rect")
    s.win(Lf,0.692,1.0,0.9,3.15,"rect"); s.win(Rt,0.692,1.0,0.9,3.15,"rect")
    s.win(Lf,0.82,1.0,0.9,3.15,"rect"); s.win(Rt,0.82,1.0,0.9,3.15,"rect")
    s.win(F,0.12,1.25,4.6,6.75,"rect")
    s.win(F,0.31,1.25,4.6,6.75,"rect")
    s.win(F,0.5,1.25,4.6,6.75,"rect")
    s.win(F,0.69,1.25,4.6,6.75,"rect")
    s.win(F,0.88,1.25,4.6,6.75,"rect")
    s.win(Bk,0.12,1.05,4.6,6.75,"rect")
    s.win(Bk,0.373,1.05,4.6,6.75,"rect")
    s.win(Bk,0.627,1.05,4.6,6.75,"rect")
    s.win(Bk,0.88,1.05,4.6,6.75,"rect")
    s.win(Lf,0.18,1.0,4.6,6.75,"rect"); s.win(Rt,0.18,1.0,4.6,6.75,"rect")
    s.win(Lf,0.308,1.0,4.6,6.75,"rect"); s.win(Rt,0.308,1.0,4.6,6.75,"rect")
    s.win(Lf,0.436,1.0,4.6,6.75,"rect"); s.win(Rt,0.436,1.0,4.6,6.75,"rect")
    s.win(Lf,0.564,1.0,4.6,6.75,"rect"); s.win(Rt,0.564,1.0,4.6,6.75,"rect")
    s.win(Lf,0.692,1.0,4.6,6.75,"rect"); s.win(Rt,0.692,1.0,4.6,6.75,"rect")
    s.win(Lf,0.82,1.0,4.6,6.75,"rect"); s.win(Rt,0.82,1.0,4.6,6.75,"rect")
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,0.0,0.55,mat="trim",off=0.07)  # foundation/watertable
    s.band(-W2,W2,-D2,D2,3.42,3.65,mat="trim",off=0.06)
    s.prism([(-7.0,D2),(7.0,D2),(7.0,D2+1.9),(-7.0,D2+1.9)],3.05,3.25,mat="roof",cap="roof")  # porch/canopy roof
    s.prism([(-7.0,D2),(7.0,D2),(7.0,D2+1.9),(-7.0,D2+1.9)],0.28,0.48,mat="trim",cap="trim")  # porch deck
    s.column(-7.0,D2+1.65,0.48,3.05,0.12)
    s.column(-3.5,D2+1.65,0.48,3.05,0.12)
    s.column(0.0,D2+1.65,0.48,3.05,0.12)
    s.column(3.5,D2+1.65,0.48,3.05,0.12)
    s.column(7.0,D2+1.65,0.48,3.05,0.12)
    s.chimney(12.6,0,7.8,10.6,0.8)
    s.chimney(-12.6,0,7.8,10.6,0.8)
    s.steps(F,0.5,w=2.4,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.2m/total 10.0m from nomination stories/form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
