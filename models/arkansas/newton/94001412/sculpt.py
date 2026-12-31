#!/usr/bin/env python3
"""Newton County Courthouse (94001412), Courthouse Sq., Jasper.
Evidence: 1939 WPA two-storey reinforced-concrete and limestone courthouse, restrained Art Deco, native Ozark stone, H-shaped symmetrical plan, flat built-up tar roof, concrete foundation sheathed in limestone, no chimneys (flues). North/front: two projecting wings flanking central connector, double-leaf entrance under concrete 'Newton County' sign panel with Art Deco bands (lettering not modelled), pilaster pairs with decorative concrete caps, WPA plaque, single window above entrance, window bay each side each floor plus smaller stair window, wings lit by single window each floor. South similar with two single-leaf entrances and three windows each floor in connector. East/west: three full-height pilasters, four window bays. Metal hopper windows. Section 7 text read; Photos PDF placeholder.
MATCH: Chosen score 108.3 point-in-footprint with name 'Newton County District Court', area 435 m2, margin 93.5. H-plan footprint modelled as polygon prism; window segments approximated on rotated H outline, flagged.
Frame: u width 32.8 m at 0.0 deg, v depth 28.3 m. Anchor = footprint ring vertex-mean, never NRHP point.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="94001412"; NAME="Newton County Courthouse"; GERS="8e04f1db-1911-4466-bd61-29486dd0e7b8"
ANG=0.0; EAVE=8.0; TOTAL=8.5; W=32.8; D=28.3
WALL=[0.72, 0.66, 0.56, 1]; ROOF=[0.4, 0.38, 0.36, 1]; ACCENT=[0.55, 0.5, 0.42, 1]; TEXTURE="stone"
ANCHOR=(-93.1868993,36.0080548)
FOOTPRINTS=[{'gersId': '8e04f1db-1911-4466-bd61-29486dd0e7b8', 'version': 3, 'outline': [[-93.1867193, 36.008032], [-93.1868021, 36.0081857], [-93.1868703, 36.0081616], [-93.1868576, 36.008138], [-93.1869313, 36.008112], [-93.1870032, 36.0080864], [-93.1870143, 36.0081069], [-93.1870838, 36.0080822], [-93.1870012, 36.0079301], [-93.1869278, 36.0079562], [-93.1869416, 36.0079816], [-93.1869342, 36.0079842], [-93.1868118, 36.0080273], [-93.1868016, 36.0080309], [-93.1867889, 36.0080074], [-93.1867193, 36.008032]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000100000000cc28135f34b57c026a94c3107014240be94cb90f44b57c0bee5a03a0c014240ffc5d8aef54b57c0a18a76700b01424094409479f54b57c06ced7daa0a0142405206b3aef64b57c0425a63d009014240d50f45dcf74b57c06dc5a3f9080142409998d30af84b57c09c2f9ba50901424021a7542ef94b57c0015768d6080142400494e1d3f74b57c0b71380da03014240a6ed04a0f64b57c0756671b504014240c390e6d9f64b57c0217c838a0501424040e0dcbaf64b57c03ff152a00501424071e07ab9f44b57c0d37cdf0907014240cab5b28ef44b57c0c16d1228070142405f306e59f44b57c02090f062060142400cc28135f34b57c026a94c3107014240",-93.1868993,36.0080548)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
FRONT=((-14.0,4.2),(13.0,-3.4)); BACK=((-7.0,-12.6),(9.0,-4.2)); WEST=((-16.6,3.0),(-9.2,-13.8)); EAST=((16.2,-2.5),(9.9,-5.2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.prism(PTS,0,EAVE,mat='wall',cap='roof')
    s.box(-3.2,3.2,2.2,5.4,EAVE,TOTAL,mat='trim')
    # Stage 2: openings/features
    s.win(FRONT,0.5,2.0,0.2,2.9,'door'); s.win(FRONT,0.5,1.2,4.6,6.8)
    for t in (0.08,0.3,0.42,0.58,0.7,0.92): s.win(FRONT,t,1.1,1.2,3.2); s.win(FRONT,t,1.1,4.6,6.8)
    for t in (0.2,0.5,0.8): s.win(BACK,t,1.1,1.2,3.2); s.win(BACK,t,1.1,4.6,6.8)
    s.win(BACK,0.05,1.1,0.2,2.7,'door'); s.win(BACK,0.95,1.1,0.2,2.7,'door')
    for seg in (WEST,EAST):
     for t in (0.2,0.45,0.7,0.9): s.win(seg,t,1.0,1.2,3.2); s.win(seg,t,1.0,4.6,6.8)
    # Stage 3: materials/refinement
    s.box(-3.4,3.4,4.9,5.25,3.3,4.3,mat='trim')
    for u in (-4.6,-3.8,3.8,4.6): s.box(u-0.28,u+0.28,3.4,4.0,0,7.6,mat='trim')
    s.steps(FRONT,0.5,w=3.0,top=0.6,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.0 m/total 8.5 m parapet from two-storey form; Overture height 7.58 m corroborates eave order.",photo_credit="NRHP nomination Text PDF (photos in Text PDF; Photos PDF placeholder)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
