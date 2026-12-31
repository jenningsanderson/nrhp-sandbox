#!/usr/bin/env python3
"""Salmon City Hall and Library (82000352), 200 Main St., Salmon, Idaho.
Evidence read/viewed: NPS nomination Section 7 text + Photos PDF (cache-tranche1-1).
One-story stone/concrete city hall+library, rectangular two blocks each entrance 3ft up, library transomed double doors flanked plate glass, city hall indented door + plate glass pair, dressed sandstone, stone lintels/sills/coping, basement, thin pilasters beveled tops, tiered keystone cornice. Photo from south-southwest (PDF caption mislabels Gooding; text Salmon 200 Main).
MATCH: Duplicate resolved by address: top candidate 71dfe25e (point-in) is 516 Main St (78001079), SE in the row; 200 Main St is at the NW end of the commercial row, so the NW-most unclaimed candidate in the corrected set, aa0130d9 (430.3 m2, 21.5 m, NW of 510-514), is taken as the assumptive envelope and the one-story two-block city hall/library modelled within it. FLAG: corrected candidate radius is centred on the clustered NRHP point near 510 Main, so the true 200 Main footprint may lie NW outside this set - identity unverified, awaiting judge/coordinator check. Re-root fix 2026-12-30: previous footprint was selected from buggy match candidates (~80-140 m SE of the NRHP point); corrected match data (true score/distM) used here. Chosen GERS `aa0130d9-25c7-4c39-a313-ac5328c5607f` v2, score 18.5, dist 21.5 m, area 430.3 m2, Overture release 2026-12-16.0. Anchor = footprint ring vertex-mean (-113.893361340, 45.175735840), never the NRHP point.
Frame: u width 12.9m at 152deg, v depth 33.8m, front facade at +v; model centre offset OU=-1.25 OV=2.6 within footprint envelope.
Anchor = footprint ring vertex-mean (-113.893361340, 45.175735840), never the NRHP point.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="82000352"; NAME="Salmon City Hall and Library"; GERS="aa0130d9-25c7-4c39-a313-ac5328c5607f"
ANG=152; EAVE=4.6; TOTAL=5.3; W=12.9; D=33.8
WALL=[0.72, 0.64, 0.55, 1]; ROOF=[0.45, 0.44, 0.43, 1]; ACCENT=[0.85, 0.82, 0.76, 1]; TEXTURE="ashlar"
ANCHOR=(-113.893361340,45.175735840)
FOOTPRINTS=[
 {'gersId': 'aa0130d9-25c7-4c39-a313-ac5328c5607f', 'version': 2, 'outline': [[-113.8933555, 45.1758412], [-113.8935362, 45.1756018], [-113.8933927, 45.1755479], [-113.8931894, 45.1758172], [-113.8933329, 45.1758711], [-113.8933555, 45.1758412]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000006000000e90c8cbc2c795cc00ba5e5f681964640b23275b22f795cc0330faa1e7a9646400d3f93582d795cc0d4b0845a789646409188df032a795cc08209922d81964640377cc15d2c795cc0e167b7f182964640e90c8cbc2c795cc00ba5e5f681964640",-113.893361340,45.175735840)
T,_th=uv_transform(ANG)
OU=-1.25; OV=2.6  # model centre offset within footprint envelope (m, u/v)
_T=T; T=lambda u,v,_T=_T: _T(u+OU,v+OV)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th); s.B.c=tuple(T(0,0))  # openings offset from model centre
    # Stage-6 QUALITY ONLY (identity unverified cap stands): stronger pilasters,
    # larger plate glass, tiered cornice, dark glazing on sides/rear.
    VB=D2-11.0
    s.walls(-W2,-0.35,VB,D2,0,EAVE)
    s.walls(-0.35,W2,VB,D2-1.25,0,EAVE)
    s.box(-W2-0.22,-0.2,VB-0.22,D2+0.22,EAVE,TOTAL-0.22,mat='roof')
    s.box(-0.5,W2+0.22,VB-0.22,D2-1.03,EAVE,TOTAL-0.22,mat='roof')
    s.band(-W2,-0.35,VB,D2,TOTAL-0.25,TOTAL,mat='trim',off=0.15)
    s.band(-0.35,W2,VB,D2-1.25,TOTAL-0.25,TOTAL,mat='trim',off=0.15)
    s.band(-W2,-0.35,VB,D2,EAVE-0.42,EAVE-0.12,mat='trim',off=0.12)  # cornice tier
    s.band(-0.35,W2,VB,D2-1.25,EAVE-0.42,EAVE-0.12,mat='trim',off=0.12)
    lib=((-W2,D2),(-0.35,D2)); hall=((-0.35,D2-1.25),(W2,D2-1.25))
    s.win(lib,0.5,2.0,0.95,3.5,'door')
    for t in (0.15,0.85): s.win(lib,t,1.95,1.2,3.75,mat='roof')  # plate glass, enlarged
    s.win(hall,0.14,1.3,0.95,3.5,'door')
    for t in (0.46,0.7): s.win(hall,t,1.8,1.2,3.75,mat='roof')
    s.win(hall,0.93,1.05,0.35,2.5,'door')
    s.steps(lib,0.5,w=3.0,top=0.95,n=5); s.steps(hall,0.14,w=2.4,top=0.95,n=5)
    for u,v in ((-W2+0.35,D2),(-1.95,D2),(-0.7,D2),(-0.05,D2-1.25),(W2-0.35,D2-1.25)):
        s.box(u-0.24,u+0.24,v,v+0.34,0.35,EAVE+0.18,mat='trim')  # pilasters, deeper
        s.box(u-0.34,u+0.34,v,v+0.42,EAVE+0.18,EAVE+0.45,mat='trim')
    s.box(-4.35,-3.25,D2,D2+0.4,EAVE-0.8,EAVE-0.05,mat='trim')  # tiered keystone
    s.box(-4.12,-3.48,D2,D2+0.5,EAVE-0.05,EAVE+0.42,mat='trim')
    s.box(-3.95,-3.65,D2,D2+0.56,EAVE+0.42,EAVE+0.8,mat='trim')
    for seg in (((-W2,VB),(-W2,D2)),((W2,D2-1.25),(W2,VB))):
        for t in (0.3,0.62): s.win(seg,t,1.5,1.2,3.7,mat='roof')
    for t in (0.25,0.5,0.75): s.win(((W2,VB),(-W2,VB)),t,1.5,1.2,3.7,mat='roof')
    s.band(-W2,-0.35,VB,D2,0,0.9,mat='accent',off=0.06)
    s.band(-0.35,W2,VB,D2-1.25,0,0.9,mat='accent',off=0.06)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.6m/total 5.3m from nomination form + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
