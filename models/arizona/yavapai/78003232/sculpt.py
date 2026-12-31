#!/usr/bin/env python3
"""Hawkins House (78003232), 122 S. Mt. Vernon, Prescott, Arizona.
Evidence read/viewed: NPS nomination inventory Text PDF (physical description) + Photos PDF viewed in cache-az5-1. 1895 Queen Anne derivation, 2.5-story wood frame fairly symmetrical, rectangular plan long axis perpendicular to street except two window bays terminating in short gables intersecting single large gabled form running length of house, front gable Palladian window and curved eave overhang, clapboard lower, small classical porch detailing. Photo viewed: steep front gable, arched Palladian window, full porch.
MATCH: Chosen b1c414e1 (score 26.4, dist 13.6m, area 93.4m2, 8.0m front x 11.9m deep long-axis-perpendicular, west side S Mt Vernon = even 122). Nearest e15724dd NOT used: Burmister/Timerhoff 116 S Mt Vernon (78003219, other tranche) already sculpted that GERS as a 30x50ft match; duplicate non-merged footprint avoided by taking next house south in address order (116=e15724dd, 122=b1c414e1). North candidate 51f30b86 long-axis-parallel rejected. identity_held, coordinator to confirm Burmister/Hawkins ordering. Anchor = footprint ring vertex-mean (-112.46350360,34.54131585), never NRHP point [-112.46329227299998, 34.541370305000044].
Frame: u along front facade (W=7.95m), v depth (D=11.87m), front facade at +v, ANG=-90deg. Openings placed on modelled walls (porch/main-block walls inset from footprint bbox where noted), porches attached to those walls.
No procedural generator; explicit dimensions/features from evidence above. Unseen elevations follow documented rhythm; inference flagged in README."""
import math, sys
from pathlib import Path
REF="78003232"; NAME="Hawkins House"; GERS="b1c414e1-7e26-4d78-bf96-9800ed3c66e3"
ANG=-90; EAVE=6.5; TOTAL=10.0; W=7.948; D=11.865
U0=-3.974; U1=3.974; V0=-5.933; V1=5.933
WALL=[0.92, 0.9, 0.84, 1]; ROOF=[0.4, 0.34, 0.29, 1]; ACCENT=[0.16, 0.2, 0.24, 1]; TEXTURE="clapboard"
ANCHOR=(-112.46350360,34.54131585)
FOOTPRINTS=[
 {'gersId': 'b1c414e1-7e26-4d78-bf96-9800ed3c66e3', 'version': 1, 'outline': [[-112.4634389, 34.5412804], [-112.4634393, 34.5413518], [-112.4635683, 34.5413513], [-112.4635679, 34.5412799], [-112.4634389, 34.5412804]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000006ecca1fba81d5cc09ffb17ad48454140984b4ffda81d5cc0bc500a044b45414097fd5f1aab1d5cc0d492d8ff4a4541406d7eb218ab1d5cc0b73de6a8484541406ecca1fba81d5cc09ffb17ad48454140",-112.46350360,34.54131585)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing/roof
    # front east=+v; steep front gable (ridge along depth v), side window bays added in stage 3
    s.walls(U0,U1,V0,V1-1.9,0,EAVE)
    s.roof_gable(U0,U1,V0,V1-1.9,EAVE,TOTAL,axis='v',over=0.45)
    s.box(U0,U1,V1-1.9,V1,0,0.4,mat='trim')  # porch deck
    # Stage 2: openings/features on modelled walls
    Fm=((U0,V1-1.9),(U1,V1-1.9))
    s.win(Fm,0.68,1.2,0.4,2.75,'door')
    s.win(Fm,0.28,1.25,0.95,2.85)
    for t in (0.28,0.68):
        s.win(Fm,t,1.1,3.95,6.1)
    s.win(Fm,0.5,1.35,7.15,9.05,'arch')  # Palladian window in front gable
    for t in (0.24,0.76):
        s.win(Lf,t,0.9,1.0,2.8); s.win(Lf,t,0.9,4.0,6.0)
        s.win(Rt,t,0.9,1.0,2.8); s.win(Rt,t,0.9,4.0,6.0)
    s.win(Bk,0.5,0.95,4.0,6.0); s.win(Bk,0.5,1.05,0.35,2.5,'door')
    # Stage 3: materials/refinement
    for u in (U0+0.35,(U0+U1)/2,U1-0.35):
        s.column(u,V1-0.25,0.4,3.3,0.12)
    s.box(U0-0.15,U1+0.15,V1-2.05,V1+0.12,3.3,3.55,mat='roof')  # porch roof attached to front wall
    s.rail(((U0,V1-0.12),(U1,V1-0.12)),0.4,1.2,n=9)
    # two side window bays with short cross-gables intersecting main roof (legible, not collapsed)
    for sgn,uu in ((-1,U0),(1,U1)):
        a,b=(uu-0.85,uu+0.05) if sgn<0 else (uu-0.05,uu+0.85)
        s.walls(a,b,(V0+V1)/2-1.7,(V0+V1)/2+1.7,0,6.1)
        s.roof_gable(a,b,(V0+V1)/2-1.7,(V0+V1)/2+1.7,6.1,8.15,axis='u',over=0.3)
    s.win(((U0-0.85,(V0+V1)/2+1.7),(U0-0.85,(V0+V1)/2-1.7)),0.5,1.3,1.0,2.9)
    s.win(((U0-0.85,(V0+V1)/2+1.7),(U0-0.85,(V0+V1)/2-1.7)),0.5,1.3,4.0,6.0)
    s.win(((U1+0.85,(V0+V1)/2-1.7),(U1+0.85,(V0+V1)/2+1.7)),0.5,1.3,1.0,2.9)
    s.win(((U1+0.85,(V0+V1)/2-1.7),(U1+0.85,(V0+V1)/2+1.7)),0.5,1.3,4.0,6.0)
    s.band(U0,U1,V0,V1-1.9,6.25,6.5,mat='trim',off=0.08)
    s.steps(((U0,V1),(U1,V1)),0.68,w=2.0,top=0.4,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.5m/total 10.0m from nomination stories/form + photo proportion; Overture height not used as eave.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
