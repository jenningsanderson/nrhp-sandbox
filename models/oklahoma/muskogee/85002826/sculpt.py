#!/usr/bin/env python3
"""Officer's Quarters (85002826), 907 Coppinger Ave., Fort Gibson.
Evidence read: NPS nomination Section 7 (Text PDF in cache-ok7-0); Photos PDF fetched, viewed where sheet rendered, otherwise text-dominant (see README). 1868-70 two-story wooden officer quarters stone foundation, porch entirely around main floor, small rear addition, double quarters 30x60ft, high airy rooms, open fireplaces, large doors/windows.
MATCH: chosen GERS dc25a1bd-6757-4fff-ae09-fb749a17e909 score 34.5 dist 5.5m area 316m2 name=None. score34.5 dist5.5m; porch-around footprint larger than core
Anchor = footprint ring vertex-mean, never NRHP point. Frame u width 22.2m at 7.7deg, v depth 22.6m, front +v.
No procedural generator; explicit dimensions/features from evidence above."""
import sys
from pathlib import Path
REF="85002826"; NAME="Officer's Quarters"; GERS="dc25a1bd-6757-4fff-ae09-fb749a17e909"
ANG=7.7; EAVE=6.6; TOTAL=9.2; W=22.2; D=22.6
WALL=[0.88, 0.84, 0.74, 1]; ROOF=[0.4, 0.36, 0.32, 1]; ACCENT=[0.16,0.19,0.23,1]; TEXTURE="wood"
ANCHOR=(-95.25211598,35.80920733)
FOOTPRINTS=[{'gersId': 'dc25a1bd-6757-4fff-ae09-fb749a17e909', 'version': 2, 'outline': [[-95.2521997, 35.8092749], [-95.2521694, 35.8091999], [-95.2522225, 35.8091857], [-95.2521821, 35.8090861], [-95.2519661, 35.8091437], [-95.2520066, 35.8092434], [-95.2520755, 35.809225], [-95.2521059, 35.8092999], [-95.2521997, 35.8092749]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000e8e3350a24d057c0a17ce65196e7414053831f8b23d057c09736c1dc93e741402f34d76924d057c008f2a26593e74140be0864c023d057c0f892212290e74140d8cc6b3620d057c0d9a1500592e7414013584ae020d057c07ec0a84995e74140dd27470122d057c0840d4faf94e741403ce8c88022d057c0fa939d2397e74140e8e3350a24d057c0a17ce65196e74140",-95.25211598,35.80920733)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing (2 floor(s), eave 6.6m, total 9.2m)
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_hip(-W2,W2,-D2,D2,EAVE,TOTAL,min(W,D)*0.32,over=0.42)
    # Stage 2: openings — 5 front bays, 4 side bays, floor bands (0.75,2.55), (4.05,5.85)
    for h0,h1 in [(0.75,2.55), (4.05,5.85)]:
        for i in range(5):
            t=(i+0.5)/5
            if h0<1 and abs(t-0.5)<0.6/5: continue
            s.win(F,t,min(1.15,W/5*0.52),h0,h1)
        for i in range(4):
            t=(i+0.5)/4; s.win(Lf,t,min(1.05,D/4*0.5),h0,h1); s.win(Rt,t,min(1.05,D/4*0.5),h0,h1)
        for i in range(max(2,5-1)):
            s.win(Bk,(i+0.5)/max(2,5-1),1.0,h0,h1)
    s.win(F,0.5,1.55,0.12,2.65,'door')
    # Stage 3: materials/refinement + documented identity features (porch_wrap,chimney2)
    s.box(-W2-1.8,W2+1.8,D2,D2+2.2,0,0.28,mat='trim'); s.roof_hip(-W2-1.9,W2+1.9,D2-0.2,D2+2.5,2.85,3.7,1.6,over=0.2)
    for i in range(6): s.column(-W2-1.4+i*(W+2.8)/5,D2+2.0,0.28,2.85,0.13)
    s.rail(((-W2-1.6,D2+2.05),(W2+1.6,D2+2.05)),0.35,1.05,n=15)
    s.steps(F,0.5,w=2.4,top=0.35,n=2)
    s.chimney(-W2+0.7,0,EAVE-0.8,TOTAL+0.6,0.85); s.chimney(W2-0.7,0,EAVE-0.8,TOTAL+0.6,0.85)
    s.band(-W2,W2,-D2,D2,0.02,0.42,mat='trim',off=0.07)  # water table/foundation band
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.6m/total 9.2m from nomination stories/dimensions + photo proportion; Overture height 5.638654708862305 not used as authority.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
