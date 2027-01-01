#!/usr/bin/env python3
""" Wayne County Courthouse (80001261), Courthouse Sq., Jesup.
Evidence: Romanesque cross-plan two-story brick courthouse, tall pyramidally capped clock tower with open belfry over entrance, hooded clocks facing four directions, projecting corner pavilions, hipped roof sections with intersecting gables, stoop with recessed round-arch doorway, segmental-arch first-floor and round-arch second-floor windows with stone keystones, stone water table, metal cornice. Photos PDF not digitized; text-only.
MATCH: score 130.0 point-in-footprint, name-sim 1.00, dist 0, area 600.4 m2, margin 107.8; 30.4x19.8 m rectangle. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at -44deg from east (footprint axes), dimensions in metres from outline.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="80001261"; NAME='Wayne County Courthouse'; GERS="7fc51e25-7d23-4ebd-a697-01ae6f7fad9c"
ANG=-44; EAVE=8.5; TOTAL=20.0
WALL=[0.58, 0.33, 0.26, 1]; ROOF=[0.3, 0.31, 0.34, 1]; ACCENT=[0.85, 0.82, 0.75, 1]; TEXTURE="brick"
ANCHOR=(-81.87996340,31.60414360)
FOOTPRINTS=[
 {'gersId': '7fc51e25-7d23-4ebd-a697-01ae6f7fad9c', 'version': 1, 'outline': [[-81.8800054, 31.6043029], [-81.8801515, 31.604175], [-81.8799214, 31.6039843], [-81.8797753, 31.6041122], [-81.8800054, 31.6043029]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000006b532b02527854c0c2604898b39a3f409f01f566547854c0910f7a36ab9a3f403c03d9a1507854c026cc0fb79e9a3f4008550f3d4e7854c0571dde18a79a3f406b532b02527854c0c2604898b39a3f40",-81.87996340,31.60414360)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-15.2,15.2,-9.9,9.9,0,EAVE)
    s.roof_hip(-15.2,15.2,-9.9,9.9,EAVE,11.5,6.0)
    for (u0,u1,v0,v1) in ((-15.2,-9.5,4.5,10.6),(9.5,15.2,4.5,10.6),(-15.2,-9.5,-10.6,-4.5),(9.5,15.2,-10.6,-4.5)):
        s.walls(u0,u1,v0,v1,0,EAVE); s.roof_gable(u0,u1,v0,v1,EAVE,11.0,axis='v',over=0.28)
    s.walls(-3.4,3.4,6.0,11.6,0,13.1)  # stage-5: broader clock tower over entrance, not spindly shaft
    for (cu,cv) in ((-3.1,6.3),(3.1,6.3),(-3.1,11.3),(3.1,11.3)): s.box(cu-0.45,cu+0.45,cv-0.45,cv+0.45,13.1,16.1,mat='wall')  # open-belfry corner piers
    s.box(-3.65,3.65,5.75,11.85,16.1,16.45,mat='trim')  # belfry cornice
    s.pyramid(0,8.8,3.3,2.75,16.45,TOTAL)  # pyramidal cap
    # Stage 2: openings/features
    F=((-15.2,9.9),(15.2,9.9)); Bk=((15.2,-9.9),(-15.2,-9.9))
    for t in (0.08,0.18,0.28,0.72,0.82,0.92):
        s.win(F,t,1.2,1.3,3.7); s.win(F,t,1.2,5.1,7.5,'arch')  # segmental 1st / round+keystone 2nd
        s.win(Bk,t,1.2,1.3,3.7); s.win(Bk,t,1.2,5.1,7.5,'arch')
    s.win(((-3.4,11.6),(3.4,11.6)),0.5,2.8,0.1,4.6,'arch')  # recessed round-arch doorway
    s.win(((-3.4,11.6),(3.4,11.6)),0.5,1.5,5.4,7.8,'arch')
    for seg in (((-15.2,9.9),(-15.2,-9.9)),((15.2,-9.9),(15.2,9.9))):
        for t in (0.22,0.5,0.78): s.win(seg,t,1.15,1.3,3.7); s.win(seg,t,1.15,5.1,7.5,'arch')
    for seg in (((-3.4,11.6),(3.4,11.6)),((3.4,11.6),(3.4,6.0)),((3.4,6.0),(-3.4,6.0)),((-3.4,6.0),(-3.4,11.6))):
        s.win(seg,0.5,2.2,13.35,15.9,'arch')  # open belfry arches, all four faces
    # Stage 3: materials/refinement
    s.band(-15.2,15.2,-9.9,9.9,0.55,0.95,mat='trim',off=0.07)  # stone water table
    s.band(-15.2,15.2,-9.9,9.9,8.15,8.5,mat='trim',off=0.09)  # metal cornice
    for seg in (((-3.4,11.6),(3.4,11.6)),((3.4,11.6),(3.4,6.0)),((3.4,6.0),(-3.4,6.0)),((-3.4,6.0),(-3.4,11.6))):
        s.win(seg,0.5,1.7,11.15,12.85,'disc')  # hooded clocks facing four directions
    s.box(-3.6,3.6,5.8,11.8,12.9,13.1,mat='trim')  # clock hood band below belfry
    s.steps(((-3.4,11.6),(3.4,11.6)),0.5,w=4.0,top=0.55,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 8.5m/roof 11.5m/tower 20m from two-story + tall tower description; no Overture height.',photo_credit="NRHP nomination Text/Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
