#!/usr/bin/env python3
"""Amustutz Apartments (82002511), 320 S. Ada St., Glenns Ferry, Idaho.
Evidence read/viewed: NPS nomination Section 7 + photos (see README).
Amstutz Apartments (record name Amustutz): L-shaped brick-and-concrete Prairie-style 12-unit building, one full story over tall daylight basement, roughened-stucco basement, concrete sill, polychromatic brick main story, window bands with continuous cast-stone lintel, projecting wooden Prairie eave/cornice, flat parapeted roof, flat-roofed outset entry porches (two west, one north) on squared posts with stepped parapet walls and lateral concrete steps, basement entries under porches, grouped sash with multi-light uppers (broad center, narrow sides), rear frame porches. Photos viewed from southwest and porch detail.
MATCH: Top candidate score 90 point-in-footprint, 341 m2 L-shaped 11-vertex outline matching documented L plan; decisive margin.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 17deg.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="82002511"; NAME='Amustutz Apartments'; GERS="1f334a70-51a8-4011-9970-870ad482d013"
ANG=17; EAVE=4.7; TOTAL=5.15; W=24.9; D=21.9
WALL=[0.58, 0.36, 0.28, 1]; ROOF=[0.42, 0.39, 0.35, 1]; ACCENT=[0.84, 0.78, 0.68, 1]; TEXTURE="brick"
ANCHOR=(-115.2995389,42.9503438)
FOOTPRINTS=[
 {'gersId': '1f334a70-51a8-4011-9970-870ad482d013', 'version': 4, 'outline': [[-115.299584, 42.9503911], [-115.2996045, 42.9504404], [-115.2997164, 42.9504155], [-115.2996272, 42.9502009], [-115.2993694, 42.9502582], [-115.2994063, 42.950347], [-115.299454, 42.9503364], [-115.2994458, 42.9503167], [-115.2995479, 42.9502939], [-115.2995879, 42.9503903], [-115.299584, 42.9503911]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b000000e9995e622cd35cc06974626aa6794540014f5ab82cd35cc00966f107a8794540ca04b28d2ed35cc0450e1137a77945407e3f90172dd35cc09c10df2ea0794540159b45de28d35cc0bfe0890fa2794540d9ad0a7929d35cc0056d72f8a4794540022a1c412ad35cc06419879fa47945402c7bb71e2ad35cc0dcab45faa37945407885f4ca2bd35cc04d0b033ba3794540c031ba722cd35cc0c377ac63a6794540e9995e622cd35cc06974626aa6794540",-115.2995389,42.9503438)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-W2,W2,-D2,-D2+10.5,0,EAVE)
    s.walls(-W2,-W2+11.0,-D2+10.5,D2,0,EAVE)
    s.box(-W2-0.35,W2+0.35,-D2-0.35,-D2+10.85,EAVE,TOTAL,mat='roof')
    s.box(-W2-0.35,-W2+11.35,-D2+10.15,D2+0.35,EAVE,TOTAL,mat='roof')
    # openings/features
    F=((-W2,-D2),(W2,-D2))
    for c in (-8.5,-3.0,3.0,8.5):
        s.win(F,(c+W2)/W,2.5,2.15,3.95,'rect'); s.win(F,(c+W2)/W,1.5,0.45,1.55,'rect')
    for v in (-1.0,4.5,9.0):
        s.win(((-W2,-12),(-W2,12)),(v+12)/24,2.3,2.15,3.95,'rect')
    for c in (-5.5,5.5): s.win(F,(c+W2)/W,1.15,1.75,3.85,'door')
    # refinement
    s.band(-W2,W2,-D2,-D2+10.5,0,1.7,mat='accent',off=0.08)
    s.band(-W2,W2,-D2,-D2+10.5,4.05,4.35,mat='accent',off=0.09)
    for c in (-5.5,5.5):
        s.box(c-1.7,c+1.7,-D2-2.1,-D2,4.35,4.7,mat='roof')
        for du in (-1.45,1.45): s.column(c+du,-D2-1.85,1.7,4.35,0.14)
        s.box(c-1.7,c-1.35,-D2-2.1,-D2,0,2.5,mat='wall')
    s.box(-W2-2.1,-W2,3.2,6.6,4.35,4.7,mat='roof')
    for v in (3.5,6.3): s.column(-W2-1.85,v,1.7,4.35,0.14)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.7m/total 5.15m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
