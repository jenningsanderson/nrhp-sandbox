#!/usr/bin/env python3
"""Hill House (78003235), 144 S. Park, Prescott, Arizona.
Evidence read/viewed: NPS nomination inventory Text PDF (physical description) + Photos PDF viewed in cache-az5-1. 1906 Twentieth Century Transitional, 2.5-story wood frame symmetrical massing roughly rectangular plan, bay window south, carport north, one-story wing west, gabled roof with single central gable extending through eave line with drop-arch cutout, classical-capital porch columns. Photo viewed: central front gable, full porch, paired upper windows.
MATCH: Chosen 0699ef44 (score 23.1, dist 16.9m, area 166.2m2, Overture height 7.14m supporting 2.5 stories, west side S Park = even 144). South candidate 0e30ca40 larger/no height rejected as neighbour. identity_held assumptive. Anchor = footprint ring vertex-mean (-112.47774747,34.54105095), never NRHP point [-112.47745391399997, 34.54100106300007].
Frame: u along front facade (W=11.93m), v depth (D=18.48m), front facade at +v, ANG=-90deg. Openings placed on modelled walls (porch/main-block walls inset from footprint bbox where noted), porches attached to those walls.
No procedural generator; explicit dimensions/features from evidence above. Unseen elevations follow documented rhythm; inference flagged in README."""
import math, sys
from pathlib import Path
REF="78003235"; NAME="Hill House"; GERS="0699ef44-cda1-4990-b92d-71b043b9481d"
ANG=-90; EAVE=6.8; TOTAL=9.6; W=11.927; D=18.477
U0=-5.256; U1=6.671; V0=-7.476; V1=11.001
WALL=[0.92, 0.9, 0.84, 1]; ROOF=[0.3, 0.28, 0.27, 1]; ACCENT=[0.16, 0.2, 0.24, 1]; TEXTURE="clapboard"
ANCHOR=(-112.47774747,34.54105095)
FOOTPRINTS=[
 {'gersId': '0699ef44-cda1-4990-b92d-71b043b9481d', 'version': 2, 'outline': [[-112.4776407, 34.5409906], [-112.4776275, 34.5410837], [-112.4777805, 34.5410985], [-112.4777859, 34.5410603], [-112.4778212, 34.5410637], [-112.477829, 34.5410089], [-112.4776407, 34.5409906]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000446f4caa911e5cc0c238132e3f454140e50aef72911e5cc008f30d3b42454140a88aa9f4931e5cc013b534b7424541405bbf4f0b941e5cc0fcd4c2764145414078d55e9f941e5cc0c146489341454140250516c0941e5cc0272c96c73f454140446f4caa911e5cc0c238132e3f454140",-112.47774747,34.54105095)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 5 fix: drop-arch central gable legible, south bay / north carport / west wing distinct;
    # paired upper windows moved clear of gable (bowtie overlap removed). Front east=+v.
    s.walls(U0+1.6,U1-1.4,V0+3.4,V1-2.2,0,EAVE)
    s.roof_gable(U0+1.6,U1-1.4,V0+3.4,V1-2.2,EAVE,TOTAL,axis='u',over=0.5)
    s.walls(U0+3.0,U1-3.0,V0,V0+3.4,0,3.5,mat='trim')  # one-storey west wing, paler siding
    s.roof_hip(U0+3.0,U1-3.0,V0,V0+3.4,3.5,5.1,1.5,over=0.35)
    s.box(U0+1.5,U1-1.3,V1-2.2,V1+0.1,0,0.42,mat='trim')
    Fm=((U0+1.6,V1-2.2),(U1-1.4,V1-2.2))
    s.win(Fm,0.5,1.35,0.42,2.8,'door')
    for t in (0.15,0.85):
        s.win(Fm,t,1.4,0.95,2.9)
    for t in (0.17,0.83):  # paired upper, clear of central gable projection
        s.win(Fm,t,1.2,4.05,6.25)
    for seg in (((U0+1.6,V1-2.2),(U0+1.6,V0+3.4)),((U1-1.4,V0+3.4),(U1-1.4,V1-2.2))):
        for t in (0.25,0.55):
            s.win(seg,t,1.0,1.0,2.85); s.win(seg,t,1.0,4.05,6.2)
    s.win(((U0+3.0,V0),(U1-3.0,V0)),0.5,1.1,0.35,2.6,'door')
    s.win(((U0+3.0,V0),(U1-3.0,V0)),0.18,0.95,1.0,2.8); s.win(((U0+3.0,V0),(U1-3.0,V0)),0.82,0.95,1.0,2.8)
    cu=(U0+U1)/2
    # central gable through eave line with large drop-arch opening, trim surround, pendant drop
    s.walls(cu-2.0,cu+2.0,V1-4.8,V1-1.05,EAVE-1.3,EAVE+0.65)
    s.roof_gable(cu-2.0,cu+2.0,V1-4.8,V1-1.05,EAVE+0.65,TOTAL+0.35,axis='v',over=0.38)
    Gf=((cu-2.0,V1-1.05),(cu+2.0,V1-1.05))
    s.win(Gf,0.5,1.7,5.95,8.6,'arch')
    s.box(cu-1.05,cu-0.82,V1-1.12,V1-0.9,5.8,8.35,mat='trim')
    s.box(cu+0.82,cu+1.05,V1-1.12,V1-0.9,5.8,8.35,mat='trim')
    s.box(cu-0.14,cu+0.14,V1-1.15,V1-0.88,6.55,7.35,mat='trim')  # drop pendant in arch
    s.cone(cu,V1-1.0,0.24,6.15,6.6,mat='trim',seg=8)
    for u in (U0+2.0,cu-1.8,cu+1.8,U1-1.8):
        s.column(u,V1-0.3,0.42,3.4,0.15)
        s.box(u-0.26,u+0.26,V1-0.56,V1-0.04,3.15,3.42,mat='trim')
    s.box(U0+1.4,U1-1.2,V1-2.4,V1+0.15,3.4,3.68,mat='roof')
    s.rail(((U0+1.8,V1-0.15),(U1-1.6,V1-0.15)),0.42,1.25,n=11)
    # south bay: full-height projecting bay with hipped cap (u-high side)
    s.box(U1-1.5,U1-0.35,V0+6.6,V0+10.6,0.42,6.55,mat='wall')
    s.roof_hip(U1-1.65,U1-0.2,V0+6.45,V0+10.75,6.55,7.6,0.9,over=0.15)
    Bf=((U1-0.35,V0+10.6),(U1-0.35,V0+6.6))
    s.win(Bf,0.5,1.9,1.0,2.95); s.win(Bf,0.5,1.9,4.05,6.2)
    # north carport: open slab on four posts against north wall (u-low)
    s.box(U0-0.15,U0+1.75,V0+4.8,V1-2.4,3.15,3.42,mat='roof')
    for v in (V0+5.3,(V0+V1)/2+1.5,V1-2.9):
        s.column(U0+0.2,v,0,3.15,0.13)
    s.steps(((U0,V1),(U1,V1)),0.5,w=2.3,top=0.42,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.8m/total 9.6m from nomination stories/form + photo proportion; Overture height not used as eave.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
