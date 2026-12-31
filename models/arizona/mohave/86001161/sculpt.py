#!/usr/bin/env python3
"""Lovin & Withers Investment House (86001161), 722 E. Beale St., Kingman.
Evidence: c.1914 Lovin & Withers Investment House, Bungalow, 1 story 35x30ft, native basalt stone with tufa foundation, low-pitch gable rolled roof, boxed bracketed broad overhangs, double-hung multi-lite over one, paired and triplet segmental-arched windows, recessed front entry under broad overhang, concrete floor, lattice in gable; only native-stone Craftsman bungalow (inventory pp.1-2, photo SW). Text not digitized.
MATCH: score30.8 d9.2m area183.5 margin8.8; nearest<=25m assumptive, footprint larger than 35x30ft (enclosed porch/addition), identity_held. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 10.7m at 166.2deg, v depth 12.0m, front facade at +v; openings only on modelled walls.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="86001161"; NAME='Lovin & Withers Investment House'; GERS="4f5316d6-d59e-4c86-beed-13aeeee9aaf1"
ANG=166.24; EAVE=3.2; TOTAL=5.0; W=10.7; D=12.0; CU=0.0; CV=0.0
WALL=[0.24, 0.23, 0.22, 1]; ROOF=[0.32, 0.3, 0.28, 1]; ACCENT=[0.23,0.25,0.27,1]; TEXTURE="stone"
ANCHOR=(-114.04656566,35.18824607)
FOOTPRINTS=[
 {'gersId': '4f5316d6-d59e-4c86-beed-13aeeee9aaf1', 'version': 4, 'outline': [[-114.0464685, 35.1882931], [-114.0465824, 35.1883158], [-114.0466083, 35.1882289], [-114.0466552, 35.1882382], [-114.0466688, 35.1881927], [-114.0465079, 35.1881607], [-114.0464685, 35.1882931]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000d4f20357f9825cc0ff4701fd199841406e24bf34fb825cc0f8286dbb1a984140380e61a1fb825cc0bed474e2179841400e8c1766fc825cc0d06d783018984140976f229ffc825cc048ecc9b2169841405c6045fcf9825cc03c725aa615984140d4f20357f9825cc0ff4701fd19984140",-114.04656566,35.18824607)
T,_th=uv_transform(ANG)
U0=CU-W/2; U1=CU+W/2; V0=CV-D/2; V1=CV+D/2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing (gable_u roof, 1 floor(s))
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_gable(U0,U1,V0,V1,EAVE,TOTAL,axis='u',over=0.45)
    # Stage 2: openings/features on modelled walls (front bays [0.22, 0.78], door t=0.5, 3 side bays/floor)
    s.win(F,0.22,0.95,1.00,2.70,'arch')
    s.win(F,0.78,0.95,1.00,2.70,'arch')
    s.win(Lf,0.25,0.9,1.00,2.70,'arch')
    s.win(Lf,0.50,0.9,1.00,2.70,'arch')
    s.win(Lf,0.75,0.9,1.00,2.70,'arch')
    s.win(Rt,0.25,0.9,1.00,2.70,'arch')
    s.win(Rt,0.50,0.9,1.00,2.70,'arch')
    s.win(Rt,0.75,0.9,1.00,2.70,'arch')
    s.win(Bk,0.3,0.9,1.00,2.70,'arch'); s.win(Bk,0.7,0.9,1.00,2.70,'arch')
    s.win(F,0.5,1.15,0.25,2.55,'door')
    s.win(Bk,0.5,1.05,0.25,2.45,'door')
    # Stage 3: porch/features/materials refinement
    s.box(-3.32,3.32,V1,V1+2.0,0,0.28,mat='trim')  # porch deck
    s.column(-3.07,V1+1.75,0.28,3.15,0.13)
    s.column(-1.02,V1+1.75,0.28,3.15,0.13)
    s.column(1.02,V1+1.75,0.28,3.15,0.13)
    s.column(3.07,V1+1.75,0.28,3.15,0.13)
    s.box(-3.57,3.57,V1-0.2,V1+2.25,3.15,3.4299999999999997,mat='roof')  # porch roof
    s.steps(F,0.5,w=2.2,top=0.35,n=2)
    s.win(F,0.5,0.8,3.9,4.6)  # lattice gable
    s.brackets(F,3.1,n=8)
    s.band(U0,U1,V0,V1,0.0,0.45,mat='trim',off=0.05)  # foundation band
    # Stage 5 fix (judge largest discrepancy): dark native basalt walls with tufa foundation, broad bracketed overhang and recessed entry replacing column-porch read, triplet segmental windows
    s.box(U0-0.35,U1+0.35,V1-0.2,V1+2.5,3.25,3.55,mat='roof')  # broad bracketed overhang over recessed entry
    s.brackets(F,3.22,n=11)
    s.win(F,0.5,1.7,0.25,2.85,'door')  # recessed entry under overhang
    for _t in (0.14,0.24,0.34,0.66,0.76,0.86): s.win(F,_t,0.82,1.0,2.75,'arch')  # paired/triplet segmental-arched windows
    s.band(U0,U1,V0,V1,0.0,0.75,mat='trim',off=0.09)  # tufa foundation contrast
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.2m/total 5.0m from inventory stories/form and photo proportion; Overture height not used as sole source.",photo_credit="NRHP nomination Photos PDF (Arizona inventory form)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
