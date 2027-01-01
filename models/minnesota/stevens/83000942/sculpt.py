#!/usr/bin/env python3
"""Alberta Teachers House (83000942), Main St., Alberta.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF. 1917 Alberta Teachers House, 2.5-story rectangular frame building on high foundation, gable roof facing street, modest Craftsman detailing exposed rafter ends, brackets, varied surfaces shingle/clapboard/stucco, double-hung windows singly and in groups, front projecting window bay and open gable-roofed porch with Craftsman detailing, large dormers on both north and south sides, adjacent to Alberta Public School.
MATCH: REJECTED top candidate 04ab9f03 (score 30.0, dist 10m, 2971m2 = adjacent school building, wrong size/identity per nomination adjacency). Chosen 5f921b5a score 27.1, dist 12.9m, area 182.0m2 house-sized footprint; nearest defensible <=25m assumptive (identity_held). Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0.0deg from east, coordinates in metres about anchor; explicit sub-masses in build().
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="83000942"; NAME="Alberta Teachers House"; GERS="5f921b5a-af58-431e-9032-0f17eeb858a8"
ANG=0.0; EAVE=6.4; TOTAL=10.0
WALL=[0.8, 0.74, 0.62, 1]; ROOF=[0.42, 0.36, 0.3, 1]; ACCENT=[0.55, 0.48, 0.38, 1]; TEXTURE="wood"
ANCHOR=(-96.04830632,45.57591558)
FOOTPRINTS=[
 {'gersId': '5f921b5a-af58-431e-9032-0f17eeb858a8', 'version': 1, 'outline': [[-96.0481708, 45.5759596], [-96.0483568, 45.5759615], [-96.0483575, 45.5759267], [-96.0483893, 45.575927], [-96.0483906, 45.5758604], [-96.0481729, 45.5758583], [-96.0481708, 45.5759596]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000d1a7fa3a150358c09be84e0bb9c9464082a21e47180358c0a7203f1bb9c946400b410e4a180358c054b252f7b7c946407c3e6fcf180358c013f1d6f9b7c94640c41be3d4180358c0df8728cbb5c946406c83c943150358c0a9d08ab9b5c94640d1a7fa3a150358c09be84e0bb9c94640",-96.04830632,45.57591558)
T,_th=uv_transform(ANG)
def S(u0,v0,u1,v1): return ((u0,v0),(u1,v1))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-4.0,10.6,-6.3,5.1,0.9,EAVE)
    s.walls(-4.2,10.8,-6.5,5.3,0,0.9,mat='trim')  # high foundation
    s.roof_gable(-4.0,10.6,-6.3,5.1,EAVE,TOTAL,axis='u',over=0.6)
    s.walls(-6.6,-4.0,-6.1,1.3,0,5.2); s.roof_gable(-6.6,-4.0,-6.1,1.3,5.2,7.0,axis='v',over=0.4)
    # Stage 2: openings/features
    for t in (0.18,0.42,0.66,0.88):
        s.win(((-4.0,5.1),(10.6,5.1)),t,1.05,1.8,3.7); s.win(((-4.0,5.1),(10.6,5.1)),t,1.05,4.4,6.1)
        s.win(((-4.0,-6.3),(10.6,-6.3)),t,1.05,1.8,3.7); s.win(((-4.0,-6.3),(10.6,-6.3)),t,1.05,4.4,6.1)
    for t in (0.3,0.7):
        s.win(((10.6,-6.3),(10.6,5.1)),t,1.05,4.4,6.1)
    s.win(((10.6,-6.3),(10.6,5.1)),0.5,1.15,1.1,3.6,'door')
    s.win(((10.6,-6.3),(10.6,5.1)),0.5,0.9,7.4,9.0)
    # Stage 3: materials/refinement
    s.dormer(3.3,4.2,'N',6.9,w=3.4,h=1.9,depth=1.8)  # large north dormer
    s.dormer(3.3,-5.4,'S',6.9,w=3.4,h=1.9,depth=1.8)  # large south dormer
    s.box(10.6,12.6,-3.4,2.2,3.75,4.05,mat='roof')  # open front porch roof
    s.roof_gable(10.6,12.6,-3.4,2.2,4.05,5.1,axis='u',over=0.25)
    for v in (-3.1,2.0): s.column(12.35,v,0.9,3.75,0.17,mat='trim')
    s.prism([(10.6,2.6),(11.9,3.4),(11.9,4.9),(10.6,5.1)],0.9,3.7,mat='wall',cap='roof')  # front bay
    s.brackets(((-4.0,5.1),(10.6,5.1)),EAVE,n=12); s.brackets(((-4.0,-6.3),(10.6,-6.3)),EAVE,n=12)
    s.steps(((10.6,-6.3),(10.6,5.1)),0.5,w=2.2,top=1.1,n=4)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.4m/total 10.0m from nomination form, documented dimensions where given, and photo proportion; Overture height not used as authority.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
