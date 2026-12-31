#!/usr/bin/env python3
"""First Universalist Church (79000204), Main St., Kingston.
Evidence read/viewed: NPS nomination Section 7 text + Photos PDF (cache-rockingham-6).
Stick Style clapboard church facing west; rectangular nave, high pitched roof, two triangular dormers each side, 4 north / 5 south rectangular stencilled windows, NW-corner 4-level steeple (double windows, quatrefoil, double louvered belfry openings, clock faces, tapering spire), central double doors, raised porch across front under bracketed sloped roof, triple balcony windows, semicircular gable facing, chancel inset both sides with lower roof and round east window, brick foundation.
MATCH: Chosen d4bc45b6 score32.6 dist7.4m area281m2, nearest by margin; footprint notch/tower projection at NW and 19.2x13.7m nave converge with Main St church form. Below 34 threshold: assumptive, identity_held. Rejected e5c35925 (19.9m, 136m2 house-size east) and 0c4279cc (26.2m south building).
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at -4deg from east.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="79000204"; NAME="First Universalist Church"; GERS="d4bc45b6-351d-45ef-a2de-dcc465169b41"
ANG=-4; EAVE=5.5; TOTAL=17.5
WALL=[0.94, 0.93, 0.9, 1]; ROOF=[0.25, 0.25, 0.27, 1]; ACCENT=[0.35, 0.38, 0.4, 1]; TEXTURE="clapboard"
ANCHOR=(-71.0540700,42.9335279)
FOOTPRINTS=[{'gersId': 'd4bc45b6-351d-45ef-a2de-dcc465169b41', 'version': 4, 'outline': [[-71.0538998, 42.9334502], [-71.0538876, 42.9335733], [-71.0541838, 42.9335889], [-71.0541879, 42.9335479], [-71.0541265, 42.9335446], [-71.0541346, 42.9334626], [-71.0538998, 42.9334502]]}]
UVPTS=[(14.44, -7.6), (14.48, 6.04), (-9.72, 6.08), (-9.74, 1.53), (-4.72, 1.52), (-4.75, -7.57)]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000b390251873c351c0ebb8d04b7b7745403ceaf9e472c351c09bf573547f774540463e54bf77c351c04db450d77f774540b19586d077c351c0efdf617f7e77454034d6fece76c351c0bf2db3637e7745404025f8f076c351c00285d5b37b774540b390251873c351c0ebb8d04b7b774540",-71.0540700,42.9335279)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 3: materials/refinement (bands, chimneys, porches, steps).
    s.walls(-4.7,11.5,-7.6,6.1,0,5.5)
    s.roof_gable(-4.7,11.5,-7.6,6.1,5.5,10.5,axis='u',over=0.45)
    s.walls(11.5,14.5,-4.5,3.0,0,4.2)  # inset chancel, lower roof
    s.roof_gable(11.5,14.5,-4.5,3.0,4.2,7.4,axis='u',over=0.35)
    s.walls(-9.7,-4.7,1.5,6.1,0,11.0)  # NW steeple tower
    s.walls(-9.4,-5.0,1.8,5.8,11.0,13.4)  # clock stage
    s.pyramid(-7.2,3.8,2.7,2.5,13.4,17.5)
    s.box(-9.5,-4.7,-7.4,1.3,0,0.7,mat='accent')  # raised porch deck
    s.roof_shed_u(-9.6,-4.7,-7.5,1.4,3.1,4.1,over=0.2)  # porch roof
    for v in (-6.8,-3.6,-0.4,0.9): s.column(-9.2,v,0.7,3.15,0.09)
    for t in (0.12,0.3,0.48,0.66,0.84): s.win(((-4.7,-7.6),(11.5,-7.6)),t,1.0,1.9,4.7)
    for t in (0.16,0.38,0.6,0.82): s.win(((11.5,6.1),(-4.7,6.1)),t,1.0,1.9,4.7)
    s.win(((-4.7,1.5),(-4.7,-7.6)),0.5,1.7,0.7,3.4,'door')
    for t in (0.36,0.5,0.64): s.win(((-4.7,1.5),(-4.7,-7.6)),t,0.85,4.3,5.9 if t==0.5 else 5.5)
    s.win(((-9.7,6.1),(-9.7,1.5)),0.5,1.5,1.6,4.2)  # tower double, west
    s.win(((-4.7,6.1),(-9.7,6.1)),0.5,1.5,1.6,4.2)  # tower double, north
    s.win(((-9.7,6.1),(-9.7,1.5)),0.5,0.7,5.6,6.4,'disc')  # quatrefoil
    s.win(((-4.7,6.1),(-9.7,6.1)),0.5,0.7,5.6,6.4,'disc')
    for seg in (((-9.7,6.1),(-9.7,1.5)),((-4.7,6.1),(-9.7,6.1)),((-4.7,1.5),(-4.7,6.1)),((-9.7,1.5),(-4.7,1.5))):
        for t in (0.32,0.68): s.win(seg,t,0.75,8.2,10.6,'arch')
    for seg in (((-9.4,5.8),(-9.4,1.8)),((-5.0,5.8),(-9.4,5.8)),((-5.0,1.8),(-5.0,5.8)),((-9.4,1.8),(-5.0,1.8))):
        s.win(seg,0.5,1.1,11.7,12.9,'disc')  # clock faces
    s.win(((14.5,3.0),(14.5,-4.5)),0.5,1.6,2.2,4.6,'disc')  # round chancel window
    s.win(((11.5,-7.6),(11.5,-4.5)),0.5,1.0,0.7,2.9,'door')  # minister's-room door, south
    s.band(-4.7,11.5,-7.6,6.1,0,0.8,mat='accent',off=0.07)  # brick foundation
    s.band(-4.7,11.5,-7.6,6.1,5.15,5.5,mat='trim',off=0.12)
    s.brackets(((-4.7,-8.0),(11.5,-8.0)),5.45,n=18); s.brackets(((11.5,6.5),(-4.7,6.5)),5.45,n=18)
    for u in (0.5,7.0):
        s.dormer(u,-6.9,'S',6.1,w=1.3,h=1.5,depth=1.6)
        s.dormer(u,5.4,'N',6.1,w=1.3,h=1.5,depth=1.6)
    for u in (-4.55,0.0,4.5,9.0,11.35):  # Stick-style overlay boards, south
        s.box(u-0.09,u+0.09,-7.72,-7.58,0.8,5.15,mat='trim')
    s.steps(((-4.7,1.5),(-4.7,-7.6)),0.5,w=2.4,top=0.7,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.5m/total 17.5m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
