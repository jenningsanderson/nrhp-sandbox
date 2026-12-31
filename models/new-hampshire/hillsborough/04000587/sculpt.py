#!/usr/bin/env python3
"""Dunlap Building (04000587), 967 Elm St., Manchester.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (photo 1 viewed).
1879/1908 Dunlap Block, NE corner Elm/Amherst, 5-story brick commercial ~50x100 ft, storefronts wrapping Elm + Amherst (3 bays deep), Elm facade 3 bays between brick pilasters, 2nd-floor large plate/Chicago windows, 3rd segmental-arch 1/1, 4th/5th rectangular 1/1 with granite sills/flat-arch lintels, brick bands/frieze, projecting metal modillion cornice, DUNLAP stone; Amherst south elevation 6 bays; 1-2 story rear NE addition. Photo 1 viewed (Elm streetscape, Dunlap at left).
MATCH: confident: point-in-footprint score 90, footprint 31.6x15.9m vs nomination 100x50 ft, rear NE notch = documented addition. Abutting blocks south/north rejected.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 0.1deg from east.
Heights eave 17.0m/total 17.8m estimated from story count + photo proportion.
No procedural generator; explicit dimensions from evidence above."""
import sys
from pathlib import Path
REF="04000587"; NAME="Dunlap Building"; GERS="82da02fe-ef0f-45b0-9752-a724584232e8"
ANG=0.1; EAVE=17.0; TOTAL=17.8
WALL=[0.5, 0.28, 0.22, 1]; ROOF=[0.32, 0.31, 0.32, 1]; ACCENT=[0.78, 0.75, 0.7, 1]; TEXTURE="brick"
ANCHOR=(-71.46267982222223,42.991927077777774)
FOOTPRINTS=[
 {'gersId': '82da02fe-ef0f-45b0-9752-a724584232e8', 'version': 1, 'outline': [[-71.4625074, 42.991867], [-71.4625075, 42.9919704], [-71.4627204, 42.9919702], [-71.4627205, 42.9919912], [-71.4628832, 42.991991], [-71.4628892, 42.991991], [-71.4628887, 42.9918476], [-71.4625007, 42.9918483], [-71.4625008, 42.991867], [-71.4625074, 42.991867]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000a0000001d4aa3b899dd51c0a67d737ff57e4540e7a90eb999dd51c0ce4cd5e2f87e45404a4c06369ddd51c0a4cd27e1f87e454015ac71369ddd51c0bcf55091f97e45408a77dbe09fdd51c09276a38ff97e4540fcea05fa9fdd51c09276a38ff97e4540070cedf79fdd51c0dc4eb6dcf47e45402338899c99dd51c0ee8b95e2f47e4540ed97f49c99dd51c0a67d737ff57e45401d4aa3b899dd51c0a67d737ff57e4540",-71.46267982222223,42.991927077777774)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-17.0,14.6,-8.8,4.8,0,17.0); s.box(-17.2,14.8,-9.0,5.0,17.0,17.45,mat='roof')
    s.walls(-3.3,14.0,4.8,7.1,0,7.0); s.box(-3.5,14.2,4.6,7.3,7.0,7.35,mat='roof')
    W=((-17.0,-8.8),(-17.0,4.8)); So=((-17.0,-8.8),(14.6,-8.8))
    for t in (0.2,0.5,0.8):
        s.win(W,t,2.6,0.35,3.5); s.win(W,t,2.7,4.5,7.2)
        for h0,h1 in ((8.3,10.6),(11.6,13.7),(14.7,16.4)): s.win(W,t,1.15,h0,h1,'arch' if h0<9 else 'rect')
    s.win(W,0.5,1.3,0.1,3.3,'door')
    for i in range(6):
        t=(i+0.5)/6.0
        if i<3: s.win(So,t,3.2,0.35,3.5)
        s.win(So,t,1.6,4.6,7.1)
        for h0,h1 in ((8.3,10.6),(11.6,13.7),(14.7,16.4)): s.win(So,t,1.15,h0,h1,'arch' if h0<9 else 'rect')
    s.band(-17.0,14.6,-8.8,4.8,16.15,17.0,mat='trim',off=0.16)
    s.band(-17.0,14.6,-8.8,4.8,13.95,14.35,mat='accent',off=0.09)
    s.band(-17.0,14.6,-8.8,4.8,7.45,7.8,mat='accent',off=0.09)
    for v in (-8.8,-4.3,0.2,4.8): s.box(-17.35,-17.0,v-0.35,v+0.35,3.8,14.0,mat='wall')
    s.box(-17.4,-17.0,-2.9,-1.2,7.8,8.35,mat='accent')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 17.0m/total 17.8m from nomination story count + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
