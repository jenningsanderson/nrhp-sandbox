#!/usr/bin/env python3
"""Williams, E. B., House (86001177), 531 E. Oak St., Kingman.
Evidence: 1887 E.B. Williams House, Queen Anne Cottage, 1 story 35x35ft, wood wide clapboard, tongue-and-groove enclosed porch corner, cut shingles in gable ends, steep-pitch gable corrugated-metal roof, enclosed multi-lite window in gable, fixed plate/paired/discrete 1/1 windows, offset porch single door flanked by large window, enclosed 3/4 east side porch, open west porch square columns; address corrected 513 to 531 E Oak (inventory pp.1-2 photo NE; Text PDF is address amendment only).
MATCH: score36.3 d3.7m area202.7 margin19.2; duplicate claim by 86001179 rejected there in favour of western footprint. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 10.7m at -12.3deg, v depth 10.7m, front facade at +v; openings only on modelled walls.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="86001177"; NAME='Williams, E. B., House'; GERS="42002ba5-a3ec-4346-9206-3d9e1c995e03"
ANG=-12.26; EAVE=3.6; TOTAL=6.6; W=10.7; D=10.7; CU=0.0; CV=0.0
WALL=[0.85, 0.8, 0.7, 1]; ROOF=[0.55, 0.57, 0.58, 1]; ACCENT=[0.23,0.25,0.27,1]; TEXTURE="clapboard"
ANCHOR=(-114.05048675,35.19065841)
FOOTPRINTS=[
 {'gersId': '42002ba5-a3ec-4346-9206-3d9e1c995e03', 'version': 4, 'outline': [[-114.0505516, 35.1906253], [-114.0504876, 35.190614], [-114.0504945, 35.1905876], [-114.0504033, 35.1905715], [-114.0503664, 35.190711], [-114.050473, 35.1907298], [-114.0504769, 35.1907152], [-114.0505256, 35.1907238], [-114.050537, 35.1906806], [-114.0505516, 35.1906253]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000a000000ac30c73c3c835cc025a5ea6866984140a0b657303b835cc07214200a669841402f88484d3b835cc0f682aa2c659841401247c3ce39835cc05b069ca5649841404e34fe3339835cc065fed137699841402f151bf33a835cc0b2af86d56998414006ad76033b835cc0d06c0d5b6998414017e7b9cf3b835cc0d0c831a3699841403b8f8aff3b835cc0a77dce3868984140ac30c73c3c835cc025a5ea6866984140",-114.05048675,35.19065841)
T,_th=uv_transform(ANG)
U0=CU-W/2; U1=CU+W/2; V0=CV-D/2; V1=CV+D/2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing (gable_v roof, 1 floor(s))
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_gable(U0,U1,V0,V1,EAVE,TOTAL,axis='v',over=0.45)
    # Stage 2: openings/features on modelled walls (front bays [0.25], door t=0.62, 3 side bays/floor)
    s.win(F,0.25,0.95,1.00,2.70,'rect')
    s.win(Lf,0.25,0.9,1.00,2.70,'rect')
    s.win(Lf,0.50,0.9,1.00,2.70,'rect')
    s.win(Lf,0.75,0.9,1.00,2.70,'rect')
    s.win(Rt,0.25,0.9,1.00,2.70,'rect')
    s.win(Rt,0.50,0.9,1.00,2.70,'rect')
    s.win(Rt,0.75,0.9,1.00,2.70,'rect')
    s.win(Bk,0.3,0.9,1.00,2.70,'rect'); s.win(Bk,0.7,0.9,1.00,2.70,'rect')
    s.win(F,0.62,1.15,0.25,2.55,'door')
    s.win(Bk,0.5,1.05,0.25,2.45,'door')
    # Stage 3: porch/features/materials refinement
    s.box(-5.35,5.35,V1,V1+2.0,0,0.28,mat='trim')  # porch deck
    s.column(-5.10,V1+1.75,0.28,3.15,0.13)
    s.column(-2.55,V1+1.75,0.28,3.15,0.13)
    s.column(0.00,V1+1.75,0.28,3.15,0.13)
    s.column(2.55,V1+1.75,0.28,3.15,0.13)
    s.column(5.10,V1+1.75,0.28,3.15,0.13)
    s.box(-5.60,5.60,V1-0.2,V1+2.25,3.15,3.4299999999999997,mat='roof')  # porch roof
    s.box(U1,U1+1.8,V0+1,V1+2.0,0,0.28,mat='trim'); s.box(U1-0.2,U1+2.0,V0+0.8,V1+2.25,3.15,3.4299999999999997,mat='roof')  # wraparound side verandah
    s.column(U1+1.55,-3.35,0.28,3.15,0.13)
    s.column(U1+1.55,0.00,0.28,3.15,0.13)
    s.column(U1+1.55,4.35,0.28,3.15,0.13)
    s.steps(F,0.62,w=2.2,top=0.35,n=2)
    s.win(F,0.5,0.9,4.8,5.7)  # multi-lite gable window
    s.box(U1-2.2,U1,V0,V1,0,3.0,mat='wall')  # enclosed east porch (approx side)
    s.band(U0,U1,V0,V1,0.0,0.45,mat='trim',off=0.05)  # foundation band
    # Stage 5 fix (judge largest discrepancy): enclosed east porch (solid, windowed) distinguished from open west porch on square columns; cut-shingle gable band/window
    s.box(U1-0.1,U1+2.0,V0+1.2,V1+0.6,0,3.05,mat='wall')  # enclosed 3/4 east porch, solid
    s.box(U1-0.3,U1+2.25,V0+1.0,V1+0.85,3.05,3.35,mat='roof')
    s.win(((U1+2.01,V0+1.2),(U1+2.01,V1+0.6)),0.3,1.4,0.95,2.6,'rect'); s.win(((U1+2.01,V0+1.2),(U1+2.01,V1+0.6)),0.7,1.4,0.95,2.6,'rect')
    s.box(U0-2.0,U0,V0+2.0,V1+0.6,0,0.28,mat='trim')  # open west porch
    s.box(U0-2.25,U0+0.15,V0+1.8,V1+0.85,3.05,3.35,mat='roof')
    for _v in (V0+2.5,V1+0.25): s.box(U0-1.98,U0-1.62,_v-0.18,_v+0.18,0.28,3.05,mat='trim')  # square columns
    s.band(U0,U1,V0,V1,3.62,4.5,mat='accent',off=0.05)  # cut-shingle gable band
    s.win(F,0.5,1.25,4.55,5.75,'rect')  # enclosed multi-lite gable window
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.6m/total 6.6m from inventory stories/form and photo proportion; Overture height not used as sole source.",photo_credit="NRHP nomination Photos PDF (Arizona inventory form)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
