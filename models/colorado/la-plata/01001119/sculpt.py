#!/usr/bin/env python3
"""Durango High School (01001119), 201 E. 12th St., Durango.
Evidence (text+photos): Classical Revival 3-story (north wing steps to 1) buff brick school, concrete foundation, flat roofs with balustrades, terra-cotta copings/curved parapet over main entry, terra-cotta ornament. Photo 1 viewed: symmetrical brick school, arched central entry.
MATCH: point-in score90; chosen GERS 5dece7ba-4fe8-4492-9ec7-47811f755d33 v2 score90.0 dist0.0m area1497.4m2. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 48.8m at 75.2deg, v depth 30.7m, front facade at +v (street side inference where not documented).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='01001119'; NAME='Durango High School'; GERS='5dece7ba-4fe8-4492-9ec7-47811f755d33'
ANG=75.2; EAVE=11.0; TOTAL=12.0; W=48.8; D=30.7
WALL=[0.78, 0.68, 0.55, 1]; ROOF=[0.62, 0.36, 0.28, 1]; ACCENT=[0.92,0.90,0.84,1]; TEXTURE='brick'
ANCHOR=(-107.87813466, 37.276838175)
FOOTPRINTS=[{"gersId":'5dece7ba-4fe8-4492-9ec7-47811f755d33',"version":2,"outline":[[-107.8783526, 37.276629], [-107.8783347, 37.2766835], [-107.8780545, 37.276625], [-107.8780737, 37.2765665], [-107.8779802, 37.2765469], [-107.8778983, 37.2767952], [-107.8779946, 37.2768153], [-107.8780034, 37.2767887], [-107.8780536, 37.2767992], [-107.8779838, 37.2770114], [-107.8780277, 37.2770205], [-107.8779794, 37.2771671], [-107.878088, 37.2771897], [-107.8781494, 37.2770032], [-107.8781726, 37.277008], [-107.8782258, 37.2768466], [-107.8782691, 37.2768557], [-107.8782632, 37.2768735], [-107.8783537, 37.2768924], [-107.8784349, 37.2766461], [-107.8783526, 37.276629]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000015000000d2d6d2ed36f85ac006103e9468a3424049dcbea236f85ac0e1eb6b5d6aa34240c366800b32f85ac0c520b07268a34240933e085c32f85ac0a855f48766a342404662ddd330f85ac0b4a789e365a34240b2ed597c2ff85ac04bd86d066ea342402244431031f85ac027440aaf6ea34240b7312c3531f85ac08033e7cf6da34240a508ba0732f85ac08cc7fb276ea34240bddaf6e230f85ac041cf0b1c75a34240db1e189b31f85ac029e9616875a34240f36382d030f85ac07a0327367aa34240a5c0029832f85ac0df24bcf37aa3424021808a9933f85ac0957142d774a34240924fd9fa33f85ac07d5d86ff74a342403860fcd934f85ac020819ab56fa342409765998f35f85ac0089bf00170a34240f151da7635f85ac085d0419770a3424085f46ff236f85ac06741cd3571a3424090ca034738f85ac07108b02369a34240d2d6d2ed36f85ac006103e9468a34240',-107.87813466,37.276838175)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.prism([(-W2,-D2),(W2,-D2),(W2,D2),(-W2,D2)],EAVE,TOTAL,mat="roof",cap="roof")
    # Stage 2: openings/features
    s.win(F,0.12,1.05,0.9,3.22,"arch")
    s.win(F,0.247,1.05,0.9,3.22,"arch")
    s.win(F,0.373,1.05,0.9,3.22,"arch")
    s.win(F,0.5,1.7,0.12,2.90,"door")
    s.win(F,0.627,1.05,0.9,3.22,"arch")
    s.win(F,0.753,1.05,0.9,3.22,"arch")
    s.win(F,0.88,1.05,0.9,3.22,"arch")
    s.win(Bk,0.12,1.05,0.9,3.22,"arch")
    s.win(Bk,0.272,1.05,0.9,3.22,"arch")
    s.win(Bk,0.424,1.05,0.9,3.22,"arch")
    s.win(Bk,0.576,1.05,0.9,3.22,"arch")
    s.win(Bk,0.728,1.05,0.9,3.22,"arch")
    s.win(Bk,0.88,1.05,0.9,3.22,"arch")
    s.win(Lf,0.18,1.0,0.9,3.22,"arch"); s.win(Rt,0.18,1.0,0.9,3.22,"arch")
    s.win(Lf,0.308,1.0,0.9,3.22,"arch"); s.win(Rt,0.308,1.0,0.9,3.22,"arch")
    s.win(Lf,0.436,1.0,0.9,3.22,"arch"); s.win(Rt,0.436,1.0,0.9,3.22,"arch")
    s.win(Lf,0.564,1.0,0.9,3.22,"arch"); s.win(Rt,0.564,1.0,0.9,3.22,"arch")
    s.win(Lf,0.692,1.0,0.9,3.22,"arch"); s.win(Rt,0.692,1.0,0.9,3.22,"arch")
    s.win(Lf,0.82,1.0,0.9,3.22,"arch"); s.win(Rt,0.82,1.0,0.9,3.22,"arch")
    s.win(F,0.12,1.05,4.67,6.88,"arch")
    s.win(F,0.247,1.05,4.67,6.88,"arch")
    s.win(F,0.373,1.05,4.67,6.88,"arch")
    s.win(F,0.5,1.05,4.67,6.88,"arch")
    s.win(F,0.627,1.05,4.67,6.88,"arch")
    s.win(F,0.753,1.05,4.67,6.88,"arch")
    s.win(F,0.88,1.05,4.67,6.88,"arch")
    s.win(Bk,0.12,1.05,4.67,6.88,"arch")
    s.win(Bk,0.272,1.05,4.67,6.88,"arch")
    s.win(Bk,0.424,1.05,4.67,6.88,"arch")
    s.win(Bk,0.576,1.05,4.67,6.88,"arch")
    s.win(Bk,0.728,1.05,4.67,6.88,"arch")
    s.win(Bk,0.88,1.05,4.67,6.88,"arch")
    s.win(Lf,0.18,1.0,4.67,6.88,"arch"); s.win(Rt,0.18,1.0,4.67,6.88,"arch")
    s.win(Lf,0.308,1.0,4.67,6.88,"arch"); s.win(Rt,0.308,1.0,4.67,6.88,"arch")
    s.win(Lf,0.436,1.0,4.67,6.88,"arch"); s.win(Rt,0.436,1.0,4.67,6.88,"arch")
    s.win(Lf,0.564,1.0,4.67,6.88,"arch"); s.win(Rt,0.564,1.0,4.67,6.88,"arch")
    s.win(Lf,0.692,1.0,4.67,6.88,"arch"); s.win(Rt,0.692,1.0,4.67,6.88,"arch")
    s.win(Lf,0.82,1.0,4.67,6.88,"arch"); s.win(Rt,0.82,1.0,4.67,6.88,"arch")
    s.win(F,0.12,1.05,8.33,10.55,"arch")
    s.win(F,0.247,1.05,8.33,10.55,"arch")
    s.win(F,0.373,1.05,8.33,10.55,"arch")
    s.win(F,0.5,1.05,8.33,10.55,"arch")
    s.win(F,0.627,1.05,8.33,10.55,"arch")
    s.win(F,0.753,1.05,8.33,10.55,"arch")
    s.win(F,0.88,1.05,8.33,10.55,"arch")
    s.win(Bk,0.12,1.05,8.33,10.55,"arch")
    s.win(Bk,0.272,1.05,8.33,10.55,"arch")
    s.win(Bk,0.424,1.05,8.33,10.55,"arch")
    s.win(Bk,0.576,1.05,8.33,10.55,"arch")
    s.win(Bk,0.728,1.05,8.33,10.55,"arch")
    s.win(Bk,0.88,1.05,8.33,10.55,"arch")
    s.win(Lf,0.18,1.0,8.33,10.55,"arch"); s.win(Rt,0.18,1.0,8.33,10.55,"arch")
    s.win(Lf,0.308,1.0,8.33,10.55,"arch"); s.win(Rt,0.308,1.0,8.33,10.55,"arch")
    s.win(Lf,0.436,1.0,8.33,10.55,"arch"); s.win(Rt,0.436,1.0,8.33,10.55,"arch")
    s.win(Lf,0.564,1.0,8.33,10.55,"arch"); s.win(Rt,0.564,1.0,8.33,10.55,"arch")
    s.win(Lf,0.692,1.0,8.33,10.55,"arch"); s.win(Rt,0.692,1.0,8.33,10.55,"arch")
    s.win(Lf,0.82,1.0,8.33,10.55,"arch"); s.win(Rt,0.82,1.0,8.33,10.55,"arch")
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,EAVE-0.55,EAVE,mat="trim",off=0.1)
    s.band(-W2,W2,-D2,D2,0.0,0.55,mat="trim",off=0.07)  # foundation/watertable
    s.band(-W2,W2,-D2,D2,3.49,3.72,mat="trim",off=0.06)
    s.band(-W2,W2,-D2,D2,7.15,7.38,mat="trim",off=0.06)
    s.steps(F,0.5,w=2.4,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 11.0m/total 12.0m from nomination stories/form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
