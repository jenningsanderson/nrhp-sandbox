#!/usr/bin/env python3
"""West Point Grade School (82000350), Off I-86, Wendell, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF. 1941 Art Deco grade school 40x37ft, concrete-block walls (Flemish bond) on cast-concrete basement, low-pitched roof hipped to short lateral ridge, centred outset porch with flat roof, frieze moulding on squared Tuscan posts/pilasters, multi-light steel casements, original six-light doors with deep transoms, wide concrete stoop, basement entrance left, coal bin and brick exterior chimney right. Photo viewed SSW.
MATCH: Chosen 6e80327a v4 score25.6 dist14.4m area196.4m2, nearest <=25m assumptive flagged; footprint 19x11.4m wider than documented 12.2x11.3m school, modelled at documented size centred in outline. Rejected 9d839bae (193m2 west neighbour) and 8e865395 (129m2 east).
Anchor = footprint ring vertex-mean, never NRHP point. Frame u width 12.2m at 0deg, v depth 11.3m.
STAGE-5 RE-ROOT (match-bug correction): corrected top candidate e02dad71 v4 score39.7 dist0.3m area134.1m2 replaces wrong footprint ~60-150m from NRHP point. Identity check: outline 11.6x11.5m vs documented 40x37ft (12.2x11.3m). Anchor=vertex-mean [-114.79233305, 42.7252455].
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="82000350"; NAME='West Point Grade School'; GERS="e02dad71-5cb5-456d-86a8-e7f32bc3ec34"
ANG=0; EAVE=3.9; TOTAL=5.7; W=11.6; D=11.5
WALL=[0.78, 0.74, 0.66, 1]; ROOF=[0.32, 0.3, 0.28, 1]; ACCENT=[0.18, 0.22, 0.26, 1]; TEXTURE="concrete"  # dark glass
ANCHOR=(-114.79233305,42.7252455)
FOOTPRINTS=[
 {'gersId': 'e02dad71-5cb5-456d-86a8-e7f32bc3ec34', 'version': 4, 'outline': [[-114.7924051, 42.725194], [-114.792263, 42.7251926], [-114.792261, 42.725297], [-114.7924031, 42.7252984], [-114.7924051, 42.725194]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000c06be1c3b6b25cc0b2a03028d35c45402db5de6fb4b25cc08e26721cd35c45405c397b67b4b25cc086713788d65c4540f0ef7dbbb6b25cc0aaebf593d65c4540c06be1c3b6b25cc0b2a03028d35c4540",-114.79233305,42.7252455)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_hip(-W2,W2,-D2,D2,EAVE,TOTAL,3.4,over=0.45)
    s.band(-W2,W2,-D2,D2,0,0.85,mat='trim',off=0.08)  # cast-concrete basement
    s.walls(-2.0,2.0,-D2-1.9,-D2,0,3.35)
    s.box(-2.25,2.25,-D2-2.15,-D2,3.35,3.72,mat='trim')
    F=((-W2,-D2),(W2,-D2))
    s.win(((-2.0,-D2-1.9),(2.0,-D2-1.9)),0.5,1.5,0.55,3.15,'door')
    for u in (-4.6,-2.9,3.4,4.9): s.win(F,(u+W2)/W,1.15,1.35,3.25)
    for t in (0.45,0.75): s.win(((-W2,-D2),(-W2,D2)),t,1.2,1.35,3.25)
    for t in (0.25,0.55): s.win(((W2,D2),(W2,-D2)),t,1.2,1.35,3.25)
    s.win(((-W2,-D2),(-W2,D2)),0.16,1.0,0.55,2.9,'door')  # side classroom door, left near front
    s.win(((W2,D2),(W2,-D2)),0.16,1.0,0.55,2.9,'door')  # side door, right at different position (documented asymmetry)
    for u in (-1.85,1.85): s.column(u,-D2-1.75,0.55,3.35,0.17)
    s.band(-2.0,2.0,-D2-1.9,-D2,3.05,3.35,mat='trim',off=0.1)
    s.chimney(W2+0.35,1.8,0,5.6,0.8,mat='roof')  # brick exterior chimney (dark)
    s.steps(((-2.0,-D2-1.9),(2.0,-D2-1.9)),0.5,w=3.4,top=0.55,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.9m/total 5.7m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
