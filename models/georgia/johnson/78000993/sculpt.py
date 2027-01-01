#!/usr/bin/env python3
"""Grice Inn (78000993), E. Elm St., Wrightsville.
Evidence: 1905 Grice Inn, two-story four-over-four central-hall, brick stretcher-bond lower level with segmental arches, clapboard upper level, double porch with lattice balustrade wrapping south (Elm) and east (State) sides, shed porch roofs on chamfered posts (lower posts on low brick wall), gable-resting-on-hip roof, two interior chimneys at apex, 9/9 windows, central door flanked by two windows each level front, State St elevation same without upper door, two-room rear (north) addition two years later across back porch/dogtrot with central chimney. Photos viewed: south+east facades corner view.
MATCH: score 37.4, nearest 2.6m, area 296.4m2, margin 26.9; stepped footprint = main block (U-4.4..10.5,V-12.2..1.9) + north addition (U-9.3..3.3,V1.4..8.8), fits Elm/State corner description. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0deg, main rect U-4.4..10.5 x V-12.2..1.9 m about anchor.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="78000993"; NAME="Grice Inn"; GERS="d6167081-907e-4665-9798-a96a2a1dd0b8"
ANG=0; EAVE=6.9; TOTAL=9.8
U0,U1,V0,V1=-4.4,10.5,-12.2,1.9
WALL=[0.8, 0.74, 0.64, 1]; ROOF=[0.34, 0.32, 0.3, 1]; ACCENT=[0.3, 0.22, 0.18, 1]; TEXTURE="clapboard"
ANCHOR=(-82.71624020,32.72970139)
FOOTPRINTS=[
 {'gersId': 'd6167081-907e-4665-9798-a96a2a1dd0b8', 'version': 2, 'outline': [[-82.7162048, 32.7297182], [-82.7162055, 32.7297814], [-82.7163396, 32.7297804], [-82.7163389, 32.7297141], [-82.716288, 32.7297145], [-82.7162867, 32.7295913], [-82.7161284, 32.7295924], [-82.7161297, 32.7297188], [-82.7162048, 32.7297182]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000090000003f4fa84cd6ad54c0e325ee67675d4040c8ed974fd6ad54c0531d177a695d40401ab50c82d8ad54c083a1b371695d404091161d7fd8ad54c00d778945675d40401ba19fa9d7ad54c06075e448675d4040d3c32ba4d7ad54c01b796a3f635d4040286f360cd5ad54c080b4a448635d40406f4caa11d5ad54c060a3f66c675d40403f4fa84cd6ad54c0e325ee67675d4040",-82.71624020,32.72970139)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    # main block: brick lower, clapboard upper (single wall mat; band marks split)
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_hip(U0,U1,V0,V1,EAVE,8.6,4.5)          # hip base
    s.roof_gable(-1.5,7.5,-9,0,8.2,TOTAL,axis='u',over=0.2)  # gable resting on hip
    # north two-room addition, raised on brick posts
    s.walls(-9.3,3.3,1.4,8.8,0.6,4.9)  # stage-5 rear addition raised, reads two-room
    s.roof_gable(-9.3,3.3,1.4,8.8,4.9,6.7,axis='u',over=0.3)
    # Stage 2: openings/features
    SF=((U1,V0),(U0,V0))  # south front, read east->west
    for t in (0.14,0.32,0.68,0.86):
        s.win(SF,t,1.05,1.2,3.1,'arch'); s.win(SF,t,1.05,4.3,6.3)
    s.win(SF,0.5,1.25,0.25,3.1,'door'); s.win(SF,0.5,1.25,3.9,6.3,'door')
    EF=((U1,V0),(U1,V1))  # east State St elevation, no upper door
    for t in (0.16,0.38,0.62,0.84):
        s.win(EF,t,1.05,1.2,3.1,'arch'); s.win(EF,t,1.05,4.3,6.3)
    for t in (0.3,0.7):
        s.win(Lf,t,1.0,4.3,6.3)
    s.win(Bk,0.5,1.1,0.25,2.9,'door')
    NF2=((-9.3,8.8),(3.3,8.8))
    for t in (0.25,0.55,0.82): s.win(NF2,t,1.0,1.5,3.4)
    # Stage 3: materials/refinement
    # double porch wrapping south + east, lattice balustrade upper
    # stage-5: porch depth 1.6m (was 2.2 beyond footprint), lattice balustrade
    for (a,b) in (((U0,V0-1.6),(U1+1.6,V0-1.6)),((U1+1.6,V0-1.6),(U1+1.6,V1))):
        s.rail((a,b),3.75,4.65,n=30)
    for u in [U0+0.8*i for i in range(19)]:  # lattice uprights south
        s.box(u-0.05,u+0.05,V0-1.65,V0-1.55,3.8,4.6,mat='trim')
    for v in [V0+0.8*i for i in range(18)]:  # lattice uprights east
        s.box(U1+1.55,U1+1.65,v-0.05,v+0.05,3.8,4.6,mat='trim')
    s.box(U0,U1+1.6,V0-1.6,V0,3.55,3.75,mat='trim')
    s.box(U1,U1+1.6,V0,V1,3.55,3.75,mat='trim')
    s.roof_shed_v(U0,U1+1.6,V0-1.8,V0,6.55,7.05,over=0.15)
    s.roof_shed_u(U1,U1+1.8,V0-1.6,V1,7.05,6.55,over=0.15)
    for u in (-4,-0.5,3,6.5,10,11.8):
        s.column(u,V0-1.45,0.7,3.55,0.11); s.column(u,V0-1.45,3.75,6.6,0.10)
    for v in (-9,-5.5,-2,1.4):
        s.column(U1+1.45,v,0.7,3.55,0.11); s.column(U1+1.45,v,3.75,6.6,0.10)
    s.box(U0,U1+1.6,V0-1.65,V0-1.35,0,0.7,mat='accent')
    s.box(U1+1.35,U1+1.65,V0,V1,0,0.7,mat='accent')
    s.band(U0,U1,V0,V1,0,3.55,mat='accent',off=0.04)     # brick lower level
    for u in (0.5,5.5): s.chimney(u,-4.5,8.8,10.6,0.85)  # apex chimneys
    s.chimney(-3,5.1,5.4,6.9,0.8)                        # addition chimney
    s.steps(((U1,V0-1.6),(U0,V0-1.6)),0.5,w=2.0,top=0.7,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.9m/total 9.8m from nomination stories/form + photo proportion; Overture height 4.01840877532959 checked.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
