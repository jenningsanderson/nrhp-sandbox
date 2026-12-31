#!/usr/bin/env python3
"""Lemhi County Courthouse (78001078), 1st St., N. and Broadway, Salmon, Idaho.
Evidence read/viewed: NPS nomination Section 7 text + Photos PDF (cache-tranche1-1).
Two-story brick courthouse, rusticated stone trim, inset central bay four hand-carved stone Doric columns, denticulated cornice interrupted by central dormer flanked by finials, broken pediment pedestal for stone statue of Justice (statue not spire), shallow hipped roof iron cresting, stone lintels/sills. Photo front from northeast.
MATCH: Chosen top candidate 6ca9aff3 (979.5 m2, 7.5 m): merged courthouse + later annex envelope at 1st St N/Broadway (206 Courthouse Dr); historic two-story block modelled in its SE/front (NE-facing) portion at evidence size 20.6x13.1 m, offset within envelope, rest left empty. Rejected cf987cb6 (355.3 m2, 19.4 m, east across street) and 48002796 (169.6 m2, 23.6 m). Merged-envelope flagged. Re-root fix 2026-12-30: previous footprint was selected from buggy match candidates (~80-140 m SE of the NRHP point); corrected match data (true score/distM) used here. Chosen GERS `6ca9aff3-750e-487b-8821-622cba8aa735` v2, score 32.5, dist 7.5 m, area 979.5 m2, Overture release 2026-12-16.0. Anchor = footprint ring vertex-mean (-113.902431360, 45.179310360), never the NRHP point.
Frame: u width 20.6m at -38deg, v depth 13.1m, front facade at +v; model centre offset OU=13.9 OV=10.2 within footprint envelope.
Anchor = footprint ring vertex-mean (-113.902431360, 45.179310360), never the NRHP point.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="78001078"; NAME="Lemhi County Courthouse"; GERS="6ca9aff3-750e-487b-8821-622cba8aa735"
ANG=-38; EAVE=7.6; TOTAL=10.6; W=20.6; D=11.2  # stage-6: shallower historic block in merged envelope
WALL=[0.55, 0.28, 0.2, 1]; ROOF=[0.45, 0.44, 0.43, 1]; ACCENT=[0.85, 0.82, 0.76, 1]; TEXTURE="brick"
ANCHOR=(-113.902431360,45.179310360)
FOOTPRINTS=[
 {'gersId': '6ca9aff3-750e-487b-8821-622cba8aa735', 'version': 2, 'outline': [[-113.9020596, 45.1792931], [-113.9023298, 45.1794462], [-113.9023788, 45.1794033], [-113.9024172, 45.1794251], [-113.9025121, 45.1793418], [-113.9025905, 45.1793862], [-113.9027007, 45.1792896], [-113.9025367, 45.1791967], [-113.9025056, 45.179224], [-113.9022826, 45.1790976], [-113.9020596, 45.1792931]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b000000be423058bb795cc001738813f3964640334d7dc5bf795cc01c32d417f8964640a3a60293c0795cc0b125f5aff696464044561234c1795cc0704ad466f7964640a26f1cc2c2795cc024e70eacf49646408acbf10ac4795cc0472d8320f6964640e22428d9c5795cc0a7412cf6f2964640257c4a29c3795cc08b06dfeaef9646403d1dd9a6c2795cc04354e1cff0964640feaf84ffbe795cc063658fabec964640be423058bb795cc001738813f3964640",-113.902431360,45.179310360)
T,_th=uv_transform(ANG)
OU=13.9; OV=10.2  # model centre offset within footprint envelope (m, u/v)
_T=T; T=lambda u,v,_T=_T: _T(u+OU,v+OV)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th); s.B.c=tuple(T(0,0))  # openings offset from model centre
    # Stage-6: shallower block (D=11.2), steeper hip, NO occluding centre panel;
    # symmetric six-bay front both halves, dark glazing, Justice statue retained.
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_hip(-W2,W2,-D2,D2,EAVE,TOTAL-1.35,4.4,over=0.45)
    s.box(-W2*0.5,W2*0.5,-0.12,0.12,TOTAL-1.37,TOTAL-1.15,mat='trim')  # iron cresting
    for i in range(6):
        t=(i+0.5)/6
        s.win(F,t,1.15,4.35,6.75,mat='roof')
        if i not in (2,3): s.win(F,t,1.15,1.15,3.15,mat='roof')
    for t in (0.42,0.58): s.win(F,t,1.0,1.15,3.15,mat='roof')  # behind colonnade, visible
    for seg in (Lf,Rt):
        for t in (0.18,0.5,0.82):
            s.win(seg,t,1.05,1.15,3.15,mat='roof'); s.win(seg,t,1.05,4.35,6.75,mat='roof')
    for t in (0.14,0.32,0.5,0.68,0.86):
        s.win(Bk,t,1.05,1.15,3.15,mat='roof'); s.win(Bk,t,1.05,4.35,6.75,mat='roof')
    s.win(F,0.5,1.8,0.55,3.3,'door')
    for u in (-2.7,-0.9,0.9,2.7): s.column(u,D2+0.42,0.55,EAVE-0.45,0.3)
    s.box(-3.7,3.7,D2-0.05,D2+0.8,EAVE-0.45,EAVE,mat='trim')
    s.steps(F,0.5,w=3.4,top=0.55,n=4)
    s.band(-W2,W2,-D2,D2,EAVE-0.5,EAVE,mat='trim',off=0.12)
    s.brackets(((-W2,D2+0.18),(W2,D2+0.18)),EAVE-0.02,n=15)
    s.band(-W2,W2,-D2,D2,0,0.7,mat='accent',off=0.06)
    s.box(-1.7,1.7,D2-0.5,D2+0.7,EAVE,TOTAL-1.6,mat='wall')  # central dormer
    s.win(((-1.7,D2+0.7),(1.7,D2+0.7)),0.5,1.1,EAVE+0.3,TOTAL-1.85,'arch',mat='roof')
    for a,b in ((-1.95,-0.42),(0.42,1.95)):  # broken pediment cheeks
        s.box(a,b,D2-0.55,D2+0.85,TOTAL-1.6,TOTAL-1.32,mat='trim')
        s.box(a+0.18 if a<0 else a,b-0.18 if b>0 else b,D2-0.4,D2+0.8,TOTAL-1.32,TOTAL-1.08,mat='trim')
    for u in (-2.2,2.2): s.cone(u,D2+0.35,0.23,EAVE+0.3,EAVE+1.1,mat='trim')
    s.box(-0.34,0.34,D2-0.05,D2+0.6,TOTAL-1.6,TOTAL-1.28,mat='trim')  # Justice pedestal
    s.cyl(0,D2+0.28,0.22,TOTAL-1.28,TOTAL-0.42,mat='trim')  # robed figure
    s.box(-0.18,0.18,D2+0.11,D2+0.45,TOTAL-0.48,TOTAL-0.1,mat='trim')
    s.cyl(0,D2+0.28,0.14,TOTAL-0.1,TOTAL+0.2,mat='trim')  # head
    s.box(-0.75,0.05,D2+0.2,D2+0.36,TOTAL-0.3,TOTAL-0.16,mat='trim')  # arm
    s.win(((-1.5,D2+0.28),(0.0,D2+0.28)),0.08,0.36,TOTAL-0.85,TOTAL-0.48,'disc',mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.6m/total 10.6m from nomination form + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
