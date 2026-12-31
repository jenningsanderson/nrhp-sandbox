#!/usr/bin/env python3
"""Moqui Ranger Station (93000521), Off US 180 N of Tusayan, Kaibab NF, Tusayan.
Evidence (text+photos): Section 7 + photo viewed: Moqui Ranger Station 1939-42, 6 stone buildings: battered random-ashlar sandstone/sandy-limestone veneer (rose-coloured), moderately pitched gable roofs cedar shakes, exposed log purlins/rafters wide eaves, gable ends horizontal beveled siding, 4/1-6/1 wood sash, dwelling massive external stone chimney near entry. Photo: long stone dwelling, two stone chimneys, grouped windows, entry steps at chimney end.
MATCH: Nearest 122.6 m2 at 12.1 m score 27.9; 'Tusayan Ranger Station' 316.8 m2 at 135 m is later office across road per Section 7, rejected. Modelled as dwelling-type stone building; which of 6 contributors uncertain. GERS 87cb1a0c-0c99-463b-a074-4babc5ca2abc v4 score 27.9 dist 12.1m area 122.6m2.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at -99.29deg (footprint longest edge),
u -6.3..6.3m, v -4.9..4.9m; openings on modelled walls, not bbox.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="93000521"; NAME="Moqui Ranger Station"; GERS="87cb1a0c-0c99-463b-a074-4babc5ca2abc"
ANG=-99.29; EAVE=3.4; TOTAL=6.1
WALL=[0.62, 0.48, 0.38, 1]; ROOF=[0.42, 0.34, 0.26, 1]; ACCENT=[0.28, 0.22, 0.17, 1]; TEXTURE="stone"
ANCHOR=(-112.12116070,35.98784242)
FOOTPRINTS=[
 {'gersId': '87cb1a0c-0c99-463b-a074-4babc5ca2abc', 'version': 4, 'outline': [[-112.121203, 35.9879055], [-112.1212255, 35.9877934], [-112.1211184, 35.9877794], [-112.1210959, 35.9878914], [-112.121203, 35.9879055]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000554b3acac1075cc0ee04fbaf73fe41403d7c9928c2075cc0321a9e0370fe414068bc6367c0075cc0cd542d8e6ffe4140808b0409c0075cc0f57fb33973fe4140554b3acac1075cc0ee04fbaf73fe4140",-112.12116070,35.98784242)
T,_th=uv_transform(ANG)

def stage1():
    s=UVSculptor(PTS,T,_th)
    s.walls(-6.3,6.3,-4.9,4.9,0,3.4)            # battered stone walls (read via stone texture)
    s.roof_gable(-6.3,6.3,-4.9,4.9,3.4,6.1,axis='u',over=0.8,gable='trim')  # cedar shakes; beveled-siding gable ends
    return s
def stage2(s):
    F=((-6.3,4.9),(6.3,4.9)); Bk=((6.3,-4.9),(-6.3,-4.9))
    for t in (0.13,0.23,0.45,0.55,0.72):        # grouped sash as photographed
        s.win(F,t,0.95,1.05,2.65)
    for t in (0.18,0.42,0.66,0.88): s.win(Bk,t,1.05,1.05,2.6)
    s.win(F,0.90,1.05,0.2,2.45,'door')          # entry on long side near chimney end
    E=((6.3,4.9),(6.3,-4.9)); s.win(E,0.5,0.9,1.05,2.5)  # chimney gable-end window
    W=((-6.3,-4.9),(-6.3,4.9)); s.win(W,0.5,1.0,1.05,2.55); s.win(W,0.5,0.6,4.0,4.9)
def stage3(s):
    s.chimney(6.85,0,0,7.3,1.35,mat='wall')      # massive external stone chimney
    s.chimney(-3.4,0,5.0,7.0,0.85,mat='wall')    # second stone chimney in photo
    s.steps(((-6.3,4.9),(6.3,4.9)),0.90,w=1.8,top=0.5,n=3)  # entry steps, long side
    s.brackets(((-6.3,4.9),(6.3,4.9)),3.3,n=12) # exposed log rafters/purlins
    s.brackets(((6.3,-4.9),(-6.3,-4.9)),3.3,n=12)
    s.band(-6.3,6.3,-4.9,4.9,0,0.55,mat='wall',off=0.20)   # battered stone base, stepped
    s.band(-6.3,6.3,-4.9,4.9,0.55,1.05,mat='wall',off=0.10)

def build():
    s=stage1(); stage2(s); stage3(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.4/total 6.1 m from photo; Overture 3.57 m near eave.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
