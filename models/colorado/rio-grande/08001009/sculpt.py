#!/usr/bin/env python3
"""Spruce Lodge (08001009), 29431 W. US Hwy. 160, South Fork.
Evidence (text+photos): 1927 main lodge rectangular 40x91ft log hipped asphalt roof wide overhanging eaves boxed cornices, 2 brick chimneys, white daubing square-notched corners, concrete basement, two-story full-width south porch round posts 5 steps rail balustrade; Chalet/woodshed excluded. Photo 1 viewed (trees).
MATCH: point-in score90; chosen GERS ddb2a60e-5d8b-4d6e-b3d3-8d5b6a00faee v1 score90.0 dist0.0m area243.9m2. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 19.7m at 107.2deg, v depth 12.3m, front facade at +v (street side inference where not documented).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='08001009'; NAME='Spruce Lodge'; GERS='ddb2a60e-5d8b-4d6e-b3d3-8d5b6a00faee'
ANG=107.2; EAVE=6.5; TOTAL=8.8; W=19.7; D=12.3
WALL=[0.45, 0.33, 0.24, 1]; ROOF=[0.25, 0.24, 0.26, 1]; ACCENT=[0.92,0.90,0.84,1]; TEXTURE='log'
ANCHOR=(-106.623907025, 37.6726345)
FOOTPRINTS=[{"gersId":'ddb2a60e-5d8b-4d6e-b3d3-8d5b6a00faee',"version":1,"outline":[[-106.6238732, 37.6727359], [-106.624007, 37.6727033], [-106.6239408, 37.6725331], [-106.6238071, 37.6725657], [-106.6238732, 37.6727359]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000500000075b6db89eda75ac02dacc0351cd64240685e0ebbefa75ac0a5b448241bd64240f7a864a5eea75ac01ffd8a9015d64240ce609d74eca75ac0a7f402a216d6424075b6db89eda75ac02dacc0351cd64240',-106.623907025,37.6726345)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_hip(-W2,W2,-D2,D2,EAVE,8.8,3.9,over=0.45)
    # Stage 2: openings/features
    s.win(F,0.12,1.05,0.9,2.8,"rect")
    s.win(F,0.272,1.05,0.9,2.8,"rect")
    s.win(F,0.424,1.05,0.9,2.8,"rect")
    s.win(F,0.576,1.05,0.9,2.8,"rect")
    s.win(F,0.728,1.05,0.9,2.8,"rect")
    s.win(F,0.88,1.05,0.9,2.8,"rect")
    s.win(Bk,0.12,1.05,0.9,2.8,"rect")
    s.win(Bk,0.31,1.05,0.9,2.8,"rect")
    s.win(Bk,0.5,1.05,0.9,2.8,"rect")
    s.win(Bk,0.69,1.05,0.9,2.8,"rect")
    s.win(Bk,0.88,1.05,0.9,2.8,"rect")
    s.win(Lf,0.18,1.0,0.9,2.8,"rect"); s.win(Rt,0.18,1.0,0.9,2.8,"rect")
    s.win(Lf,0.393,1.0,0.9,2.8,"rect"); s.win(Rt,0.393,1.0,0.9,2.8,"rect")
    s.win(Lf,0.607,1.0,0.9,2.8,"rect"); s.win(Rt,0.607,1.0,0.9,2.8,"rect")
    s.win(Lf,0.82,1.0,0.9,2.8,"rect"); s.win(Rt,0.82,1.0,0.9,2.8,"rect")
    s.win(F,0.12,1.05,4.25,6.05,"rect")
    s.win(F,0.272,1.05,4.25,6.05,"rect")
    s.win(F,0.424,1.05,4.25,6.05,"rect")
    s.win(F,0.576,1.05,4.25,6.05,"rect")
    s.win(F,0.728,1.05,4.25,6.05,"rect")
    s.win(F,0.88,1.05,4.25,6.05,"rect")
    s.win(Bk,0.12,1.05,4.25,6.05,"rect")
    s.win(Bk,0.31,1.05,4.25,6.05,"rect")
    s.win(Bk,0.5,1.05,4.25,6.05,"rect")
    s.win(Bk,0.69,1.05,4.25,6.05,"rect")
    s.win(Bk,0.88,1.05,4.25,6.05,"rect")
    s.win(Lf,0.18,1.0,4.25,6.05,"rect"); s.win(Rt,0.18,1.0,4.25,6.05,"rect")
    s.win(Lf,0.393,1.0,4.25,6.05,"rect"); s.win(Rt,0.393,1.0,4.25,6.05,"rect")
    s.win(Lf,0.607,1.0,4.25,6.05,"rect"); s.win(Rt,0.607,1.0,4.25,6.05,"rect")
    s.win(Lf,0.82,1.0,4.25,6.05,"rect"); s.win(Rt,0.82,1.0,4.25,6.05,"rect")
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,0.0,0.55,mat="trim",off=0.07)  # foundation/watertable
    s.band(-W2,W2,-D2,D2,3.07,3.30,mat="trim",off=0.06)
    s.prism([(-7.0,D2),(7.0,D2),(7.0,D2+1.9),(-7.0,D2+1.9)],3.05,3.25,mat="roof",cap="roof")  # porch/canopy roof
    s.prism([(-7.0,D2),(7.0,D2),(7.0,D2+1.9),(-7.0,D2+1.9)],0.28,0.48,mat="trim",cap="trim")  # porch deck
    s.column(-7.0,D2+1.65,0.48,3.05,0.12)
    s.column(-3.5,D2+1.65,0.48,3.05,0.12)
    s.column(0.0,D2+1.65,0.48,3.05,0.12)
    s.column(3.5,D2+1.65,0.48,3.05,0.12)
    s.column(7.0,D2+1.65,0.48,3.05,0.12)
    s.rail(((-7.0,D2+1.8),(7.0,D2+1.8)),3.25,4.05,n=12)
    s.prism([(8.0,-0.4),(8.8,-0.4),(8.8,0.4),(8.0,0.4)],6.6,9.4,mat="wall",cap="trim")  # chimney
    s.prism([(-8.8,-0.4),(-8.0,-0.4),(-8.0,0.4),(-8.8,0.4)],6.6,9.4,mat="wall",cap="trim")  # chimney
    s.steps(F,0.5,w=2.4,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.5m/total 8.8m from nomination stories/form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
