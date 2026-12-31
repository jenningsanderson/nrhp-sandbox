#!/usr/bin/env python3
"""Volunteer Lookout Cabin (87002481), Kaibab National Forest, Bellemont.
Evidence (photos-only, text not digitized): Text not digitized; Photos PDF viewed: 1-story horizontal-siding lookout cabin, steep gable roof light shingles/metal, brick chimney at ridge end, two multi-pane sash windows in long side, plain trim.
MATCH: Nearest 37.2 m2 at 7.2 m score 32.8, margin 11.5 over 26.1 m2 neighbour; cabin size convergence. GERS a9dfa453-1190-4e6f-ac5f-6d787a3655a6 v4 score 32.8 dist 7.2m area 37.2m2.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at -45.26deg (footprint longest edge),
u -3.5..3.4m, v -2.7..2.8m; openings on modelled walls, not bbox.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="87002481"; NAME="Volunteer Lookout Cabin"; GERS="a9dfa453-1190-4e6f-ac5f-6d787a3655a6"
ANG=-45.26; EAVE=2.6; TOTAL=4.4
WALL=[0.36, 0.28, 0.2, 1]; ROOF=[0.72, 0.7, 0.66, 1]; ACCENT=[0.22, 0.18, 0.14, 1]; TEXTURE="clapboard"
ANCHOR=(-111.89559075,35.21803700)
FOOTPRINTS=[
 {'gersId': 'a9dfa453-1190-4e6f-ac5f-6d787a3655a6', 'version': 4, 'outline': [[-111.895543, 35.218032], [-111.895595, 35.218076], [-111.895639, 35.218042], [-111.895586, 35.217998], [-111.895543, 35.218032]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000005a4a969350f95bc0a1bdfa78e89b414083ddb06d51f95bc0710514eae99b41406b813d2652f95bc0c493ddcce89b41405930f14751f95bc0f54bc45be79b41405a4a969350f95bc0a1bdfa78e89b4140",-111.89559075,35.21803700)
T,_th=uv_transform(ANG)

def stage1():
    s=UVSculptor(PTS,T,_th)
    s.walls(-3.5,3.4,-2.7,2.8,0,2.6)
    s.roof_gable(-3.5,3.4,-2.7,2.8,2.6,4.4,axis='u',over=0.5)
    return s
def stage2(s):
    F=((-3.5,2.8),(3.4,2.8))
    s.win(F,0.24,1.0,0.95,2.15); s.win(F,0.76,1.0,0.95,2.15)  # two multi-pane windows in photo
    Bk=((3.4,-2.7),(-3.5,-2.7)); s.win(Bk,0.35,0.95,0.95,2.1); s.win(Bk,0.75,0.95,0.95,2.1)
    G=((-3.5,2.8),(-3.5,-2.7)); s.win(G,0.5,0.95,0.15,2.15,'door')  # gable-end door, inferred
    E=((3.4,-2.7),(3.4,2.8)); s.win(E,0.5,0.8,1.05,2.0)
def stage3(s):
    s.chimney(2.95,0,3.9,5.15,0.62,mat='accent')  # brick chimney at ridge end in photo
    s.steps(((-3.5,2.8),(-3.5,-2.7)),0.5,w=1.3,top=0.35,n=2)
    s.band(-3.5,3.4,-2.7,2.8,2.42,2.62,mat='trim',off=0.06)

def build():
    s=stage1(); stage2(s); stage3(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 2.6/total 4.4 m from window/door proportion in photo.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
