#!/usr/bin/env python3
"""Free Will Baptist Church (80000310), Ridge Top Road, New Durham.
Evidence read/viewed: NPS nomination Section 7 (Text PDF) + Photos PDF viewed.
1819 one-story 3-bay rectangular post-and-beam, gable roof, clapboard, gable front to road, broad gable facade pilasters/box cornice/massive triangular pediment, paired brackets, center recessed 6-panel door flanked by pilasters, 12/12 sash shuttered, two-level square clapboard belfry added 1869 (lower repeats cornice/pilasters/brackets; upper louvered, lattice balustrade, pyramidal corner posts with spheres), 2 chimneys. Photo viewed: white church, dark roof/shutters, tall two-stage tower with pinnacles.
MATCH: REJECTED all tranche candidates (nearest 102 m, score 0, no name/address convergence; NRHP point ~65 m south of church). Reassigned in same Overture 2026-12-16.0 data to dd0c6983: 13.6x16.8 m ML footprint at published church location 43.40036,-71.15868 (56 Ridge Rd, north side of Ridge Rd), matching gable-front church plan. identity_held flag: reassignment beyond tranche candidates, verify in index.
Anchor = footprint ring vertex-mean (-71.1586776,43.4003047), never NRHP point.
Frame: u at -88.0 deg from east, dimensions explicit in build().
No procedural generator; explicit dimensions from evidence above."""
import sys
from pathlib import Path
REF="80000310"; NAME="Free Will Baptist Church"; GERS="dd0c6983-5fd2-4e64-a22e-55df8b7084ab"
ANG=-88.0; EAVE=4.6; TOTAL=13.0
WALL=[0.94, 0.93, 0.89, 1]; ROOF=[0.3, 0.29, 0.28, 1]; ACCENT=[0.15, 0.16, 0.15, 1]; TEXTURE="clapboard"
ANCHOR=(-71.1586776,43.4003047)
FOOTPRINTS=[{'gersId': 'dd0c6983-5fd2-4e64-a22e-55df8b7084ab', 'version': 4, 'outline': [[-71.1585896, 43.4002309], [-71.1585969, 43.4003827], [-71.1587657, 43.4003784], [-71.1587583, 43.4002266], [-71.1585896, 43.4002309]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000165ffe5426ca51c0a02c21c43ab34540cfaf9c7326ca51c02d3185bd3fb34540804e9c3729ca51c02d0373993fb34540fd9d921829ca51c0a1fe0ea03ab34540165ffe5426ca51c0a02c21c43ab34540",-71.1586776,43.4003047)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-8.4,8.4,-6.8,6.8,0,EAVE)
    s.roof_gable(-8.4,8.4,-6.8,6.8,EAVE,7.4,axis='u',over=0.4)
    s.walls(5.6,8.2,-1.7,1.7,6.2,9.0)
    s.walls(5.9,7.9,-1.35,1.35,9.0,11.6)
    F=((8.4,-6.8),(8.4,6.8)); Bk=((-8.4,6.8),(-8.4,-6.8)); Lf=((-8.4,-6.8),(8.4,-6.8)); Rt=((8.4,6.8),(-8.4,6.8))
    s.win(F,0.5,1.15,0.35,2.75,'door')
    for t in (0.18,0.82): s.win(F,t,1.0,1.1,3.5)
    for seg in (Lf,Rt):
        for t in (0.2,0.45,0.7,0.9): s.win(seg,t,1.0,1.1,3.5)
    for t in (0.3,0.7): s.win(Bk,t,1.0,1.1,3.5)
    for seg in (((5.9,-1.35),(5.9,1.35)),((7.9,1.35),(7.9,-1.35)),((5.9,-1.35),(7.9,-1.35)),((7.9,1.35),(5.9,1.35))):
        s.win(seg,0.5,1.15,9.45,11.25)
    s.band(-8.4,8.4,-6.8,6.8,4.25,4.6,mat='trim',off=0.12)
    s.brackets(((8.75,-6.8),(8.75,6.8)),4.55,n=8)
    s.box(5.45,8.35,-1.85,1.85,8.85,9.1,mat='trim')
    s.box(5.7,8.1,-1.55,1.55,11.55,11.85,mat='trim')
    s.rail(((5.7,-1.55),(8.1,-1.55)),11.85,12.35,n=7); s.rail(((8.1,1.55),(5.7,1.55)),11.85,12.35,n=7)
    for u,v in ((5.85,-1.4),(5.85,1.4),(7.95,-1.4),(7.95,1.4)): s.cone(u,v,0.28,11.85,13.0,mat='trim',seg=4)
    s.chimney(-5.5,0,6.0,8.2,w=0.7); s.chimney(1.5,0,6.8,8.6,w=0.7)
    s.steps(F,0.5,w=1.8,top=0.35,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.6m/total 13.0m from nomination form, stated dimensions and photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
