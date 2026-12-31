#!/usr/bin/env python3
"""Farmers' Bank of Carson Valley (1596 Esmeralda Ave., Minden).
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache tranche2-1).
1909 Italianate 1-story red-brick bank, 1488 sq ft, rectangular N-S, canted corner facade at Esmeralda/Fourth, parapet hiding roof, large storefront windows + BANK sign band (Photos 1-2). Successor bank across street is 86002264, not this.
MATCH: score 90 point-in-footprint, margin 69.1. Chosen GERS 29e4274f-85ed-4ccb-860f-1bb91f3ac3eb v2, 196.0 m2,
dist 0.0 m, score 90.0, sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['point-in-footprint', 'dist 0.0m'].
Anchor = footprint ring vertex-mean (-119.764198075, 38.95284325), never NRHP point.
Frame u at 64 deg (footprint long axis), front -v. Heights eave 4.6 /
total 5.1 m from text/photos/Overture height 6.334381103515625.
No procedural generator; explicit dimensions from evidence above. Unseen
elevations follow documented bay rhythm; sign lettering not modelled."""
import math, sys
from pathlib import Path
REF="00000338"; NAME="Farmers' Bank of Carson Valley"; GERS="29e4274f-85ed-4ccb-860f-1bb91f3ac3eb"
ANG=64; EAVE=4.6; TOTAL=5.1
WALL=[0.62, 0.32, 0.24, 1]; ROOF=[0.35, 0.3, 0.28, 1]; ACCENT=[0.2, 0.16, 0.14, 1]; TEXTURE="brick"
ANCHOR=(-119.764198075, 38.95284325)
FOOTPRINTS=[
 {'gersId': '29e4274f-85ed-4ccb-860f-1bb91f3ac3eb', 'version': 2, 'outline': [[-119.7641676, 38.9529672], [-119.7643037, 38.9527475], [-119.7642286, 38.9527193], [-119.7640924, 38.952939], [-119.7641676, 38.9529672]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000006baa381fe8f05dc0921447d4fa7943408eed105aeaf05dc042ec4ca1f3794340beea121fe9f05dc04ee2bdb4f2794340d147cfe3e6f05dc09e0ab8e7f97943406baa381fe8f05dc0921447d4fa794340",-119.764198075,38.95284325)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage5 largest fix: canted corner facade (identity) cut into plan;
    # 1488 sq ft text area ~138 m2 vs footprint 196 m2 flagged in README.
    pts=[(-10.0,-3.6),(7.4,-3.6),(10.0,-1.0),(10.0,3.6),(-10.0,3.6)]
    s.prism([(-10.25,-3.85),(7.4,-3.85),(10.25,-1.0),(10.25,3.85),(-10.25,3.85)],0,0.35,mat='trim',cap='trim')
    s.prism(pts,0.35,4.60,mat='wall')
    s.prism(pts,4.60,5.10,mat='wall',cap='roof')  # parapet hiding roof
    s.seg((-10.0,-3.6),(7.4,-3.6),4.05,4.42,'trim',off=0.09)  # cornice front
    s.seg((7.4,-3.6),(10.0,-1.0),4.05,4.42,'trim',off=0.09)  # cornice cant
    s.seg((10.0,-1.0),(10.0,3.6),4.05,4.42,'trim',off=0.09)  # cornice side
    s.seg((7.25,-3.72),(10.12,-0.88),3.45,4.05,'accent',off=0.08)  # BANK sign band over canted entry
    s.win(((7.4,-3.6),(10.0,-1.0)),0.5,1.6,0.35,3.30,'door')  # canted-corner entry
    for t in [0.18,0.45,0.72]: s.win(((7.4,-3.6),(-10.0,-3.6)),t,2.6,0.55,3.25,'rect')  # large storefronts
    s.win(((10.0,3.6),(10.0,-1.0)),0.55,2.2,0.55,3.25,'rect')  # side storefront
    for t in [0.3,0.7]: s.win(((-10.0,3.6),(10.0,3.6)),t,1.0,1.0,2.7,'rect')  # rear reduced (regression: no invented grid)
    s.win(((-10.0,-3.6),(-10.0,3.6)),0.5,1.0,1.0,2.7,'rect')
    s.steps(((7.4,-3.6),(10.0,-1.0)),0.5,w=2.2,top=0.35,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.6/total 5.1 m from Section 7/photos; Overture height 6.334381103515625. Match: score 90 point-in-footprint, margin 69.1",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
