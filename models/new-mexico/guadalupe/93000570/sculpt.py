#!/usr/bin/env python3
"""Grzelachowski, Alexander, House and Store (93000570), SW of jct. of NM 91 and NM 203, Puerto de Luna.
Evidence read/viewed: Territorial one-story long rectangular sandstone house/store, plastered white main (east) facade, low-pitched metal side-gable roof, long portal across entire facade on eight squared posts on sandstone blocks, three doors + four large double-hung windows with pedimented Territorial trim, light-green painted trim, two rooms deep, auxiliary adobe rooms. Photos 1-3 viewed.
MATCH: Nearest 22.0m score 18.0; long thin 20.5x4.4m footprint matches long facade/portal but is too shallow for two-rooms-deep plan (fragment/roof edge, Overture height 0.59m suggests ruin/low walls); larger 375m2 candidate 28.5m rejected as auxiliary/complex. Assumptive, flagged.
Frame: u axis -22.9 deg from east, v 90 deg CCW; coordinates in metres about anchor.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='93000570'; NAME='Grzelachowski, Alexander, House and Store'; GERS='d4287fc9-975d-4337-a5fa-785bea0baf66'
ANG=-22.9; EAVE=3.4; TOTAL=4.9
WALL=[0.9, 0.86, 0.76, 1]; ROOF=[0.55, 0.52, 0.48, 1]; ACCENT=[0.1, 0.3, 0.18, 1]; TEXTURE='stucco'
ANCHOR=(-104.62403955,34.8301616)
FOOTPRINTS=[{"gersId": 'd4287fc9-975d-4337-a5fa-785bea0baf66', "version": 4, "outline": [[-104.6241523, 34.8301796], [-104.6239455, 34.8301075], [-104.6239268, 34.8301436], [-104.6241336, 34.8302157], [-104.6241523, 34.8301796]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000005000000490e7d1cf2275ac037e73b53436a4140213f1bb9ee275ac008556af6406a41404546ac6aee275ac0ea7d3e25426a41406c150ecef1275ac018101082446a4140490e7d1cf2275ac037e73b53436a4140',-104.62403955,34.8301616)
T,_th=uv_transform(ANG)
def S(u0,v0,u1,v1): return ((u0,v0),(u1,v1))
def flat(s,u0,u1,v0,v1,h): s.box(u0,u1,v0,v1,h,h+0.18,mat="roof")
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-10.2,10.2,-2.2,2.2,0,3.4)
    s.roof_gable(-10.2,10.2,-2.2,2.2,3.4,4.5,axis='u',over=.25)
    # Stage 2: openings/features
    for t in (.14,.5,.86): s.win(S(-10.2,2.2,10.2,2.2),t,1.4,.1,2.8,'door')
    for t in (.3,.38,.64,.72): s.win(S(-10.2,2.2,10.2,2.2),t,1.1,1.0,2.9)
    for t in (.2,.5,.8): s.win(S(10.2,-2.2,-10.2,-2.2),t,1.0,1.1,2.8)
    # Stage 3: materials/refinement
    s.box(-10.2,10.2,2.2,4.3,3.05,3.3,mat='roof')
    s.chimney(-7,0,4.2,5.6,.7); s.chimney(7.5,0,4.2,5.6,.7)
    # Stage 5 fix: squared portal posts on sandstone blocks; pedimented Territorial trim; dark-green sash
    for u in (-9.5,-6.8,-4.1,-1.4,1.4,4.1,6.8,9.5):
        s.box(u-.3,u+.3,3.75,4.35,0,0.5,mat='trim'); s.box(u-.11,u+.11,3.94,4.16,0.5,2.82,mat='trim'); s.box(u-.17,u+.17,3.88,4.22,2.82,3.05,mat='accent')
    for t in (.14,.3,.38,.5,.64,.72,.86):
        u=-10.2+20.4*t; s.box(u-.95,u+.95,2.2,2.62,2.92,3.16,mat='trim'); s.pyramid(u,2.41,1.0,0.22,3.16,3.46,mat='trim')
    s.box(-10.2,10.2,2.2,4.35,0,0.28,mat='trim')
    s.band(-10.2,10.2,-2.2,2.2,3.25,3.5,mat='trim',off=.08)
    # Stage 6 fix: two-rooms-deep rear volume + auxiliary rooms (footprint fragment was 4.4m deep)
    s.walls(-10.2,10.2,-6.6,-2.2,0,3.2); s.roof_shed_v(-10.2,10.2,-6.6,-2.2,2.8,3.28,over=.15)
    for t in (.18,.42,.66,.88): s.win(S(10.2,-6.6,-10.2,-6.6),t,1.05,1.1,2.8)
    s.win(S(10.2,-6.6,-10.2,-6.6),.54,1.25,0.1,2.7,'door')
    s.walls(10.2,14.6,-5.4,0.6,0,2.9,mat='trim'); s.roof_shed_u(10.2,14.6,-5.4,0.6,3.35,2.9,over=.2)
    s.win(S(14.6,0.6,14.6,-5.4),.5,1.0,1.1,2.5); s.win(S(10.2,0.6,14.6,0.6),.5,1.1,0.1,2.5,'door')
    s.band(-10.2,10.2,-2.2,2.2,3.25,3.52,mat='trim',off=.12)
 
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 3.4m/total 4.9m from nomination form, photo proportion and Overture height 0.5906354784965515; see README.',photo_credit="NRHP nomination Text/Photos PDF (cache-nm1)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=6,wall_color_from_stage=6))
if __name__=="__main__":
    main()
