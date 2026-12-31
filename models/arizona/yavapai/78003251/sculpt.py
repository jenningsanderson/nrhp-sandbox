#!/usr/bin/env python3
"""Sacred Heart Catholic Church and Rectory (78003251), 208 N. Marina, Prescott, Arizona.
Evidence read/viewed: NPS nomination inventory Text PDF (physical description) + Photos PDF viewed in cache-az5-1. 1894-96 Gothic Revival brick church, symmetrical about east-west axis, pointed arches, decorative brickwork, rough-cut stone with brick ornament, original 115ft steeple destroyed by lightning 1930 (not modelled), stained glass removed late 1960s. Rectory north, adjoining by enclosed walkway, symmetrical two-story masonry (1915). Photo viewed from SE: flat-topped tower, steep nave, rectory with porch.
MATCH: Chosen 421988c9 (score 24.7, dist 15.3m, area 359.0m2, 23.3m E-W x 15.9m N-S, west side N Marina = even 208). East candidate e8dd4159 1020m2 rejected wrong side. Footprint treated as merged church+rectory complex; both modelled, identity_held. Anchor = footprint ring vertex-mean (-112.46758650,34.54401975), never NRHP point [-112.46729501399994, 34.543968636000045].
Frame: u along front facade (W=15.93m), v depth (D=23.31m), front facade at +v, ANG=-90deg. Openings placed on modelled walls (porch/main-block walls inset from footprint bbox where noted), porches attached to those walls.
No procedural generator; explicit dimensions/features from evidence above. Unseen elevations follow documented rhythm; inference flagged in README."""
import math, sys
from pathlib import Path
REF="78003251"; NAME="Sacred Heart Catholic Church and Rectory"; GERS="421988c9-9d65-4309-86e2-f4ca46c0d428"
ANG=-90; EAVE=7.5; TOTAL=12.05; W=15.929; D=23.308
U0=-7.964; U1=7.964; V0=-11.654; V1=11.654
WALL=[0.52, 0.3, 0.24, 1]; ROOF=[0.34, 0.31, 0.29, 1]; ACCENT=[0.72, 0.66, 0.57, 1]; TEXTURE="brick"
ANCHOR=(-112.46758650,34.54401975)
FOOTPRINTS=[
 {'gersId': '421988c9-9d65-4309-86e2-f4ca46c0d428', 'version': 1, 'outline': [[-112.4677136, 34.543951], [-112.4674621, 34.5439477], [-112.4674594, 34.5440885], [-112.4677109, 34.5440918], [-112.4677136, 34.543951]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000003ef90505ef1d5cc031d0b52fa0454140a6e727e6ea1d5cc0011e0714a04541404ccdd4daea1d5cc09ad024b1a4454140e5deb2f9ee1d5cc0c982d3cca44541403ef90505ef1d5cc031d0b52fa0454140",-112.46758650,34.54401975)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 5 fix: tower in brick (wall) with only thin stone trim; rectory + enclosed walkway
    # legible as separate masses. Front east=+v, u=south; steeple destroyed 1930, not modelled.
    s.walls(U0+5.6,U1,V0,V1-4.6,0,EAVE)
    s.roof_gable(U0+5.6,U1,V0,V1-4.6,EAVE,12.0,axis='v',over=0.55)
    s.walls(U0+6.1,U1-0.5,V1-4.6,V1,0,11.6,mat='wall')  # brick tower, flat top
    s.box(U0+5.9,U1-0.3,V1-4.8,V1+0.22,11.6,12.05,mat='roof')
    s.walls(U0,U0+5.6,V0+4.0,V1-1.2,0,6.4,mat='trim')  # rectory, paler masonry, distinct
    s.roof_hip(U0,U0+5.6,V0+4.0,V1-1.2,6.4,8.9,2.0,over=0.45)
    s.walls(U0+4.8,U0+6.4,V1-4.6,V1-1.2,0,3.3,mat='trim')  # enclosed walkway link
    s.roof_shed_v(U0+4.7,U0+6.5,V1-4.7,V1-1.1,3.75,3.3,over=0.15)
    s.win(((U0+6.4,V1-1.2),(U0+6.4,V1-4.6)),0.5,0.8,1.0,2.7)
    Ft=((U0+6.1,V1),(U1-0.5,V1))
    s.win(Ft,0.5,1.75,0.35,4.0,'gothic'); s.win(Ft,0.5,1.5,5.1,8.6,'gothic'); s.win(Ft,0.5,1.55,9.15,11.25,'arch')
    for seg in (((U1,V0),(U1,V1-4.6)),((U0+5.6,V1-4.6),(U0+5.6,V0))):
        for t in (0.2,0.45,0.7,0.9):
            s.win(seg,t,1.4,2.25,6.55,'gothic')
    s.win(((U1,V0),(U0+5.6,V0)),0.5,1.5,3.1,6.9,'gothic')
    Fr=((U0,V1-1.2),(U0+5.6,V1-1.2))
    s.win(Fr,0.5,1.25,0.38,2.75,'door')
    for t in (0.16,0.84):
        s.win(Fr,t,1.1,1.0,2.9); s.win(Fr,t,1.05,4.0,6.0)
    s.win(Fr,0.5,1.05,4.0,6.0)
    for seg in (((U0,V1-1.2),(U0,V0+4.0)),((U0+5.6,V0+4.0),(U0+5.6,V1-1.2))):
        for t in (0.3,0.65):
            s.win(seg,t,0.98,1.0,2.85); s.win(seg,t,0.95,4.0,5.95)
    # thin stone trim only: corner strips, string bands, decorative brick banding on tower
    for u in (U0+6.32,U1-0.72):
        s.box(u-0.2,u+0.2,V1-0.22,V1+0.14,0,11.6,mat='accent')
    for h0,h1 in ((4.55,4.85),(8.75,9.05),(11.15,11.6)):
        s.band(U0+6.1,U1-0.5,V1-4.6,V1,h0,h1,mat='accent',off=0.12)
    s.band(U0+5.6,U1,V0,V1-4.6,7.12,7.5,mat='accent',off=0.1)
    s.band(U0,U0+5.6,V0+4.0,V1-1.2,6.05,6.4,mat='accent',off=0.09)
    for u in (U0+0.6,U0+2.8,U0+5.0):
        s.column(u,V1-0.38,0.38,3.3,0.15)
    s.box(U0+0.2,U0+5.4,V1-1.42,V1-0.02,3.3,3.58,mat='roof')
    s.rail(((U0+0.4,V1-0.18),(U0+5.2,V1-0.18)),0.38,1.2,n=9)
    s.steps(Ft,0.5,w=2.9,top=0.45,n=3)
    s.steps(Fr,0.5,w=1.9,top=0.38,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.5m/total 12.05m from nomination stories/form + photo proportion; Overture height not used as eave.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
