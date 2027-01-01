#!/usr/bin/env python3
"""Arlington Methodist Episcopal Church, South (90000572), Pioneer Rd. at Dogwood Dr., Arlington, Georgia.
Evidence: 1908-09 Arlington Methodist Episcopal Church, South: red-brick Romanesque Revival church, two front towers of different sizes (taller includes main entrance into diagonal-axis sanctuary), Akron-plan overflow/Sunday-school rooms adjacent, art-glass windows, round-arched openings with brick arches, heavy compact massing, asymmetrical towers, asphalt roof, brick foundation. Photos 1-2 viewed: smaller tower with pyramidal cap and paired arched openings, taller tower with steep spire, paired arched belfry windows, arched doors on two faces (diagonal entrance), large arched art-glass window and paired upper windows on front gable facade between towers, side gable wing beyond tall tower.
MATCH: Chosen score 36.2 (>=34), dist 3.8 m, area 511.5 m2, margin 20.1 over southern neighbour; 32.3x27.2 m irregular ML outline fits church+Akron rooms. Identity confidence moderate-high; footprint shape noisy, frame rotated -10 deg to front facade, towers at front corners.
Anchor = footprint ring vertex-mean (-84.72735054, 31.43919630), never the NRHP point.
Frame: u at -10 deg from east, v 90 deg CCW from u; explicit dimensions
from nomination/photos. No procedural generator; hand-sculpted for this building."""
import math, sys
from pathlib import Path
REF="90000572"; NAME='Arlington Methodist Episcopal Church, South'; GERS="602d71b7-0f0d-47c3-bfda-cbb80623c351"
ANG=-10; EAVE=8.2; TOTAL=21.0
WALL=[0.5, 0.25, 0.19, 1]; ROOF=[0.22, 0.2, 0.2, 1]; ACCENT=[0.55, 0.72, 0.7, 1]; TEXTURE="brick"
ANCHOR=(-84.72735054,31.43919630)
FOOTPRINTS=[
 {'gersId': '602d71b7-0f0d-47c3-bfda-cbb80623c351', 'version': 4, 'outline': [[-84.7273188, 31.4391351], [-84.7273251, 31.4391606], [-84.7271849, 31.4391859], [-84.7272255, 31.4393502], [-84.727507, 31.4392995], [-84.7274701, 31.4391505], [-84.7273915, 31.4391647], [-84.7273814, 31.4391239], [-84.7273188, 31.4391351]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000900000006f126648c2e55c094066d286b703f40d683937e8c2e55c016b13ed46c703f4048e988328a2e55c0445db57c6e703f404ed4d2dc8a2e55c0b67d344179703f401c2785798f2e55c02fa699ee75703f405814c0de8e2e55c0a585cb2a6c703f40dbf813958d2e55c0c20e08196d703f40ff2db76a8d2e55c05864856c6a703f4006f126648c2e55c094066d286b703f40",-84.72735054,31.43919630)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-13,13,-2,16,0,8.2)
    # Stage 5 fix: steeper front gable, narrower/taller towers, steep tall spire
    # vs shallower pyramidal cap on smaller tower (judge: squat/wide, shallow caps)
    s.roof_gable(-8,8,-2,16,8.2,13.6,axis='v',over=0.35)  # sanctuary, front gable
    s.roof_hip(-13,-8,-2,16,8.2,10.0,4.0,over=0.3)
    s.roof_hip(8,13,-2,16,8.2,10.0,4.0,over=0.3)
    s.walls(-14,-8.5,-5.5,1,0,11.4); s.pyramid(-11.25,-2.25,2.9,3.4,11.4,15.2)  # smaller tower, pyramidal cap
    s.walls(8.5,14.3,-6,1.2,0,15.8); s.pyramid(11.4,-2.4,2.9,3.6,15.8,21.0)  # taller tower, steep spire
    # Stage 2: openings/features
    F=((8,-2),(-8,-2))
    s.win(F,0.5,3.8,1.8,7.2,'arch')  # large art-glass window, emphasised
    for t in (0.32,0.68): s.win(F,t,1.5,7.6,10.0,'arch')
    s.win(F,0.5,1.4,10.4,12.2,'arch')
    for u in (-2.15,2.15): s.box(u-0.14,u+0.14,-2.14,-2.0,1.6,7.4,mat='wall')  # arch surround piers
    # smaller tower: door + paired arched openings
    s.win(((-8.5,-5.5),(-14,-5.5)),0.5,1.4,0.2,3.2,'arch')
    for t in (0.35,0.65): s.win(((-8.5,-5.5),(-14,-5.5)),t,0.85,8.2,10.6,'arch')
    # taller tower: diagonal entrance doors on two faces, paired belfry windows
    s.win(((14.3,-6),(8.5,-6)),0.5,1.5,0.2,3.4,'arch')
    s.win(((14.3,1.2),(14.3,-6)),0.5,1.5,0.2,3.4,'arch')
    for t in (0.35,0.65):
        s.win(((14.3,-6),(8.5,-6)),t,0.9,12.4,15.1,'arch')
        s.win(((14.3,-6),(8.5,-6)),t,0.9,7.2,9.8,'arch')
        s.win(((14.3,1.2),(14.3,-6)),t,0.9,12.4,15.1,'arch')
    for seg in (((-13,-2),(-13,16)),((13,16),(13,-2))):
        for t in (0.25,0.5,0.75): s.win(seg,t,1.5,2.4,6.2,'arch')
    Bk=((-13,16),(13,16))
    for t in (0.25,0.5,0.75): s.win(Bk,t,1.4,2.4,5.8,'arch')
    # Stage 3: materials/refinement
    s.band(-13,13,-2,16,7.85,8.2,mat='wall',off=0.09)
    s.band(8.5,14.3,-6,1.2,15.35,15.8,mat='wall',off=0.1)
    s.band(-14,-8.5,-5.5,1,11.0,11.4,mat='wall',off=0.1)
    s.column(11.4,-2.4,21.0,21.9,0.07,mat='trim'); s.column(-11.25,-2.25,15.2,16.0,0.06,mat='trim')
    s.steps(((14.3,-6),(8.5,-6)),0.5,w=2.6,top=0.55,n=3)
    s.steps(((-8.5,-5.5),(-14,-5.5)),0.5,w=2.4,top=0.55,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 8.2 m / tall-tower spire total 21.0 m from photo proportion (stage-5 steep spire, tower ~2.6x eave); Overture height 5.07 m not used.',photo_credit="NRHP nomination Text/Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
