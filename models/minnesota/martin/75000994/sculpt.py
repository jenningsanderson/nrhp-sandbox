#!/usr/bin/env python3
"""Wohlheter, George, House (75000994), 320 Woodland Ave., Fairmont.
Evidence: 1899 Wohlheter Mansion: imposing three-story frame residence on high stone foundation, Queen Anne/Neoclassical transition; two-story portico with four Corinthian columns reached by seven steps, Palladian tripartite entrance echoed above by portal to balustraded balcony on carved brackets, massive three-story corner tower adjacent to portico, multigabled roof, soaring fluted chimneys, pedimented lower windows, curved second-level windows, plain upper windows with wide views, garland/swag cornice. Section 7 read; Photos PDF viewed (front perspective with round tower).
MATCH: Assumptive match: nearest footprint 9.4 m east of NRHP point on Woodland Ave, score 30.6, area 92.9 m2, margin 16.6 over next; 11.2x8.2 m outline is small for the mansion (porch/tower may be under-captured), identity_held flagged.
Frame: u width 11.4 m at 90 deg, v depth 8.4 m, front facade at +v; bounds U0..U1/V0..V1 are projected footprint extents about the anchor.
Anchor = footprint ring vertex-mean, never NRHP point. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="75000994"; NAME="Wohlheter, George, House"; GERS="ef009cf5-8838-4533-a534-5e95f0b7ec6e"
ANG=90; EAVE=9.4; TOTAL=12.6
U0=-5.7; U1=5.7; V0=-4.2; V1=4.2; CU=(U0+U1)/2; CV=(V0+V1)/2
WALL=[0.88, 0.84, 0.76, 1]; ROOF=[0.3, 0.29, 0.28, 1]; ACCENT=[0.5, 0.34, 0.28, 1]; TEXTURE="wood"
ANCHOR=(-94.4693713, 43.64649492)
FOOTPRINTS=[
 {'gersId': 'ef009cf5-8838-4533-a534-5e95f0b7ec6e', 'version': 4, 'outline': [[-94.4693188, 43.6464449], [-94.4693219, 43.6465466], [-94.4694238, 43.6465449], [-94.4694207, 43.6464433], [-94.4693188, 43.6464449]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000007859b851099e57c03f15dcb4bed24540fbf2b85e099e57c0852bfb09c2d24540b33d1f0a0b9e57c0a372b8fbc1d2454030a41efd0a9e57c0f21b70a7bed245407859b851099e57c03f15dcb4bed24540",-94.4693713,43.64649492)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_hip(U0,U1,V0,V1,EAVE,11.6,2.6,over=0.35)
    s.cyl(U0+2.1,V1-0.9,2.15,0,10.4,mat='wall',seg=14)  # three-story corner tower
    s.cone(U0+2.1,V1-0.9,2.55,10.4,TOTAL,mat='roof',seg=14)
 
    # Stage 2: openings/features
    s.win(F,0.58,1.4,1.1,3.9,'door')
    for t in (0.58,):
        s.win(F,t,1.2,4.6,7.2,'door')
    for t in (0.3,0.84):
        s.win(F,t,1.0,1.6,4.0); s.win(F,t,1.0,4.8,7.4); s.win(F,t,0.9,7.9,9.1)
    for seg in (Lf,Rt):
        for t in (0.3,0.65):
            s.win(seg,t,0.95,1.6,4.0); s.win(seg,t,0.95,4.8,7.4); s.win(seg,t,0.85,7.9,9.1)
    for t in (0.35,0.65):
        s.win(Bk,t,0.95,1.8,4.0); s.win(Bk,t,0.95,4.9,7.3)
 
    # Stage 3: materials/refinement
    s.box(CU-0.6,CU+3.4,V1,V1+2.2,0.95,1.2,mat='trim')  # portico deck over high foundation
    for u in (CU-0.2,CU+1.0,CU+2.2,CU+3.2):
        s.column(u,V1+1.95,1.2,7.6,0.16)
    s.box(CU-0.8,CU+3.6,V1-0.1,V1+2.35,7.6,8.15,mat='trim')  # portico entablature
    s.pyramid(CU+1.4,V1+1.1,2.3,1.25,8.15,9.0,mat='roof')
    s.rail(((CU-0.4,V1+2.05),(CU+3.3,V1+2.05)),4.35,5.15,n=11)  # balcony balustrade
    s.steps(F,0.58,w=2.4,top=1.0,n=7)
    s.chimney(U1-1.4,CV-1,10.2,13.0,0.75); s.chimney(CU+1,CV+1.5,10.4,13.2,0.75)
    s.band(U0,U1,V0,V1,0,1.0,mat='accent',off=0.08)  # high stone foundation
 
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 9.4 m / total 12.6 m tower roof from three stories on high foundation and photo proportion.",photo_credit="NRHP nomination Photos PDF / Section 7 (see README evidence note)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
