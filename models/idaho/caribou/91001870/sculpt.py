#!/usr/bin/env python3
"""Largilliere, Edgar Walter, Sr., House (91001870), 30 West Second South St., Soda Springs, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF. c.1899 house extensively remodelled 1938, Shingle style, 1.5 stories facing south, original rectangle front-facing gable, 1938 east wing at rear/north making cross gables, entrance and brick chimney in inside corner of L, long low porch wrapping facade to entrance, 6/6 double-hung sash, shingles on walls/porch columns/roof, diamond shingle pattern in front gable, lava-rock foundation/cellar, later bank drive-up east and 1990-91 NW addition. Photos viewed north, south, southeast.
MATCH: Chosen 95011a54 v1 name-sim 'Edgar Walter Largilliere Sr. House' area113.1m2 13x11.5m at NRHP point, exact-name identity. Rejected unnamed neighbours 89db90cc/b2c3c6cf.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u width 13.0m at 0deg, v depth 11.5m.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="91001870"; NAME='Largilliere, Edgar Walter, Sr., House'; GERS="95011a54-b403-4f3b-87bd-99a0c3d63a5c"
ANG=0; EAVE=3.5; TOTAL=7.0; W=13.0; D=11.5
WALL=[0.42, 0.36, 0.3, 1]; ROOF=[0.36, 0.32, 0.28, 1]; ACCENT=[0.85, 0.82, 0.74, 1]; TEXTURE="shingle"
ANCHOR=(-111.60450744999999,42.6549767)
FOOTPRINTS=[
 {'gersId': '95011a54-b403-4f3b-87bd-99a0c3d63a5c', 'version': 1, 'outline': [[-111.604587, 42.6550292], [-111.6045882, 42.6549253], [-111.6045054, 42.6549248], [-111.6045047, 42.6549766], [-111.60443, 42.6549761], [-111.6044294, 42.6550282], [-111.604587, 42.6550292]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000070000008d25ac8db1e65bc068f62fffd75345400aa3b492b1e65bc058699c97d453454058d06a37b0e65bc070ab6a93d4534540d0317b34b0e65bc09852f245d653454029ae2afbaee65bc0b094c041d65345406b6fa6f8aee65bc0977accf6d75345408d25ac8db1e65bc068f62fffd7534540",-111.60450744999999,42.6549767)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-W2,1.8,-D2,D2,0,EAVE)
    s.roof_gable(-W2,1.8,-D2,D2,EAVE,TOTAL,axis='v',over=0.45)
    s.walls(1.8,W2,-0.5,D2,0,3.2)
    s.roof_gable(1.8,W2,-0.5,D2,3.2,5.9,axis='u',over=0.4)
    s.band(-W2,W2,-D2,D2,0,0.65,mat='accent',off=0.08)
    F=((-W2,-D2),(1.8,-D2))
    for u in (-4.6,-1.2): s.win(F,(u+W2)/(W2+1.8),1.25,1.05,2.85)
    s.win(F,0.5,1.7,4.35,5.95)
    s.win(((2.4,-0.5),(6.2,-0.5)),0.5,1.15,1.0,2.7)
    s.win(((W2,-0.5),(W2,D2)),0.5,1.1,1.0,2.7)
    s.win(((2.6,D2),(2.6,-0.5)),0.82,1.15,0.3,2.65,'door')
    s.roof_shed_v(-W2,2.6,-D2-1.9,-D2,2.95,3.45,over=0.25)
    for u in (-6.1,-3.4,-0.7,2.0): s.column(u,-D2-1.7,0.3,3.0,0.14)
    s.box(-W2,2.6,-D2-1.9,-D2-1.72,0.3,0.95,mat='wall')
    s.chimney(2.35,0.9,2.6,7.3,0.82)
    s.win(F,0.5,0.85,6.15,6.85,'disc')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.5m/total 7.0m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
