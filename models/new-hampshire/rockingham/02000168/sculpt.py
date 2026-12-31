#!/usr/bin/env python3
"""James, Benjamin, House (02000168), 186 Towle Farm Rd., Hampton.
Evidence: NPS nomination Section 7 + photos as noted. c.1723 Benjamin James House, 2.5-story side-gabled center-chimney (chimney removed c.1881), main 36'6x26', facade south 3-over-5 bays, projecting pedimented entrance vestibule center, elongated 9/6-type windows flanking, 3 small upper windows under shallow eave, gable ends 2 bays with attic 6/6, clapboards to near ground over stone foundation, wood shingle roof. Two-story ell extending east elevation is separate footprint ddb85f9f, not modelled. Photos viewed (weathered unpainted clapboard).
MATCH: Top 15d3abd5 score38.8 dist1.2m area111.2 12.3x9.2m - main house, confident (nomination 11.1x7.9m, ML oversize). Second ddb85f9f dist4.1m is the east ell, rejected as main; 4915cc06 south is shed/other.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at -50deg from east.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="02000168"; NAME='James, Benjamin, House'; GERS="15d3abd5-c890-44f2-9c82-840cf41699c5"
ANG=-50; EAVE=5.6; TOTAL=8.5
WALL=[0.62, 0.55, 0.46, 1]; ROOF=[0.42, 0.36, 0.3, 1]; ACCENT=[0.3, 0.26, 0.22, 1]; TEXTURE="clapboard"
ANCHOR=(-70.861901075, 42.94385675)
FOOTPRINTS=[
 {'gersId': '15d3abd5-c890-44f2-9c82-840cf41699c5', 'version': 4, 'outline': [[-70.861993, 42.9438725], [-70.8618952, 42.9437878], [-70.8618091, 42.943841], [-70.861907, 42.9439257], [-70.861993, 42.9438725]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000006118b0e42ab751c0008c67d0d078454015257c4a29b751c091aee309ce7845404bf95ae127b751c0ddcf29c8cf784540624cfa7b29b751c04dadad8ed27845406118b0e42ab751c0008c67d0d0784540",-70.861901075,42.94385675)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # stage-5: documented 36'6x26' = 11.1x7.9 m modelled inside oversize 12.3x9.2 ML footprint
    s.walls(-5.55,5.55,-3.95,3.95,0,5.6); s.roof_gable(-5.55,5.55,-3.95,3.95,5.6,8.5,axis='u',over=0.3)
    s.walls(-1.1,1.1,-4.6,-3.95,0,3.1); s.roof_gable(-1.1,1.1,-4.6,-3.95,3.1,3.9,axis='v',over=0.2)
    for u in (-4.2,-2.5,2.5,4.2):
        s.win(((-5.55,-3.95),(5.55,-3.95)),(u+5.55)/11.1,0.95,0.9,3.4)
    for u in (-3.6,0.0,3.6):
        s.win(((-5.55,-3.95),(5.55,-3.95)),(u+5.55)/11.1,0.8,4.15,5.35)
    s.win(((-1.1,-4.6),(1.1,-4.6)),0.5,1.05,0.15,2.55,'door')
    for u in (-4.2,-1.4,1.4,4.2):  # stage-5 rear (north) openings, documented rhythm inferred
        s.win(((5.55,3.95),(-5.55,3.95)),(5.55-u)/11.1,0.95,0.9,3.4)
    for u in (-3.6,0.0,3.6):
        s.win(((5.55,3.95),(-5.55,3.95)),(5.55-u)/11.1,0.8,4.15,5.35)
    for uend in (-5.55,5.55):
        for t in (0.3,0.7):
            s.win(((uend,-3.95),(uend,3.95)),t,0.9,1.1,3.2); s.win(((uend,-3.95),(uend,3.95)),t,0.85,4.0,5.3)
        s.win(((uend,-3.95),(uend,3.95)),0.5,0.65,6.4,7.4)
    s.band(-5.55,5.55,-3.95,3.95,5.35,5.6,mat='trim',off=0.08)
    s.band(-5.55,5.55,-3.95,3.95,0,0.45,mat='accent',off=0.06)  # stone foundation
    s.steps(((-1.1,-4.6),(1.1,-4.6)),0.5,w=1.7,top=0.4,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 5.6/total 8.5m: 7ft+6ft ceilings + attic, photo proportion; no chimney (removed c.1881).',photo_credit="NRHP nomination Photos/Text PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
