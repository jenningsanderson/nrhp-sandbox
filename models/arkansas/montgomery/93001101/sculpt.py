#!/usr/bin/env python3
"""Womble District Administration House No. 1 (93001101), US 270 N side, E of Mt. Ida, Mt. Ida.
Evidence: Womble District Administration House No. 1 (c.1940 CCC): 1.5-story rectangular frame house, continuous stone base, novelty siding, gable roof composition shingles; south one-bay central glass-enclosed porch with gabled roof running into main gable, louvered vent + board-and-batten pediment, flanking single 6/6 windows; east three 6/6 (two lower, one upper) + wall ladders; north rear screened T + two 6/6; west two 6/6; interior central brick chimney. Garage/storage outbuildings not modelled. Section 7 read.
MATCH: score 33.6, dist 6.4 m, area 134.1 m2, margin 33.6; nearest <=25 m on US 270, assumptive identity_held. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 11.8m at -27.7deg, v depth 11.5m.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="93001101"; NAME="Womble District Administration House No. 1"; GERS="e21e382d-ed91-4c1a-9362-4c22df63353a"
ANG=-27.7; EAVE=4.6; TOTAL=7.2; W=11.8; D=11.5
WALL=[0.9, 0.88, 0.82, 1]; ROOF=[0.45, 0.42, 0.4, 1]; ACCENT=[0.35, 0.3, 0.25, 1]; TEXTURE="clapboard"
ANCHOR=(-93.60281547,34.53972755)
FOOTPRINTS=[{'gersId': 'e21e382d-ed91-4c1a-9362-4c22df63353a', 'version': 4, 'outline': [[-93.6029014, 34.5397065], [-93.6027884, 34.5396572], [-93.6027295, 34.5397486], [-93.6028426, 34.5397979], [-93.6029014, 34.5397065]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000009bedc0ef956657c02578431a154541401f1acc15946657c08586b47c1345414067b5c01e936657c0e9876c7b16454140aee820f9946657c08979fb18184541409bedc0ef956657c02578431a15454140",-93.60281547,34.53972755)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
Nseg=((-W2,D2),(W2,D2)); Sseg=((W2,-D2),(-W2,-D2)); Wseg=((-W2,-D2),(-W2,D2)); Eseg=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_gable(-W2,W2,-D2,D2,EAVE,TOTAL,axis='u',over=0.45)
    # Stage 2
    for t in (0.22,0.78): s.win(Sseg,t,1.0,1.2,3.1)
    for t in (0.3,0.7): s.win(Eseg,t,1.0,1.2,3.1); s.win(Wseg,t,1.0,1.2,3.1); s.win(Nseg,t,1.0,1.2,3.1)
    s.win(Eseg,0.5,0.9,4.9,6.2)
    # Stage 3
    # central glass south porch + pediment vent
    s.walls(-1.6,1.6,-D2-1.8,-D2,0,3.0)
    s.roof_gable(-1.6,1.6,-D2-1.8,-D2+1.5,3.0,4.6,axis='v',over=0.25)
    s.win(((1.6,-D2-1.8),(-1.6,-D2-1.8)),0.5,2.2,0.4,2.7)
    s.win(((1.6,-D2-1.8),(-1.6,-D2-1.8)),0.5,0.7,3.5,4.2,'arch')
    s.chimney(0,0,5.5,7.8,0.75)
    s.box(-W2-0.08,W2+0.08,-D2-0.08,D2+0.08,0,0.45,mat='accent')  # stone base
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.6m/total 7.2m from nomination form + photo proportion; no Overture height used.",photo_credit="NRHP nomination Text PDF photo pages (Photos PDF placeholder)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
