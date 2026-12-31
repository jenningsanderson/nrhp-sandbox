#!/usr/bin/env python3
"""Anderson, Dr. A. G., House (92000929), Jct. of Duncan and Main Sts., Eudora.
Evidence: Board-and-batten cypress/pine frame house on brick piers, cross-gable roof reconstructed with sawn wood shingles (formerly corrugated tin over hand-split shakes), T-plan, full-facade west porch with dropped shed roof on six box columns, front door flanked by 6/6 double-hung windows, three decorative interior brick chimneys (one per room), north elevation three 6/6 windows incl. gable center, east single-leaf entrance near south corner of T gable end.
MATCH: Chosen score 39.9, dist 0.1m, area 537.3m2 merged L footprint extending east into neighbour; modelled documented house in west strip (14m wide x 12.3m deep). identity_held: merged footprint.
Frame: u along front facade at 90deg, front at +v, W=14m D=12.3m.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="92000929"; NAME="Anderson, Dr. A. G., House"; GERS="fe0b33d0-ee04-4689-b21e-ab17858be8f8"
ANG=90; EAVE=3.6; TOTAL=6.3; W=14; D=12.3
U0=-7; U1=7; V0=2.3; V1=14.6
WALL=[0.76, 0.7, 0.6, 1]; ROOF=[0.42, 0.36, 0.28, 1]; ACCENT=[0.3, 0.28, 0.25, 1]; TEXTURE="board"
ANCHOR=(-91.26164938,33.10925247)
FOOTPRINTS=[
 {'gersId': 'fe0b33d0-ee04-4689-b21e-ab17858be8f8', 'version': 2, 'outline': [[-91.2618005, 33.1093639], [-91.2618056, 33.1091753], [-91.2616742, 33.1091728], [-91.2616728, 33.1092244], [-91.2614734, 33.1092207], [-91.2614698, 33.1093577], [-91.2618005, 33.1093639]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000e564e256c1d056c077eee2a2ff8d4040387a466cc1d056c0f783cb74f98d40403fcd2445bfd056c06fced25ff98d40402d90453fbfd056c06ef6ac10fb8d40408871edfabbd056c0eb45a3f1fa8d404011f9d3ebbbd056c06b88e06eff8d4040e564e256c1d056c077eee2a2ff8d4040",-91.26164938,33.10925247)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Massing

    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_gable(U0,U1,V0+3.5,V1,EAVE,TOTAL,axis='v',over=0.35)  # main front gable section
    s.walls(U0,U1,V0,V0+5.0,0,EAVE)  # T cross section rear
    s.roof_gable(U0,U1,V0,V0+5.0,EAVE,TOTAL-0.4,axis='u',over=0.35)  # cross gable
    s.box(U0,U1,V1,V1+2.2,0,0.3,mat='trim')  # porch deck
    # Openings/features

    s.win(F,0.5,1.2,0.25,2.6,'door')
    for t in (0.22,0.78): s.win(F,t,1.0,0.9,2.7)
    for t in (0.25,0.5,0.75): s.win(Rt,t,1.0,0.9,2.7)
    s.win(Rt,0.5,0.9,4.3,5.5)
    for t in (0.3,0.7): s.win(Lf,t,1.0,0.9,2.7)
    s.win(Bk,0.82,1.1,0.25,2.5,'door'); s.win(Bk,0.4,1.0,0.9,2.7)
    # Materials/refinement

    for u in (-6.6,-4.0,-1.35,1.35,4.0,6.6): s.box(u-0.14,u+0.14,V1+2.0,V1+2.28,0.3,3.0,mat='trim')  # six box columns
    s.roof_shed_v(U0,U1,V1,V1+2.4,3.55,2.95,over=0.25)  # dropped shed porch roof
    s.chimney(-3.5,10.5,5.2,7.0,0.75); s.chimney(3.5,10.5,5.2,7.0,0.75); s.chimney(0,4.8,5.0,6.7,0.75)
    s.steps(F,0.5,w=2.2,top=0.3,n=2)

    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.6m/total 6.3m from nomination form, story count and photo proportion; Overture height used only as sanity check where noted.",photo_credit="NRHP nomination Text PDF (Photos PDF placeholder/not separately digitized)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
