#!/usr/bin/env python3
"""Robb, Andrew W., House (82003690), 1321 Boston, Muskogee.
Evidence read: NPS nomination Section 7 (Text PDF in cache-ok7-0); Photos PDF fetched, viewed where sheet rendered, otherwise text-dominant (see README). 1905 two-story brick Victorian, basement+floored attic, ~40x40ft, balustraded wrap-around front porch, plain back porch, single dormer, two brick chimneys, leaded/stained glass.
MATCH: chosen GERS a867f573-e8da-4d51-ad3c-d6baff85182d score 39.6 dist 0.4m area 162m2 name=None. Score/margin per brief.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u width 10.3m at 161.3deg, v depth 15.8m, front +v.
No procedural generator; explicit dimensions/features from evidence above."""
import sys
from pathlib import Path
REF="82003690"; NAME='Robb, Andrew W., House'; GERS="a867f573-e8da-4d51-ad3c-d6baff85182d"
ANG=161.3; EAVE=6.6; TOTAL=9.4; W=10.3; D=15.8
WALL=[0.55, 0.3, 0.24, 1]; ROOF=[0.36, 0.32, 0.3, 1]; ACCENT=[0.16,0.19,0.23,1]; TEXTURE="brick"
ANCHOR=(-95.38535638,35.74536385)
FOOTPRINTS=[{'gersId': 'a867f573-e8da-4d51-ad3c-d6baff85182d', 'version': 4, 'outline': [[-95.3852741, 35.7454163], [-95.3853823, 35.7454461], [-95.3854387, 35.7453114], [-95.3853304, 35.7452816], [-95.3852741, 35.7454163]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000bcdfb254a8d857c0e23323cd69df414044bd851aaad857c023371ec76adf414037c71407abd857c0012b2c5d66df4140e589d640a9d857c0c027316365df4140bcdfb254a8d857c0e23323cd69df4140",-95.38535638,35.74536385)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing (2 floor(s), eave 6.6m, total 9.4m)
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_hip(-W2,W2,-D2,D2,EAVE,TOTAL,min(W,D)*0.32,over=0.42)
    # Stage 2: openings — 4 front bays, 4 side bays, floor bands (0.75,2.55), (4.05,5.85)
    for h0,h1 in [(0.75,2.55), (4.05,5.85)]:
        for i in range(4):
            t=(i+0.5)/4
            if h0<1 and abs(t-0.5)<0.6/4: continue
            s.win(F,t,min(1.15,W/4*0.52),h0,h1)
        for i in range(4):
            t=(i+0.5)/4; s.win(Lf,t,min(1.05,D/4*0.5),h0,h1); s.win(Rt,t,min(1.05,D/4*0.5),h0,h1)
        for i in range(max(2,4-1)):
            s.win(Bk,(i+0.5)/max(2,4-1),1.0,h0,h1)
    s.win(F,0.5,1.55,0.12,2.65,'door')
    # Stage 3: materials/refinement + documented identity features (porch_wrap,dormer,chimney2)
    s.box(-W2-1.8,W2+1.8,D2,D2+2.2,0,0.28,mat='trim'); s.roof_hip(-W2-1.9,W2+1.9,D2-0.2,D2+2.5,2.85,3.7,1.6,over=0.2)
    for i in range(6): s.column(-W2-1.4+i*(W+2.8)/5,D2+2.0,0.28,2.85,0.13)
    s.rail(((-W2-1.6,D2+2.05),(W2+1.6,D2+2.05)),0.35,1.05,n=15)
    s.steps(F,0.5,w=2.4,top=0.35,n=2)
    s.dormer(0,D2-1.7,'n',EAVE-0.25,w=1.15,h=1.45,depth=1.5)
    s.chimney(-W2+0.7,0,EAVE-0.8,TOTAL+0.6,0.85); s.chimney(W2-0.7,0,EAVE-0.8,TOTAL+0.6,0.85)
    s.band(-W2,W2,-D2,D2,0.02,0.42,mat='trim',off=0.07)  # water table/foundation band
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.6m/total 9.4m from nomination stories/dimensions + photo proportion; Overture height 3.652099370956421 not used as authority.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
