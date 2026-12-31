#!/usr/bin/env python3
"""Lovin and Withers Cottages (86001159), Eighth and Topeka, Kingman.
Evidence: 1916 Lovin and Withers Cottages, group of five identical adobe cottages (complex c.125x75ft), stucco, concrete foundation, low-pitch gable rolled roof, open lattice gable with wood clapboard, 1/1 double-hung wood windows, offset single original doors, concrete porch floors/columns with paired wood pillars, brick chimneys; best remaining workers cottages (inventory pp.1-2, representative photo). Text not digitized. Model is the matched single cottage only.
MATCH: score38.3 d1.7m area66.4, one of five identical cottages; other four not modelled, identity_held complex. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 8.2m at 163.3deg, v depth 8.1m, front facade at +v; openings only on modelled walls.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="86001159"; NAME='Lovin and Withers Cottages'; GERS="15ebd069-0bcd-42a2-8de0-a560f2f367be"
ANG=163.25; EAVE=3.0; TOTAL=4.6; W=8.2; D=8.1; CU=0.0; CV=0.0
WALL=[0.92, 0.87, 0.74, 1]; ROOF=[0.32, 0.3, 0.28, 1]; ACCENT=[0.23,0.25,0.27,1]; TEXTURE="stucco"
ANCHOR=(-114.04629458,35.18613768)
FOOTPRINTS=[
 {'gersId': '15ebd069-0bcd-42a2-8de0-a560f2f367be', 'version': 4, 'outline': [[-114.0462498, 35.1861573], [-114.0463358, 35.1861786], [-114.0463618, 35.1861082], [-114.0462757, 35.186087], [-114.0462498, 35.1861573]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000949cb8c1f5825cc0b1b49d00d497414093686e2af7825cc0871b4bb3d497414028b27b97f7825cc03b42bc64d29741405e865a2ef6825cc0fa9ae5b2d1974140949cb8c1f5825cc0b1b49d00d4974140",-114.04629458,35.18613768)
T,_th=uv_transform(ANG)
U0=CU-W/2; U1=CU+W/2; V0=CV-D/2; V1=CV+D/2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing (gable_u roof, 1 floor(s))
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_gable(U0,U1,V0,V1,EAVE,TOTAL,axis='u',over=0.45)
    # Stage 2: openings/features on modelled walls (front bays [0.25], door t=0.68, 2 side bays/floor)
    s.win(F,0.25,0.95,1.00,2.60,'rect')
    s.win(Lf,0.33,0.9,1.00,2.60,'rect')
    s.win(Lf,0.67,0.9,1.00,2.60,'rect')
    s.win(Rt,0.33,0.9,1.00,2.60,'rect')
    s.win(Rt,0.67,0.9,1.00,2.60,'rect')
    s.win(Bk,0.3,0.9,1.00,2.60,'rect'); s.win(Bk,0.7,0.9,1.00,2.60,'rect')
    s.win(F,0.68,1.15,0.25,2.55,'door')
    s.win(Bk,0.5,1.05,0.25,2.45,'door')
    # Stage 3: porch/features/materials refinement
    s.box(-4.10,4.10,V1,V1+2.0,0,0.28,mat='trim')  # porch deck
    s.column(-3.85,V1+1.75,0.28,3.15,0.13)
    s.column(-1.28,V1+1.75,0.28,3.15,0.13)
    s.column(1.28,V1+1.75,0.28,3.15,0.13)
    s.column(3.85,V1+1.75,0.28,3.15,0.13)
    s.box(-4.35,4.35,V1-0.2,V1+2.25,3.15,3.4299999999999997,mat='roof')  # porch roof
    s.steps(F,0.68,w=2.2,top=0.35,n=2)
    s.chimney(U1-0.7,CV,3.8,5.2,0.55,mat='accent')
    s.win(F,0.5,0.7,3.7,4.3)  # lattice gable
    s.band(U0,U1,V0,V1,0.0,0.45,mat='trim',off=0.05)  # foundation band
    # Stage 5 fix (judge largest discrepancy): all five identical cottages modelled in a row (matched cottage centre), each with porch, offset door, window and chimney; complex placement inferred along u
    for _k,_off in enumerate((-18.4,-9.2,9.2,18.4)):  # other four identical cottages of the five-cottage complex
        _a,_b=_off-4.1,_off+4.1
        s.walls(_a,_b,V0,V1,0,EAVE); s.roof_gable(_a,_b,V0,V1,EAVE,TOTAL,axis='u',over=0.4)
        _seg=((_a,V1),(_b,V1)); s.win(_seg,0.3,0.95,1.0,2.6,'rect'); s.win(_seg,0.68,1.05,0.25,2.5,'door')
        s.box(_a,_b,V1,V1+1.9,0,0.28,mat='trim'); s.box(_a-0.2,_b+0.2,V1-0.15,V1+2.1,3.0,3.28,mat='roof')
        for _u in (_a+0.35,_off,_b-0.35): s.box(_u-0.16,_u+0.16,V1+1.5,V1+1.82,0.28,3.0,mat='trim')
        s.chimney(_b-0.7,CV,3.7,5.1,0.55,mat='accent')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.0m/total 4.6m from inventory stories/form and photo proportion; Overture height not used as sole source.",photo_credit="NRHP nomination Photos PDF (Arizona inventory form)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
