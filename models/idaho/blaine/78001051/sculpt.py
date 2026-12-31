#!/usr/bin/env python3
"""Pound, Homer, House (78001051), 314 2nd Ave., S., Hailey, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-2).
Modest one-and-one-half-story frame Ezra Pound birthplace, shiplap siding, L-shaped plan, gabled roof, double-hung sash, later picture windows front, plaque below front gable window, no additions. Photo: front and side from northwest, iron fence.
MATCH: Top candidate score 39.7 at 0.3m L/notched outline area 197m2 matching L-plan; rejected rectangular 158m2 house 3.1m away (score 36.9, small margin - plan shape decides).
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 27deg.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="78001051"; NAME='Pound, Homer, House'; GERS="5b9ab153-9e32-400b-b9c0-66823c95ca01"
ANG=27; EAVE=3.4; TOTAL=6.2
x0,x1,y0,y1=(-5, 4, -7.5, 3)
WALL=[0.92, 0.9, 0.85, 1]; ROOF=[0.45, 0.42, 0.4, 1]; ACCENT=[0.35, 0.35, 0.38, 1]; TEXTURE="clapboard"
ANCHOR=(-114.31065956249999,43.518171975)
FOOTPRINTS=[
 {'gersId': '5b9ab153-9e32-400b-b9c0-66823c95ca01', 'version': 5, 'outline': [[-114.3105945, 43.5182717], [-114.3107931, 43.5181971], [-114.3107509, 43.518138], [-114.3107152, 43.5181514], [-114.3106723, 43.5180913], [-114.3105777, 43.5181269], [-114.3106205, 43.5181869], [-114.3105523, 43.5182125], [-114.3105945, 43.5182717]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000900000051f4c0c7e0935cc09ef820ba56c24540a314be08e4935cc0e7b0564854c24540f72cbe57e3935cc04d68925852c24540b09701c2e2935cc035b0fac852c245407a11120ee2935cc0cbebd2d050c245407b174a81e0935cc0c45675fb51c24540e63dce34e1935cc09a5bc6f253c24540a50cc116e0935cc06ff085c954c2454051f4c0c7e0935cc09ef820ba56c24540",-114.31065956249999,43.518171975)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(x0,x1,y0,y1,0,EAVE)
    s.roof_gable(x0,x1,y0,y1,EAVE,TOTAL,axis='v',over=0.4)
    s.walls(4,9.7,-7.5,0.5,0,3.0); s.roof_gable(4,9.7,-7.5,0.5,3.0,5.0,axis='u',over=0.4)
    F=((-5,-7.5),(4,-7.5))
    s.win(F,0.3,1.1,0.25,2.45,'door')
    s.win(F,0.68,1.9,1.0,2.4)
    s.win(F,0.5,0.95,4.0,5.5)
    for t in (0.35,0.7): s.win(((4,-7.5),(9.7,-7.5)),t,1.5,1.0,2.4)
    for seg in (((-5,3),(-5,-7.5)),((9.7,-7.5),(9.7,0.5))):
     for t in (0.35,0.7): s.win(seg,t,1.0,1.0,2.4)
    s.box(-1.3,0.3,y0-0.18,y0+0.05,3.35,3.85,mat='trim')
    s.steps(F,0.3,1.7,0.4,3)
    s.chimney(1.5,1.5,5.2,6.9,0.6,mat='accent')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.4m/total 6.2m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
