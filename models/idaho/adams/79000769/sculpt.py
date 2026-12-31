#!/usr/bin/env python3
"""Meadows Schoolhouse (79000769), ID 55, New Meadows, Idaho.
Evidence read/viewed: NPS nomination Section 7 text + Photos PDF (cache-tranche1-1).
Two-story brick school symmetrical box hipped roof, pedimented gable outset entrance pavilion eave returns circular ventilator shingled face, large inset open belfry hipped roof, segmental-arch windows, gabled porch round-arched double doors. Photo from northwest.
MATCH: Chosen top candidate bd2737a0 (97.3 m2, 11.5 m): compact box directly south of ID 55 (nomination: south of Highway 55, block 15 old Meadows) with NE entrance-pavilion protrusion, matching the symmetrical two-story schoolhouse + outset pavilion + belfry; W/D refit to 11.5x13.6 m. Rejected e2e4f42e (161.9 m2, 38.1 m, north of highway). Re-root fix 2026-12-30: previous footprint was selected from buggy match candidates (~80-140 m SE of the NRHP point); corrected match data (true score/distM) used here. Chosen GERS `bd2737a0-4fc4-49dc-9e6d-51153bd37c91` v4, score 28.5, dist 11.5 m, area 97.3 m2, Overture release 2026-12-16.0. Anchor = footprint ring vertex-mean (-116.246569000, 44.960769625), never the NRHP point.
Frame: u width 11.5m at 0deg, v depth 13.6m, front facade at +v; model centre offset OU=-0.35 OV=-1.6 within footprint envelope.
Anchor = footprint ring vertex-mean (-116.246569000, 44.960769625), never the NRHP point.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="79000769"; NAME="Meadows Schoolhouse"; GERS="bd2737a0-4fc4-49dc-9e6d-51153bd37c91"
ANG=0; EAVE=7.2; TOTAL=11.8; W=11.5; D=13.6
WALL=[0.55, 0.28, 0.2, 1]; ROOF=[0.45, 0.44, 0.43, 1]; ACCENT=[0.93, 0.91, 0.86, 1]; TEXTURE="brick"
ANCHOR=(-116.246569000,44.960769625)
FOOTPRINTS=[
 {'gersId': 'bd2737a0-4fc4-49dc-9e6d-51153bd37c91', 'version': 4, 'outline': [[-116.246644, 44.960694], [-116.246549, 44.960695], [-116.246551, 44.960782], [-116.246501, 44.960783], [-116.246502, 44.960817], [-116.24658, 44.960816], [-116.246579, 44.960785], [-116.246646, 44.960785], [-116.246644, 44.960694]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000090000004c70ea03c90f5dc051bb5f05f87a464023f77475c70f5dc02237c30df87a4640f372d87dc70f5dc0f14a92e7fa7a46409a5b21acc60f5dc0c1c6f5effa7a4640831953b0c60f5dc06d382c0dfc7a464040f67af7c70f5dc09dbcc804fc7a4640583849f3c70f5dc062bebc00fb7a46401cec4d0cc90f5dc062bebc00fb7a46404c70ea03c90f5dc051bb5f05f87a4640",-116.246569000,44.960769625)
T,_th=uv_transform(ANG)
OU=-0.35; OV=-1.6  # model centre offset within footprint envelope (m, u/v)
_T=T; T=lambda u,v,_T=_T: _T(u+OU,v+OV)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th); s.B.c=tuple(T(0,0))  # openings offset from model centre
    # Stage-6: segmental/square dark sash (no tall pale pointed), pavilion projects
    # further with legible pediment band + large dark circular ventilator.
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_hip(-W2,W2,-D2,D2,EAVE,TOTAL-2.9,3.4,over=0.5)
    s.walls(-3.0,3.0,D2-1.2,D2+1.15,0,EAVE+0.7)  # outset entrance pavilion
    s.roof_gable(-3.0,3.0,D2-1.2,D2+1.15,EAVE+0.7,TOTAL-1.55,axis='v',over=0.4)
    s.box(-3.35,3.35,D2+0.95,D2+1.35,EAVE+0.42,EAVE+0.78,mat='trim')  # pediment band
    for u in (-3.25,3.25): s.box(u-0.32,u+0.32,D2+0.7,D2+1.3,EAVE+0.4,EAVE+0.72,mat='trim')
    pav=((-3.0,D2+1.15),(3.0,D2+1.15))
    s.win(pav,0.5,1.35,EAVE+0.75,EAVE+2.1,'disc',mat='roof')  # circular ventilator
    s.win(pav,0.5,1.8,4.4,6.5,mat='roof')  # square-headed pair over entrance
    s.win(pav,0.5,1.9,0.25,3.15,'arch',mat='roof')  # round-arched double doors
    for t in (0.1,0.24,0.76,0.9):
        s.win(F,t,1.18,1.25,3.05,mat='roof'); s.win(F,t,1.18,4.4,6.35,mat='roof')
        s.box(-W2+W*t-0.68,-W2+W*t+0.68,D2,D2+0.14,3.05,3.28,mat='trim')  # segmental lintel
        s.box(-W2+W*t-0.68,-W2+W*t+0.68,D2,D2+0.14,6.35,6.58,mat='trim')
    for seg in (Lf,Rt):
        for t in (0.16,0.34,0.52,0.7,0.88):
            s.win(seg,t,1.12,1.25,3.05,mat='roof'); s.win(seg,t,1.12,4.4,6.35,mat='roof')
    for t in (0.25,0.5,0.75):
        s.win(Bk,t,1.12,1.25,3.05,mat='roof'); s.win(Bk,t,1.12,4.4,6.35,mat='roof')
    s.roof_gable(-2.5,2.5,D2+1.15,D2+3.0,3.6,4.55,axis='v',over=0.2)  # gabled porch
    s.box(-2.5,2.5,D2+1.15,D2+3.0,0,0.35,mat='accent')
    for u in (-2.2,2.2): s.column(u,D2+2.72,0.35,3.5,0.16)
    s.steps(pav,0.5,w=3.0,top=0.35,n=3)
    BV=D2-0.9  # large open belfry over pavilion
    s.box(-1.7,1.7,BV-1.7,BV+1.7,TOTAL-3.05,TOTAL-2.7,mat='trim')
    for u in (-1.5,1.5):
        for v in (BV-1.5,BV+1.5): s.column(u,v,TOTAL-2.7,TOTAL-0.95,0.16)
    s.rail(((-1.5,BV+1.5),(1.5,BV+1.5)),TOTAL-1.95,TOTAL-1.15,n=9)
    s.rail(((1.5,BV-1.5),(-1.5,BV-1.5)),TOTAL-1.95,TOTAL-1.15,n=9)
    s.rail(((-1.5,BV-1.5),(-1.5,BV+1.5)),TOTAL-1.95,TOTAL-1.15,n=9)
    s.rail(((1.5,BV+1.5),(1.5,BV-1.5)),TOTAL-1.95,TOTAL-1.15,n=9)
    s.pyramid(0,BV,2.15,2.15,TOTAL-0.95,TOTAL+0.3)
    s.band(-W2,W2,-D2,D2,0,0.75,mat='accent',off=0.06)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.2m/total 11.8m from nomination form + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
