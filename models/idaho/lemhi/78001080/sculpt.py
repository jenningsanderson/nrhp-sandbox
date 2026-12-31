#!/usr/bin/env python3
"""Salmon Odd Fellows Hall (78001080), 510--514 Main St., Salmon, Idaho.
Evidence read/viewed: NPS nomination Section 7 text + Photos PDF (cache-tranche1-1).
Two-story buff brick hall terra cotta details, pilasters demarcate three store bays, round-arched entry fanlight, lodge second floor, each bay three sash with transoms capped piers, terra cotta bands, smaller keystone windows incl oval stained glass, modest cornice. Photo front from west.
MATCH: Chosen top candidate 61f885d1 (540.5 m2, 0.9 m): NW of 71dfe25e in the Main St row, consistent with 510-514 Main St NW of 516; 15.4 m SW front fits the three-bay buff-brick facade, 35.4 m depth is the lodge-hall lot depth. Distinct from 78001079's 71dfe25e (duplicate-GERS resolved). Rejected aa0130d9 (430.3 m2, 21.5 m, next NW building). Re-root fix 2026-12-30: previous footprint was selected from buggy match candidates (~80-140 m SE of the NRHP point); corrected match data (true score/distM) used here. Chosen GERS `61f885d1-7a58-4a2d-83dd-b723cbce701d` v2, score 39.1, dist 0.9 m, area 540.5 m2, Overture release 2026-12-16.0. Anchor = footprint ring vertex-mean (-113.893197960, 45.175689040), never the NRHP point.
Frame: u width 15.4m at 152deg, v depth 35.4m, front facade at +v; model centre offset OU=-1.5 OV=3.2 within footprint envelope.
Anchor = footprint ring vertex-mean (-113.893197960, 45.175689040), never the NRHP point.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="78001080"; NAME="Salmon Odd Fellows Hall"; GERS="61f885d1-7a58-4a2d-83dd-b723cbce701d"
ANG=152; EAVE=7.4; TOTAL=8.2; W=15.4; D=35.4
WALL=[0.78, 0.66, 0.5, 1]; ROOF=[0.45, 0.44, 0.43, 1]; ACCENT=[0.85, 0.82, 0.76, 1]; TEXTURE="brick"
ANCHOR=(-113.893197960,45.175689040)
FOOTPRINTS=[
 {'gersId': '61f885d1-7a58-4a2d-83dd-b723cbce701d', 'version': 2, 'outline': [[-113.8931894, 45.1758172], [-113.8933927, 45.1755479], [-113.8932208, 45.1754835], [-113.8930075, 45.1757661], [-113.8931794, 45.1758305], [-113.8931894, 45.1758172]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000060000009188df032a795cc08209922d819646400d3f93582d795cc0d4b0845a78964640d80693872a795cc06abe4a3e769646404be5ed0827795cc06b9fe9807f9646407f1deed929795cc0d591239d819646409188df032a795cc08209922d81964640",-113.893197960,45.175689040)
T,_th=uv_transform(ANG)
OU=-1.5; OV=3.2  # model centre offset within footprint envelope (m, u/v)
_T=T; T=lambda u,v,_T=_T: _T(u+OU,v+OV)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th); s.B.c=tuple(T(0,0))  # openings offset from model centre
    # Stage-6: historic hall at evidence depth in front of merged lot envelope;
    # rear portion demoted to lower addition, parapet + inset hip (no flat slab),
    # enlarged oval/fanlight/storefronts, dark glazing, party sides articulated.
    VB=-2.0  # main hall back wall; 19.7m deep, rest of 35.4m envelope demoted
    s.walls(-W2,W2,VB,D2,0,EAVE)
    s.walls(-W2,W2,-D2,VB,0,5.3)  # lower rear addition
    s.roof_hip(-W2,W2,VB,D2,EAVE-0.15,TOTAL-0.05,4.2,over=0.1)
    s.box(-W2-0.15,W2+0.15,-D2-0.15,VB+0.15,5.3,5.75,mat='roof')
    s.band(-W2,W2,VB,D2,EAVE-0.35,EAVE+0.25,mat='trim',off=0.16)  # parapet/cornice
    s.brackets(((-W2,D2+0.2),(W2,D2+0.2)),EAVE-0.05,n=13)
    for c in (0.18,0.5,0.82):
        for dt in (-0.058,0,0.058):
            if c==0.5 and dt==0: continue
            s.win(F,c+dt,1.02,4.1,6.55,mat='roof')
            s.win(F,c+dt,1.02,6.62,6.95,mat='roof')  # transom
    s.win(F,0.5,1.4,4.7,6.1,'disc',mat='roof')  # oval stained glass, enlarged
    for t in (0.34,0.66): s.win(F,t,0.8,4.55,6.2,'arch',mat='roof')
    for c in (0.18,0.82): s.win(F,c,3.4,0.5,3.1,mat='roof')  # storefronts
    for t in (0.4,0.6): s.win(F,t,1.45,0.5,3.1,mat='roof')
    s.win(F,0.5,1.6,0.12,3.05,'arch',mat='roof')  # round-arched entry
    s.win(F,0.5,1.35,2.6,3.95,'disc',mat='roof')  # fanlight, enlarged
    for u in (-W2+0.3,-W2*0.34,W2*0.34,W2-0.3):  # pilasters, deeper
        s.box(u-0.34,u+0.34,D2,D2+0.42,0,EAVE,mat='trim')
        s.box(u-0.48,u+0.48,D2,D2+0.52,3.5,3.95,mat='trim')
    s.band(-W2,W2,VB,D2,3.65,3.95,mat='trim',off=0.1)  # terra-cotta bands
    s.band(-W2,W2,VB,D2,6.95,7.22,mat='trim',off=0.1)
    for seg in (((-W2,VB),(-W2,D2)),((W2,D2),(W2,VB))):  # main party sides
        for t in (0.2,0.5,0.8):
            s.win(seg,t,1.0,4.15,6.45,mat='roof'); s.win(seg,t,1.0,1.05,2.95,mat='roof')
    for seg in (((-W2,-D2),(-W2,VB)),((W2,VB),(W2,-D2))):  # rear addition sides, sparse
        for t in (0.3,0.7): s.win(seg,t,0.95,1.4,3.6,mat='roof')
    for t in (0.3,0.5,0.7):
        s.win(Bk,t,0.95,1.1,2.9,mat='roof'); s.win(Bk,t,0.95,3.3,4.9,mat='roof')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.4m/total 8.2m from nomination form + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
