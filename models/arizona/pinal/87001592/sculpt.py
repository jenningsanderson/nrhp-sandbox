#!/usr/bin/env python3
"""Avenenti, Encarnacion, House (87001592), 203 Butte St., Florence.
Evidence read/viewed: c.1894 Sonoran/Early Transitional house, inventory form in Photos PDF + Section 7: 1 story, 40x36 ft, adobe stucco, pyramid roof rolled asphalt, exposed rafters, rare ridge vent incorporated in hip roof, wood windows, off-center wood-panel entry, concrete veranda slab uncovered. Photo: steep pyramid roof with ridge vent and chimney, plain stucco walls.
MATCH: chosen GERS score 25.6 dist 14.4m area 116m2 margin 2.4 over next candidate; awaiting judge; identity_held - score 25.6, nearest 14.4m, margin only 2.4 over neighbours, assumptive match by size (116m2 vs 134m2 inventory).
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at -1.7deg, modelled extent 13.8x8.4m, front +v.
Openings are placed on modelled sub-rectangle walls, never on a bounding box.
Stage 5 fix (az4-3): remodelled as documented near-square 40x36 ft pyramid-roof house with ridge vent, dense regular windows, veranda slab; identity_held retained. Awaiting re-judge; held flags in README retained where identity/footprint remain in doubt.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="87001592"; NAME="Avenenti, Encarnacion, House"; GERS="a7ab84cf-0547-4939-9227-4e608ce1f00c"
ANG=-1.66; EAVE=3.4; TOTAL=5.9; W=12.2; D=11.0
WALL=[0.86, 0.78, 0.64, 1]; ROOF=[0.42, 0.4, 0.4, 1]; ACCENT=[0.22, 0.26, 0.22, 1]; TEXTURE="stucco"
ANCHOR=(-111.3858577,33.0309094)
FOOTPRINTS=[
 {'gersId': 'a7ab84cf-0547-4939-9227-4e608ce1f00c', 'version': 4, 'outline': [[-111.3859301, 33.0309494], [-111.3859327, 33.030873], [-111.3857853, 33.0308694], [-111.3857827, 33.0309458], [-111.3859301, 33.0309494]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000b0822914b3d85bc0586a6226f68340403f3d111fb3d85bc02aaa7ea5f3834040c3b1d3b4b0d85bc03cb94b87f383404034f7eba9b0d85bc06a792f08f6834040b0822914b3d85bc0586a6226f6834040",-111.3858577,33.0309094)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 5 fix: documented near-square 40x36 ft (12.2x11.0 m) pyramid-roof
    # house centred on anchor, not the elongated 13.8x8.4 m rectangle.
    # Identity_held (score 25.6, margin 2.4) retained. Front +v.
    s.walls(-6.1,6.1,-5.5,5.5,0,EAVE)
    s.pyramid(0,0,6.55,5.95,EAVE,TOTAL)  # steep pyramid roof
    s.box(-1.5,1.5,-0.28,0.28,TOTAL-0.05,TOTAL+0.42,mat='trim')  # rare ridge vent
    for t in (0.14,0.34,0.74,0.9): s.win(((-6.1,5.5),(6.1,5.5)),t,1.05,1.05,2.9)
    s.win(((-6.1,5.5),(6.1,5.5)),0.56,1.2,0.1,2.85,'door')  # off-center entry
    for t in (0.16,0.38,0.62,0.85): s.win(((-6.1,-5.5),(6.1,-5.5)),t,1.05,1.05,2.9)
    for t in (0.18,0.42,0.66,0.88):
        s.win(((-6.1,-5.5),(-6.1,5.5)),t,1.05,1.05,2.9)
        s.win(((6.1,-5.5),(6.1,5.5)),t,1.05,1.05,2.9)
    s.box(-6.1,6.1,5.5,7.1,0,0.22,mat='trim')  # uncovered concrete veranda slab
    s.chimney(2.6,-1.8,4.9,6.5,0.6)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.4m/total 5.9m from nomination form, photo proportion and Overture height 3.4188172817230225.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
