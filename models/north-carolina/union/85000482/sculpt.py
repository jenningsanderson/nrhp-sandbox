#!/usr/bin/env python3
"""US Post Office--Monroe (85000482), 407 N. Main St., Monroe.
Evidence: NPS Text/Photos PDFs in cache-shared are not-digitized placeholders; substitute
NARA nomination Section 7 text read via search extract, no photos viewed. 1913 two-story seven-by-four-bay English-bond red brick Neoclassical federal post office on raised cut-ashlar basement; five central front bays under classical portico on Corinthian columns, 15/15 sash with segmental arches/keystones, limestone pilasters, urn/festoon stone panels, plain stone band + soldier course + dentil stone cornice + stone-capped blind parapet concealing low hip roof; side bays 8/8 in round-arched niches below, 4/4 above; sympathetic 1966 two-story south and northwest additions in lighter Flemish brick (inside chosen footprint). Front taken as east (+u, Main St) - flagged inference.
MATCH: score 90.0 point-in-footprint, dist 0.0m, area 941.8m2, margin 82.1 over next candidate; footprint includes 1966 additions so larger than 1913 seven-by-four-bay main block alone. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 32.0m at -1.0deg, v depth 31.9m.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="85000482"; NAME="US Post Office--Monroe"; GERS="f8a0c4f9-29aa-45a8-a75a-61cecd76bdba"
ANG=-1.0; EAVE=8.6; TOTAL=10.1; W=32.0; D=31.9
WALL=[0.55,0.32,0.26,1]; ROOF=[0.40,0.42,0.45,1]; ACCENT=[0.18,0.20,0.24,1]; TEXTURE="brick"
ANCHOR=(-80.55078350000001,34.98374166666667)
FOOTPRINTS=[
 {'gersId': 'f8a0c4f9-29aa-45a8-a75a-61cecd76bdba', 'version': 2, 'outline': [[-80.550568, 34.983886], [-80.550879, 34.98388], [-80.550875, 34.983742], [-80.550912, 34.983741], [-80.550907, 34.983597], [-80.55056, 34.983604], [-80.550568, 34.983886]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000588e90813c2354c0027ff8f9ef7d41406743fe99412354c02098a3c7ef7d4140c74b3789412354c0cfd90242eb7d414055be6724422354c0ff5d9f39eb7d4140cc086f0f422354c0ccb8a981e67d4140179f02603c2354c07e1b62bce67d4140588e90813c2354c0027ff8f9ef7d4140",-80.55078350000001,34.98374166666667)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_hip(-W2+0.4,W2-0.4,-D2+0.4,D2-0.4,EAVE,TOTAL,4.5,over=0.1)  # low hip behind parapet
    s.box(W2,W2+1.5,-8.5,8.5,7.9,8.6,mat='trim')  # portico entablature
    E=((W2,-D2),(W2,D2)); Wd=((-W2,D2),(-W2,-D2)); N=((-W2,D2),(W2,D2)); S=((W2,-D2),(-W2,-D2))
    for i in range(7):
        t=(i+0.5)/7; s.win(E,t,1.7,1.4,5.2,'arch'); s.win(E,t,1.3,5.9,7.9)
    s.win(E,0.5,2.0,0.4,3.4,'door')
    for seg in (N,S):
        for i in range(6):
            t=(i+0.5)/6; s.win(seg,t,1.5,1.5,5.0,'arch'); s.win(seg,t,1.2,5.9,7.9)
    for i in range(6):
        t=(i+0.5)/6; s.win(Wd,t,1.4,1.6,4.8); s.win(Wd,t,1.2,5.9,7.9)
    for v in (-8.5,-5.1,-1.7,1.7,5.1,8.5): s.column(W2+1.25,v,0.5,7.9,0.34)  # Corinthian portico columns (simplified)
    s.band(-W2,W2,-D2,D2,8.15,8.6,mat='trim',off=0.12)  # dentil cornice + blind parapet
    s.band(-W2,W2,-D2,D2,5.45,5.7,mat='trim',off=0.07)   # molded stone band
    s.band(-W2,W2,-D2,D2,0.0,1.1,mat='trim',off=0.08)    # raised ashlar basement
    s.box(W2-0.1,W2+1.7,-9.2,9.2,0.0,0.5,mat='trim')     # portico podium
    s.steps(((W2+1.7,-9.2),(W2+1.7,9.2)),0.5,w=3.0,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave/parapet 8.6m, hip ridge 10.1m inferred from documented two stories on raised basement + low hip behind parapet; Overture height 7.48m not used.",photo_credit="NRHP nomination (NARA substitute text; NPS PDF not digitized)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
