#!/usr/bin/env python3
"""Hotel DeFair (76001132), NE 2 and Main St., Hyannis.
Evidence: 1898 Hotel DeFair/Hyannis Hotel, 2.5-story frame, French Second Empire mansard roof, Greek Revival corner pilasters/window frames; originally walkout balcony above full frontal (east) porch with molded columns/spindle railing (1912 photo); 1929 remodel enclosed front porch, stuccoed whole building, west addition. 1976 photo: stucco walls, enclosed east porch arcade with arched openings, mansard dormers along south, projecting HOTEL/LOUNGE/CAFE sign at SE corner, long block extending west. Modelled as 1929/1976 stucco form.
MATCH: Chosen score 34.9, dist 5.1 m, OSM name 'Hyannis Hotel', floors 3, area 272.3 m2, 34.0x8.0 m long block with east front. Margin 7.5 over 459.4 m2 neighbour; name+form convergence.
Frame: u east / v north (footprint axes, ANG=0), bbox 34.0x8.0 m. Anchor = footprint ring vertex-mean, never NRHP point.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="76001132"; NAME="Hotel DeFair"; GERS="24d86e4b-06fc-4cfe-9e02-a95dafbe315e"
ANG=0.0; EAVE=7.4; TOTAL=10.6; W=33.98; D=7.99
WALL=[0.86, 0.8, 0.7, 1]; ROOF=[0.3, 0.28, 0.27, 1]; ACCENT=[0.45, 0.3, 0.22, 1]; TEXTURE="stucco"
ANCHOR=(-101.76212890,42.00086635)
FOOTPRINTS=[
 {'gersId': '24d86e4b-06fc-4cfe-9e02-a95dafbe315e', 'version': 3, 'outline': [[-101.7619236, 42.0008302], [-101.7619235, 42.0009022], [-101.7623342, 42.0009025], [-101.7623343, 42.0008305], [-101.7619236, 42.0008302]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000003d03345bc37059c0b1ec38341b00454072a3c85ac37059c04abf33901d004540d4676215ca7059c009feb7921d0045409fc7cd15ca7059c06f2bbd361b0045403d03345bc37059c0b1ec38341b004540",-101.76212890,42.00086635)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(2.0,15.0,-4.0,4.0,0,EAVE)  # main east block
    s.roof_hip(2.0,15.0,-4.0,4.0,EAVE,TOTAL,5.5,over=0.35)  # steep mansard approx
    s.walls(-17.0,2.0,-4.0,4.0,0,6.7)  # 1929 west addition, lower
    s.roof_hip(-17.0,2.0,-4.0,4.0,6.7,9.5,7.0,over=0.35)
    s.walls(15.0,17.0,-4.0,4.0,0,3.6)  # enclosed east front porch
    s.box(14.9,17.25,-4.25,4.25,3.6,3.9,mat='roof')
    # Stage 2: openings/features
    F=((17.0,-4.0),(17.0,4.0))
    for t in (0.18,0.5,0.82): s.win(F,t,1.45,0.35,3.15,'arch')  # porch arcade
    s.win(((15.0,-4.0),(15.0,4.0)),0.5,1.6,4.3,6.8)
    S=((-17.0,-4.0),(15.0,-4.0)); N=((15.0,4.0),(-17.0,4.0))
    for seg in (S,N):
        for t in (0.07,0.19,0.31,0.43,0.55,0.67,0.79,0.91):
            s.win(seg,t,0.95,0.95,3.0); s.win(seg,t,0.95,4.25,6.55)
    Bk=((-17.0,4.0),(-17.0,-4.0))
    for t in (0.3,0.7): s.win(Bk,t,0.95,4.0,6.2)
    # Stage 3: materials/refinement
    for u in (5.0,8.5,12.0): s.dormer(u,-3.15,'S',7.75,w=1.05,h=1.45,depth=1.25)  # mansard dormers south
    for u in (-13.0,-8.0,-3.0): s.dormer(u,-3.15,'S',7.0,w=1.0,h=1.3,depth=1.2)
    for u in (6.5,11.0): s.dormer(u,3.15,'N',7.75,w=1.05,h=1.45,depth=1.25)
    s.dormer(14.2,0,'E',7.75,w=1.05,h=1.45,depth=1.25)
    s.band(2.0,15.0,-4.0,4.0,7.05,7.4,mat='trim',off=0.09)  # eave cornice
    for u,v in ((15.0,-4.0),(15.0,4.0),(2.0,-4.0)): s.box(u-0.18,u+0.18,v-0.18,v+0.18,0,EAVE,mat='trim')  # corner pilasters
    s.box(15.7,16.0,-4.95,-4.55,4.1,6.3,mat='accent')  # projecting HOTEL sign slab, lettering not modelled
    s.chimney(10.0,0,9.6,11.2,0.7)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.4m/total 10.6m from nomination form, stories and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
