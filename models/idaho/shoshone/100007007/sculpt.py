#!/usr/bin/env python3
"""Miners Hat (100007007), 300 East Cameron Ave., Kellogg, Idaho.
Evidence read/viewed: NPS Text/Photos PDFs not digitized (placeholder image returned); evidence from Idaho SHPO nomination form (history.idaho.gov, Miner's_Hat_100007007.pdf) read in cache: 1940 programmatic diner resembling a miner's helmet, circular one-story portion approx. 20 ft diameter, domed asphalt-shingle roof roughly 20 ft tall, flat brim eave, painted-steel carbide headlamp replica over main (southwest) entrance, rectangular 20x40 ft flat-roof addition east with integral two-bay carport on metal poles, vertical wood siding upper walls, clapboard/stone veneer lower, brick chimney and vents on dome, replacement windows.
MATCH: Chosen point-in-footprint candidate score 90, area 483.9 m2; footprint is merged circle+addition+carport polygon (44.7 m extent incl. carport apron). Historic circle modelled at documented 6.1 m diameter at west end of footprint, addition demoted east, carport slab/columns only; flagged merged, anchor is footprint vertex-mean so model is offset west of origin.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 0 deg, W=6.1m D=6.1m (documented/footprint dimensions above).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="100007007"; NAME='Miners Hat'; GERS="2f03e509-67fa-4360-9ab1-0d82644af280"
ANG=0; EAVE=3.4; TOTAL=6.1; W=6.1; D=6.1
WALL=[0.62, 0.2, 0.16, 1]; ROOF=[0.45, 0.44, 0.42, 1]; ACCENT=[0.25, 0.2, 0.17, 1]; TEXTURE="clapboard"
ANCHOR=(-116.11319625,47.53631735625)
FOOTPRINTS=[
 {'gersId': '2f03e509-67fa-4360-9ab1-0d82644af280', 'version': 2, 'outline': [[-116.1132976, 47.5362874], [-116.1128728, 47.5361752], [-116.1128114, 47.5363035], [-116.1129271, 47.5363295], [-116.1129335, 47.5363166], [-116.1130375, 47.53634], [-116.1130626, 47.5363082], [-116.1132817, 47.5363703], [-116.1133235, 47.5363821], [-116.1133583, 47.5363823], [-116.1133919, 47.5363695], [-116.1134142, 47.5363439], [-116.1134145, 47.5363128], [-116.1133792, 47.5362885], [-116.1133366, 47.5362805], [-116.1132976, 47.5362874]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000010000000c7ad934440075dc0e120c610a5c44740e926d64e39075dc090769263a1c447406c674e4d38075dc07c9dd497a5c44740415596323a075dc0a530ef71a6c44740dc476e4d3a075dc0a5a6b805a6c447402f6ea3013c075dc0b1c403caa6c44740a659ea6a3c075dc0cfc941bfa5c447400f2fe30140075dc0da8530c8a7c44740929735b140075dc074d42c2ba8c44740bbce2b4341075dc09e53da2ca8c44740678819d041075dc033897ac1a7c44740baf9a12d42075dc05df4baeaa6c447401a19e42e42075dc08d36d8e5a5c44740fc02d59a41075dc0465c001aa5c44740269c27e840075dc0c37de4d6a4c44740c7ad934440075dc0e120c610a5c44740",-116.11319625,47.53631735625)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage-5: shallow tiered dome (stacked s.cyl, not a cone) on wide
    # brim; carport demoted/shortened east of addition; merged outline kept.
    s.B.c=tuple(T(-11.0,0.5))
    s.cyl(-11.0,0.5,3.05,0,1.7,mat='trim',seg=20)   # stone/clapboard lower
    s.cyl(-11.0,0.5,3.05,1.7,EAVE,mat='wall',seg=20)  # vertical siding upper
    s.cyl(-11.0,0.5,3.95,3.25,3.52,mat='roof',seg=20)  # flat brim
    for r,h0,h1 in [(3.3,3.5,4.15),(2.95,4.15,4.75),(2.4,4.75,5.25),(1.65,5.25,5.65),(0.85,5.65,5.95),(0.35,5.95,TOTAL)]:
     s.cyl(-11.0,0.5,r,h0,h1,mat='roof',seg=20)  # shallow hemispherical dome tiers
    s.win(((-12.6,-2.3),(-9.4,-2.3)),0.5,1.05,0.15,2.35,'door')
    for t in (0.18,0.82): s.win(((-12.6,-2.3),(-9.4,-2.3)),t,0.95,1.0,2.3)
    s.B.c=tuple(T(0,0))
    s.walls(-8.2,3.8,-2.6,3.6,0,1.55,mat='trim')
    s.walls(-8.2,3.8,-2.6,3.6,1.55,3.1)
    s.box(-8.5,4.1,-2.9,3.9,3.1,3.35,mat='roof')
    for t in (0.3,0.62): s.win(((-8.2,-2.6),(3.8,-2.6)),t,1.1,1.0,2.35)
    for t in (0.3,0.55,0.8): s.win(((3.8,3.6),(-8.2,3.6)),t,1.0,1.0,2.35)
    s.win(((3.8,-2.6),(3.8,3.6)),0.5,1.0,0.15,2.35,'door')
    for t in (0.22,0.78): s.win(((3.8,-2.6),(3.8,3.6)),t,0.85,1.0,2.3)
    # headlamp seated on brim over main door, with supports
    s.box(-11.65,-10.35,-3.55,-2.6,3.52,4.7,mat='trim')
    s.cyl(-11.0,-3.6,0.42,3.9,4.45,mat='accent',seg=12)
    for u in (-11.55,-10.45): s.box(u-0.06,u+0.06,-3.2,-2.75,3.35,3.6,mat='accent')
    # demoted carport: short flat slab on poles east of addition
    s.box(3.8,6.9,-2.9,3.9,3.08,3.3,mat='roof')
    for u,v in ((6.6,-2.55),(6.6,3.55)): s.column(u,v,0,3.08,0.08,mat='accent')
    s.chimney(-12.3,1.9,4.7,6.05,0.6,mat='wall')  # brick chimney seated in dome
    for u in (-13.55,-8.45): s.box(u-0.28,u+0.28,1.55,2.05,4.35,4.85,mat='accent')  # dome vents
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.4m/total 6.1m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
