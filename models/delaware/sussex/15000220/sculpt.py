#!/usr/bin/env python3
"""Hebron Methodist Protestant Church and Cemetery (18282 Seashore Hwy., Georgetown).
Evidence: NPS Text Section 7 + embedded Photos 01-04 viewed (separate Photos PDF not digitized). Built 1888 (summary says 1881; cornerstone/text 1888), vernacular Greek Revival, rectangular one-story frame, asphalt-shingled gable-front roof with partial returns, parged brick foundation, painted wood clapboards, 30 ft north front/rear and 40 ft sides, center double-door entrance with multi-pane colored-glass transom, gable window with peaked molded lintel below apex, corner pilasters with plain capitals, three elongated nine-over-nine (now replacement) windows each east/west side with molded lintels, narrow brick chimney piercing roof on both east and west elevations, south rear central apse (narrow altar addition) with four-over-four windows each side, cemetery adjoining (not modelled).
MATCH: chosen top candidate point-in-footprint; footprint 155.9 m2 rectangle 11.8x13.3 m vs documented 9.14x12.19 m + apse, so ML rectangle is oversize/simplified and swallows the apse. Documented block modelled centered on footprint width, north front on footprint north edge, apse to footprint south edge; anchor unverified.
Frame u at 0 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="15000220"; NAME="Hebron Methodist Protestant Church and Cemetery"; GERS="d4f66e4f-e8f5-4cfb-b4e8-6c87b7ec2656"
ANG=0; EAVE=4.6; TOTAL=7.7
WALL=[0.93, 0.93, 0.9, 1]; ROOF=[0.18, 0.19, 0.2, 1]; ACCENT=[0.16, 0.2, 0.24, 1]; TEXTURE="clapboard"
ANCHOR=(-75.42847830000001, 38.698053019999996)
FOOTPRINTS=[
 {'gersId': 'd4f66e4f-e8f5-4cfb-b4e8-6c87b7ec2656', 'version': 4, 'outline': [[-75.4285301, 38.6981027], [-75.4285358, 38.6979824], [-75.4284006, 38.6979785], [-75.4283949, 38.6980988], [-75.4285301, 38.6981027]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000813683096ddb52c0e9dfe46d5b594340938a6b216ddb52c08097be7c575943408ea559ea6adb52c0d367075c575943407c5171d26adb52c03cb02d4d5b594340813683096ddb52c0e9dfe46d5b594340",-75.42847830000001,38.698053019999996)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # --- stage 1: massing ---
    s.box(-3.6,5.94,-8.4,5.5,0,0.35,mat='trim')  # parged brick foundation
    s.walls(-3.4,5.74,-6.89,5.3,0,4.6)  # documented 30x40 ft block
    s.roof_gable(-3.4,5.74,-6.89,5.3,4.6,7.7,axis='v',over=0.4)  # gable-front, partial returns in stage 3
    s.walls(-0.53,2.87,-8.2,-6.89,0,3.3)  # south apse
    s.roof_gable(-0.53,2.87,-8.2,-6.89,3.3,4.9,axis='v',over=0.3)
    # --- stage 2: openings/features ---
    N=((-3.4,5.3),(5.74,5.3)); E=((5.74,5.3),(5.74,-6.89)); Wd=((-3.4,-6.89),(-3.4,5.3))
    W(N,[0.5],1.7,0.25,2.75,'door'); W(N,[0.5],1.7,2.85,3.25); W(N,[0.5],0.8,5.2,6.7,'arch')  # double door, colored transom, gable window
    W(E,[0.22,0.5,0.78],1.0,1.2,3.9); W(Wd,[0.22,0.5,0.78],1.0,1.2,3.9)  # three elongated side windows each side
    W(((2.87,-6.89),(2.87,-8.2)),[0.5],0.7,1.2,2.6); W(((-0.53,-8.2),(-0.53,-6.89)),[0.5],0.7,1.2,2.6)  # apse 4/4 windows
    # --- stage 3: materials/refinement ---
    for u,v in ((-3.4,5.3),(5.74,5.3),(-3.4,-6.89),(5.74,-6.89),(-0.53,-8.2),(2.87,-8.2)):
        s.box(u-0.16,u+0.16,v-0.16,v+0.16,0.35,4.6 if abs(v+8.2)>0.1 else 3.3,mat='trim')  # corner pilasters
    s.band(-3.4,5.74,-6.89,5.3,4.35,4.65,mat='trim',off=0.10)  # eave cornice / partial returns read
    s.steps(N,0.5,w=2.2,top=0.35,n=3)
    s.chimney(-1.4,3.4,5.6,8.2,w=0.55,mat='accent'); s.chimney(3.8,3.4,5.6,8.2,w=0.55,mat='accent')  # brick chimneys both slopes
    s.box(4.6,5.3,5.55,5.75,0.4,1.7,mat='trim')  # church sign by NE corner (lettering not modelled)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.6/ridge 7.7 m from Photos 01-04 proportion on documented 30-ft front; Overture height 4.60 m matches eave, not ridge.",photo_credit="NRHP nomination Text PDF Section 7 + Photos 01-04 embedded in Text PDF (Photos PDF not digitized)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
