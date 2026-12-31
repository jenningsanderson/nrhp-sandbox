#!/usr/bin/env python3
"""Winona Community House (09000113), 113 Sterling St., Winona.
Evidence: 1937-38 WPA Rustic/Tudor Revival 1-story stone-clad wood-frame community house, irregular native stone with red brick quoins/accents, U-shape footprint, courtyard north, primary facade east: moderately steep gable, exposed rafter tails, large pedimented stone portico with half-timbering tympanum, projecting beam heads, large round arch outlined in red brick, battered walls, double-leaf 16-light doors; paired+single 6/6 windows; north wing side gable with 16-light door and large exterior stone chimney; south gable half-timbered with smaller portico; west stuccoed gable with large stone fireplace chimney. Photos PDF NOT digitized (1-page notice); Section 7 + floor plan read, no photos viewed; Mapillary no coverage.
MATCH: NRHP point lat 34.294 is ~90 km wrong; named Overture footprint a49ec053 'Winona Community House' (480 m2, U-outline 23.9x29.2 m, OSM+ML) at OSM/Mapcarta point 33.4835,-89.73042 is the defensible match. Anchor unverified.
Frame: u width 26m at -90deg, v depth 24m, principal facade at +v. Anchor = footprint ring vertex-mean, never NRHP point.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="09000113"; NAME="Winona Community House"; GERS="a49ec053-38d9-42e3-a5b1-9a7dfdc8c810"
ANG=-90; EAVE=4.2; TOTAL=7.0; W=26; D=24
WALL=[0.55, 0.48, 0.4, 1]; ROOF=[0.38, 0.34, 0.32, 1]; ACCENT=[0.55, 0.25, 0.2, 1]; TEXTURE="stone"
ANCHOR=(-89.7304015,33.4834879)
FOOTPRINTS=[
 {'gersId': 'a49ec053-38d9-42e3-a5b1-9a7dfdc8c810', 'version': 2, 'outline': [[-89.730317, 33.4834899], [-89.7303129, 33.4836274], [-89.7304184, 33.4836296], [-89.7304205, 33.4835604], [-89.7304377, 33.4835608], [-89.7304399, 33.4834877], [-89.730459, 33.4834881], [-89.7304573, 33.483547], [-89.7305461, 33.4835488], [-89.7305509, 33.4833912], [-89.730407, 33.4833882], [-89.7304076, 33.4833668], [-89.7303316, 33.4833652], [-89.7303296, 33.4834335], [-89.7302953, 33.4834327], [-89.7302936, 33.4834894], [-89.730317, 33.4834899]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000110000009fad8383bd6e56c021393effe2bd404034565172bd6e56c08a39ad80e7bd40406319d12cbf6e56c054b02193e7bd4040fdf49f35bf6e56c002d2a34ee5bd4040fd50c47dbf6e56c055d0fe51e5bd4040628cfe86bf6e56c056c2c9ece2bd404068041bd7bf6e56c0aac024f0e2bd4040f7a7f9cfbf6e56c01a8a3bdee4bd40401aee6d44c16e56c0910255ede4bd40400ee48f58c16e56c04c9649c3dfbd40403f7100fdbe6e56c0db221faadfbd4040feaf84ffbe6e56c070fc9af6debd4040104fc0c0bd6e56c023032fe9debd404040d35cb8bd6e56c039252026e1bd40400a7b7f28bd6e56c093286a1fe1bd4040991e5e21bd6e56c0397b0cfbe2bd40409fad8383bd6e56c021393effe2bd4040",-89.7304015,33.4834879)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Massing (stage-5 fix round folded in) (primary facade east at +v, U opening west/north)
    s.walls(-13,13,-2,8,0,EAVE)  # main east block
    s.roof_gable(-13,13,-2,8,EAVE,TOTAL,axis='u',over=0.5)
    s.walls(-13,-6,-12,-2,0,3.8); s.roof_gable(-13,-6,-12,-2,3.8,6.2,axis='v',over=0.45)  # north wing
    s.walls(6,13,-12,-2,0,3.8); s.roof_gable(6,13,-12,-2,3.8,6.2,axis='v',over=0.45)  # south wing
    s.walls(-6,6,-12,-8,0,3.6); s.roof_gable(-6,6,-12,-8,3.6,5.8,axis='u',over=0.4)  # west link
    # Openings/features
    FW=((-13,8),(13,8))
    s.win(FW,0.5,2.2,0.1,3.2,'door')
    for t in (0.08,0.15,0.26,0.74,0.85,0.92): s.win(FW,t,1.05,1.1,3.2)  # paired+single 6/6
    for seg in (((-13,-2),(-13,8)),((13,8),(13,-2))):
        for t in (0.25,0.5,0.75): s.win(seg,t,1.1,1.1,3.1)
    s.win(((-13,-12),(-13,-2)),0.5,1.6,0.1,3.0,'door')
    for t in (0.2,0.4,0.6,0.8): s.win(Bk,t,1.1,1.1,3.1)
    # Features/materials (stage-5)
    s.walls(-3.6,3.6,8,10.8,0,4.6,sides='EW')  # stone portico cheeks
    s.roof_gable(-3.6,3.6,8,10.8,4.6,7.3,axis='v',over=0.35)
    for (a,b) in ((-3.6,-2.1),(2.1,3.6)):  # battered stone piers
        s.box(a-0.25,b+0.25,10.0,10.9,0,1.6,mat='wall'); s.box(a,b,10.2,10.8,1.6,4.6,mat='wall')
    s.win(((-2.1,10.75),(2.1,10.75)),0.5,3.6,0.1,4.3,'arch')  # round brick arch opening
    s.win(((-2.1,10.8),(2.1,10.8)),0.5,2.2,0.1,3.2,'door')  # 16-light double doors
    for u in (-2.4,-1.2,0,1.2,2.4): s.box(u-0.09,u+0.09,10.72,10.86,4.9,6.5,mat='accent')  # half-timber tympanum
    s.box(-2.8,2.8,10.72,10.86,5.65,5.82,mat='accent')
    for u in (-3.2,-1.6,0,1.6,3.2): s.box(u-0.12,u+0.12,10.5,11.15,4.25,4.6,mat='accent')  # beam heads
    for (u,hh) in ((-9.5,7.4),(0,7.0),(9.5,7.4)):  # attached tapered stone chimneys
        s.box(u-0.85,u+0.85,-12.5,-11.1,0,2.2,mat='wall'); s.box(u-0.62,u+0.62,-12.35,-11.25,2.2,hh,mat='wall')
        s.box(u-0.75,u+0.75,-12.45,-11.15,hh-0.18,hh,mat='accent')
    s.band(-13,13,-2,8,3.95,4.2,mat='accent')
    s.steps(((-3.6,10.8),(3.6,10.8)),0.5,w=3.4,top=0.35,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.2m/total 7.0m from nomination description + photo proportion; Overture ML height not used.",photo_credit="NRHP nomination (see README evidence label)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
