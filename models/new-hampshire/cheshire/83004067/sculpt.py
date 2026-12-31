#!/usr/bin/env python3
"""Piper, Solomon, Farm (83004067), Valley Rd., Dublin.
Evidence read/viewed: NPS nomination Text (Dublin MRA inventory form) + Photos PDF, cache-cheshire-7. Late-18th-c. clapboard frame Cape farmhouse, 1.5 stories, 5-bay facade, narrow window openings, later 2/2 sash replacing 9/6, smaller replacement central chimney, small 1-story wing (once woodshed) attached to east end. Photo 1 viewed: long low weathered-white Cape, central door, 2 windows each side, small wing right with door/window, dark shingle roof.
MATCH: Chosen 51ce87bd v4 score24.5 dist15.5m area107.9m2 (reassigned from top candidate f53ed21d). Duplicate NRHP point shared with 83004065 Rufus Piper: top tall footprint assigned to Rufus 2.5-story front block; this elongated 9.6x16.4m footprint fits Solomon 1.5-story Cape-plus-wing. Assumptive identity_held; alternative that 51ce87bd is Rufus ell/barn cannot be eliminated from tranche data alone. Anchor = footprint ring vertex-mean, never NRHP point [-72.00098767099996, 42.87281672600005].
Frame: u east, v north (ANG=0), explicit dimensions inside footprint outline.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="83004067"; NAME="Piper, Solomon, Farm"; GERS="51ce87bd-a8c8-4d5a-808a-b06972801302"
ANG=0.0; EAVE=2.9; TOTAL=5.6
WALL=[0.84, 0.82, 0.77, 1]; ROOF=[0.35, 0.33, 0.3, 1]; ACCENT=[0.32, 0.22, 0.18, 1]; TEXTURE="clapboard"  # brick chimney + dark sash, not white; TEXTURE="clapboard"
ANCHOR=(-72.0007743, 42.8726783)
FOOTPRINTS=[{'gersId': '51ce87bd-a8c8-4d5a-808a-b06972801302', 'version': 4, 'outline': [[-72.000828, 42.8726587], [-72.000778, 42.8726537], [-72.000784, 42.8726209], [-72.0007366, 42.8726162], [-72.0007109, 42.8727552], [-72.0008083, 42.8727649], [-72.000828, 42.8726587]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000f33ae2900d0052c0f288c047b36f45409a232bbf0c0052c0e01dcf1db36f45400b9755d80c0052c02ea7a90ab26f4540413a86110c0052c0db7a3ce3b16f45400c10bba50b0052c0fcb44071b66f45402f84413e0d0052c0614c9fc2b66f4540f33ae2900d0052c0f288c047b36f4540",-72.0007743,42.8726783)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-3.8,3.8,-1.0,9.0,0,EAVE)  # Cape main block, long axis north-south
    s.roof_gable(-3.8,3.8,-1.0,9.0,EAVE,TOTAL,axis='v',over=0.35)
    s.walls(-3.0,3.2,-5.8,-1.0,0,2.4)  # small 1-story east woodshed wing, subordinate
    s.roof_gable(-3.0,3.2,-5.8,-1.0,2.4,4.0,axis='v',over=0.3)
    W=((-3.8,9.0),(-3.8,-1.0))  # 5-bay facade west
    for t in (0.14,0.32,0.68,0.86): s.win(W,t,0.72,0.95,2.55)  # narrow Cape openings, regular rhythm
    s.win(W,0.5,1.1,0.15,2.6,'door')
    E=((3.8,-1.0),(3.8,9.0))
    for t in (0.25,0.55,0.85): s.win(E,t,0.85,0.95,2.5)
    for seg in (((-3.8,-1.0),(3.8,-1.0)),((3.8,9.0),(-3.8,9.0))):
        s.win(seg,0.5,0.8,1.0,2.5); s.win(seg,0.5,0.65,3.5,4.7)
    WW=((-3.0,-1.0),(-3.0,-5.8)); s.win(WW,0.35,0.8,0.9,2.3); s.win(WW,0.75,1.0,0.15,2.35,'door')
    s.chimney(0.0,4.0,4.9,6.3,w=0.7,mat='accent')  # smaller replacement central brick chimney
    s.band(-3.8,3.8,-1.0,9.0,2.68,2.9,mat='trim',off=0.07)
    s.steps(W,0.5,w=1.7,top=0.28,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 2.9m/total 5.6m Cape (wing 2.6/4.6m) from 1.5-story form + photo.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
