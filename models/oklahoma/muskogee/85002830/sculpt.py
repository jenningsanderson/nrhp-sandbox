#!/usr/bin/env python3
"""Commandant's Quarters (85002830), 905 Coppinger Ave., Fort Gibson.
Evidence read: NPS nomination Section 7 (Text PDF in cache-ok7-0); Photos PDF fetched, viewed where sheet rendered, otherwise text-dominant (see README). 1868-70 2.5-story massive native stone commandant quarters 46x40ft English basement, hip roof widow's walk, four massive chimneys two sides, small 2/2 upper windows above hipped piazza roof, four 2/2 windows flanking large entry decorative transom, elevated open wooden piazza (later narrower entry porch).
MATCH: chosen GERS 92defd2c-d8ba-4adc-a2ba-d634c1a16758 score 36.0 dist 4.0m area 141m2 name=None. score36 dist4m
Anchor = footprint ring vertex-mean, never NRHP point. Frame u width 9.7m at 19.9deg, v depth 14.5m, front +v.
No procedural generator; explicit dimensions/features from evidence above."""
import sys
from pathlib import Path
REF="85002830"; NAME="Commandant's Quarters"; GERS="92defd2c-d8ba-4adc-a2ba-d634c1a16758"
ANG=19.9; EAVE=8; TOTAL=11.5; W=9.7; D=14.5
WALL=[0.72, 0.64, 0.52, 1]; ROOF=[0.4, 0.36, 0.32, 1]; ACCENT=[0.16,0.19,0.23,1]; TEXTURE="stone"
ANCHOR=(-95.25231020,35.80913330)
FOOTPRINTS=[{'gersId': '92defd2c-d8ba-4adc-a2ba-d634c1a16758', 'version': 2, 'outline': [[-95.2523335, 35.8090569], [-95.2522319, 35.8090868], [-95.2522869, 35.8092097], [-95.2523885, 35.8091798], [-95.2523335, 35.8090569]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000db8b683b26d057c0340d2f2d8fe741408260449124d057c00ad0002890e74140642df47725d057c0908df62e94e74140bc58182227d057c0bbca243493e74140db8b683b26d057c0340d2f2d8fe74140",-95.25231020,35.80913330)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing (2 floor(s), eave 8m, total 11.5m)
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_hip(-W2,W2,-D2,D2,EAVE,TOTAL,min(W,D)*0.32,over=0.42)
    # Stage 2: openings — 5 front bays, 4 side bays, floor bands (0.75,2.55), (4.75,6.55)
    for h0,h1 in [(0.75,2.55), (4.75,6.55)]:
        for i in range(5):
            t=(i+0.5)/5
            if h0<1 and abs(t-0.5)<0.6/5: continue
            s.win(F,t,min(1.15,W/5*0.52),h0,h1)
        for i in range(4):
            t=(i+0.5)/4; s.win(Lf,t,min(1.05,D/4*0.5),h0,h1); s.win(Rt,t,min(1.05,D/4*0.5),h0,h1)
        for i in range(max(2,5-1)):
            s.win(Bk,(i+0.5)/max(2,5-1),1.0,h0,h1)
    s.win(F,0.5,1.55,0.12,2.65,'door')
    # Stage 3: materials/refinement + documented identity features (porch_full,chimney4,widowwalk)
    s.box(-W2,W2,D2,D2+2.2,0,0.28,mat='trim'); s.roof_shed_v(-W2-0.2,W2+0.2,D2-0.2,D2+2.5,3.25,2.75,over=0.2)
    for i in range(5): s.column(-W2+0.4+i*(W-0.8)/4,D2+2.0,0.28,2.8,0.13)
    s.rail(((-W2+0.2,D2+2.05),(W2-0.2,D2+2.05)),0.35,1.05,n=13)
    s.steps(F,0.5,w=2.4,top=0.35,n=2)
    for u in (-W2+0.8,W2-0.8):
        for v in (-D2/2,D2/2): s.chimney(u,v,EAVE-0.5,TOTAL+0.7,0.95)
    s.box(-2.6,2.6,-1.8,1.8,TOTAL-0.25,TOTAL+0.05,mat='trim'); s.rail(((-2.6,1.8),(2.6,1.8)),TOTAL,TOTAL+0.75,n=9)
    s.band(-W2,W2,-D2,D2,0.02,0.42,mat='trim',off=0.07)  # water table/foundation band
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8m/total 11.5m from nomination stories/dimensions + photo proportion; Overture height 4.091745376586914 not used as authority.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
