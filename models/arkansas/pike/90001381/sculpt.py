#!/usr/bin/env python3
"""Rosenwald School (90001381), AR 26, Delight.
Evidence: c.1938 WPA Rosenwald School, one-story frame novelty siding, cast-concrete foundation, rectangular gable-roof building composition shingles, south front half-porch gable roof concrete steps/floor four wood columns, north eight 9/9 double-hung windows + two smaller stage windows east, south symmetrical two small + two large nine-pane stationary windows, east stage/restroom end with two doors (photos), c.1943 cafeteria west not modelled. Section 7 read, photos viewed (Photos PDF placeholder).
MATCH: score 39.5, dist 0.5m, area 233.9m2, margin 16.7 over Harrison Church 641.9m2 at 17.2m (rejected: church, too large); 24.4x11.9m skewed outline fits long school + east restroom projection. Identity confident.
Frame: u at 9deg from east, v=u+90. Anchor=footprint ring vertex-mean, never NRHP point.
No procedural generator; explicit dimensions from evidence."""
import math, sys
from pathlib import Path
REF="90001381"; NAME="Rosenwald School"; GERS="f8cd92b2-2728-4ade-9cc4-22693cbbd00e"
ANG=9; EAVE=3.6; TOTAL=6.2
WALL=[0.9, 0.88, 0.82, 1]; ROOF=[0.35, 0.33, 0.3, 1]; ACCENT=[0.5, 0.46, 0.4, 1]; TEXTURE="clapboard"
ANCHOR=(-93.454848225, 34.03707845)
FOOTPRINTS=[{'gersId': 'f8cd92b2-2728-4ade-9cc4-22693cbbd00e', 'version': 4, 'outline': [[-93.4547109, 34.0370606], [-93.4547369, 34.0371475], [-93.4549856, 34.0370963], [-93.4549595, 34.0370094], [-93.4547109, 34.0370606]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000009f28bffb195d57c02d7cd866be0441403472cc681a5d57c068d0d03fc1044140a909ec7b1e5d57c0bca65192bf0441404a60730e1e5d57c0825259b9bc0441409f28bffb195d57c02d7cd866be044140",-93.454848225,34.03707845)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-12,9,-5,5,0,3.6); s.roof_gable(-12,9,-5,5,3.6,6.2,axis='u',over=0.45)
    s.walls(9,12.2,-4,4,0,3.0); s.roof_gable(9,12.2,-4,4,3.0,4.6,axis='u',over=0.35)
    s.box(-5,3,-7.2,-5,0.3,0.55,mat='trim'); s.roof_gable(-5.3,3.3,-7.4,-4.8,3.1,4.7,axis='v',over=0.3)
    # Stage 2: openings/features
    for i in range(8): s.win(((-11,5),(8,5)),(i+0.5)/8,1.15,1.0,2.9)
    for t in (0.3,0.7): s.win(((9,5),(12,5)),t,0.8,1.4,2.6)
    F=((-12,-5),(9,-5))
    for t in (0.12,0.88): s.win(F,t,0.9,1.5,2.7)
    for t in (0.30,0.70): s.win(F,t,1.5,1.0,2.9)
    s.win(F,0.42,1.1,0.55,2.7,'door'); s.win(F,0.58,1.1,0.55,2.7,'door')
    s.win(((12.2,-4),(12.2,4)),0.28,1.0,0.1,2.5,'door'); s.win(((12.2,-4),(12.2,4)),0.72,1.0,0.1,2.5,'door')
    # Stage 3: materials/refinement
    for u in (-4.6,-1.8,1.0,2.8): s.column(u,-6.9,0.55,3.15,0.1)
    s.steps(((-5,-7.2),(3,-7.2)),0.5,w=2.4,top=0.55,n=3)
    s.win(((9,-5.05),(9,5)),0.5,0.8,4.3,5.1,'disc'); s.win(((-12,5),(-12,-5)),0.5,0.8,4.3,5.1,'disc')
    s.chimney(-8,0,5.4,6.8,0.6)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.6m/total 6.2m from nomination form, photo proportion and footprint scale; Overture height 3.3870205879211426 not directly used.",photo_credit="NRHP nomination Text PDF photo pages")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
