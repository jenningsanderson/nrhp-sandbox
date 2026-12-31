#!/usr/bin/env python3
"""Fulbright, Thomas, House (96001055), 75 S. Matilda St., Florence.
Evidence read/viewed: Thomas Fulbright House 1933-34, Section 7 + photos: Mission/Spanish Colonial Revival, adobe stucco plain white walls, red-orange curved clay tile moderate-pitch gabled roof, prominent south chimney rising ten feet above roof with exposed flue tiles, decorative round tile vent pipes in gables, Fenestra steel casements with dark green awnings, heavy planked batten front door with oval top, adobe perimeter wall and garages (not modelled).
MATCH: chosen GERS score 38.8 dist 1.2m area 154m2 margin 38.4 over next candidate; awaiting judge.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 89.2deg, modelled extent 15.7x11.7m, front -v.
Openings are placed on modelled sub-rectangle walls, never on a bounding box.
Stage 5 fix (az4-3): moderate roof pitch (total 6.2->5.7 m), dense casements with dark-green awnings front and side, oval-top plank door, round tile vents in both gables, south chimney with flue tiles. Awaiting re-judge; held flags in README retained where identity/footprint remain in doubt.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="96001055"; NAME="Fulbright, Thomas, House"; GERS="6be17167-1110-462c-a949-61c97e972dca"
ANG=89.18; EAVE=3.6; TOTAL=5.7; W=15.7; D=11.7
WALL=[0.94, 0.92, 0.88, 1]; ROOF=[0.72, 0.38, 0.24, 1]; ACCENT=[0.16, 0.32, 0.24, 1]; TEXTURE="stucco"
ANCHOR=(-111.3839551,33.0306150)
FOOTPRINTS=[
 {'gersId': '6be17167-1110-462c-a949-61c97e972dca', 'version': 4, 'outline': [[-111.3839545, 33.0305977], [-111.3839553, 33.0305528], [-111.3838936, 33.030552], [-111.3838912, 33.0306937], [-111.3840172, 33.0306952], [-111.3840189, 33.0305985], [-111.3839545, 33.0305977]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000bb29e5b592d85bc09a6a1ca0ea8340400e2840b992d85bc08f667627e9834040324976b691d85bc0e869c020e9834040384e65ac91d85bc0bcd86ac5ed8340407fc6e0bc93d85bc0741200d2ed834040f02202c493d85bc04167d2a6ea834040bb29e5b592d85bc09a6a1ca0ea834040",-111.3839551,33.0306150)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 5 fix: moderate-pitch tile gables (total 6.2->5.7 m), dense steel
    # casements with dark-green awnings, oval-top plank door, round tile
    # vent pipes in both gables, prominent south chimney with flue tiles.
    s.walls(-6.9,8.8,-5.8,-0.1,0,EAVE)
    s.roof_gable(-6.9,8.8,-5.8,-0.1,EAVE,TOTAL,axis='u',over=0.45)
    s.walls(-1.9,8.8,-0.1,5.9,0,EAVE)
    s.roof_gable(-1.9,8.8,-0.1,5.9,EAVE,TOTAL,axis='v',over=0.45)
    # front (-v): oval-top plank door centre-left, casements + green awnings
    s.win(((-6.9,-5.8),(8.8,-5.8)),0.42,1.25,0.12,2.7,'door')
    s.win(((-6.9,-5.8),(8.8,-5.8)),0.42,1.25,2.55,3.35,'disc')  # oval top
    for t in (0.1,0.24,0.62,0.78,0.92): s.win(((-6.9,-5.8),(8.8,-5.8)),t,1.3,1.0,2.75)
    for u in (-5.33,-3.13,2.83,5.35,7.55):
        s.roof_shed_v(u-0.9,u+0.9,-6.6,-5.72,2.98,2.72,over=0.05,mat='accent')  # dark green awnings
    for t in (0.18,0.42,0.66,0.88):
        s.win(((8.8,-5.8),(8.8,5.9)),t,1.25,1.0,2.75)
        s.win(((-6.9,-0.1),(-6.9,-5.8)),t,1.15,1.0,2.75) if t<0.7 else None
    for t in (0.2,0.45,0.7,0.9): s.win(((8.8,5.9),(-1.9,5.9)),t,1.25,1.0,2.75)
    for t in (0.3,0.7): s.win(((-1.9,5.9),(-1.9,-0.1)),t,1.15,1.0,2.75)
    for v in (-3.7,-0.9,1.9,4.6):
        s.roof_shed_u(8.72,9.55,v-0.85,v+0.85,2.72,2.98,over=0.05,mat='accent')
    # round tile vent pipes in the gables
    s.win(((8.8,-5.8),(8.8,5.9)),0.5,0.95,4.35,5.3,'disc')
    s.win(((8.8,5.9),(-1.9,5.9)),0.5,0.95,4.35,5.3,'disc')
    s.cyl(8.95,0.05,0.3,4.35,5.3,mat='roof',seg=10)
    # prominent south chimney, exposed flue tiles above the roof
    s.chimney(5.8,-4.7,3.4,8.6,0.9)
    for du in (-0.22,0.22): s.cyl(5.8+du,-4.7,0.17,8.6,9.15,mat='roof',seg=10)
    s.box(-6.9,8.8,-6.2,-5.8,0,0.28,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.6m/total 6.2m from nomination form, photo proportion and Overture height 4.016656398773193.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
