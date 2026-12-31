#!/usr/bin/env python3
"""Flake, James M., House (71000113), Stinson and Hunt Sts., Snowflake.
Evidence: Two-story red-brick house, square plan, east front, two-story porch framing entry with square wood columns, second-story landing + room-size dormer with hipped-gable roof, mansard main roof with dormers, tall wood cresting, wide frieze, elaborate/sawtooth brickwork, round-arched openings, 1/1 windows. Photo south facade viewed.
MATCH: score37.3 dist2.7m area249.8, margin 6.4; footprint notched/merged (porch+additions), height6.6 supports 2-story+mansard. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 15.5m at 0deg, v depth 17.3m. No procedural generator; explicit dimensions from evidence."""
import math, sys
from pathlib import Path
REF="71000113"; NAME="Flake, James M., House"; GERS="568018fa-3ece-40e0-b1ab-acda8fe5ba88"
ANG=0; EAVE=7.0; TOTAL=10.2; W=15.5; D=17.3
WALL=[0.58, 0.32, 0.26, 1]; ROOF=[0.38, 0.34, 0.32, 1]; ACCENT=[0.92, 0.9, 0.85, 1]; TEXTURE="brick"
ANCHOR=(-110.07583162,34.5108388)
FOOTPRINTS=[{'gersId': '568018fa-3ece-40e0-b1ab-acda8fe5ba88', 'version': 2, 'outline': [[-110.0759304, 34.5107452], [-110.0757645, 34.5107427], [-110.0757615, 34.5108735], [-110.0758035, 34.5108741], [-110.0758029, 34.5108977], [-110.0759269, 34.5108996], [-110.0759304, 34.5107452]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000070000006c312e0bdc845bc0644b451960414140a96c5853d9845bc0db954c0460414140f032c346d9845bc05072874d64414140085becf6d9845bc0cdef8f5264414140491c68f4d9845bc0028d881865414140bf1880fcdb845bc00ec57828654141406c312e0bdc845bc0644b451960414140",-110.07583162,34.5108388)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 5 fix: square-plan main block as a subset of the merged footprint,
    # two-tier mansard, picket cresting instead of a solid slab, openings on
    # the modelled walls (east wall was on the bbox frame).
    s.walls(-5.5,4.5,-5.0,5.0,0,EAVE)
    s.roof_hip(-5.5,4.5,-5.0,5.0,EAVE,9.3,1.7,over=0.4)     # steep mansard tier
    s.roof_hip(-3.8,2.8,-3.3,3.3,9.3,TOTAL,1.9,over=0.15)   # upper mansard tier
    east=((4.5,5.0),(4.5,-5.0)); north=((-5.5,5.0),(4.5,5.0))
    south=((4.5,-5.0),(-5.5,-5.0)); west=((-5.5,-5.0),(-5.5,5.0))
    for t in (0.18,0.82):
        s.win(east,t,0.95,1.0,3.0,'arch'); s.win(east,t,0.95,4.2,6.2,'arch')
    for seg in (north,south,west):
        for t in (0.25,0.5,0.75):
            s.win(seg,t,0.95,1.0,3.0,'arch'); s.win(seg,t,0.95,4.2,6.2,'arch')
    s.win(east,0.5,1.3,0.2,3.0,'door')
    # two-story east porch: decks, square columns, landing rail
    s.box(4.5,7.0,-4.2,4.2,3.4,3.65,mat='trim')
    s.box(4.5,7.0,-4.2,4.2,6.8,7.05,mat='trim')
    s.box(4.5,7.0,-4.2,4.2,0,0.3,mat='trim')
    for v in (-4.0,-1.4,1.4,4.0): s.column(6.8,v,0.3,6.8,0.18)
    s.rail(((6.85,-4.2),(6.85,4.2)),3.65,4.5,n=11)
    # room-size dormer over the porch
    s.walls(4.3,6.9,-2.2,2.2,7.05,9.0)
    s.roof_hip(4.3,6.9,-2.2,2.2,9.0,10.3,1.0,over=0.25)
    s.win(((6.9,2.2),(6.9,-2.2)),0.5,1.0,7.5,8.7,'arch')
    s.dormer(-1.0,3.9,'N',7.3,w=1.1,h=1.4,depth=1.3)
    s.dormer(-1.0,-3.9,'S',7.3,w=1.1,h=1.4,depth=1.3)
    s.band(-5.5,4.5,-5.0,5.0,6.65,7.0,mat='trim',off=0.09)  # wide frieze
    # tall wood cresting: pickets around the upper roof flat
    for i in range(9):
        u=-2.2+0.42*i
        s.box(u-0.04,u+0.04,-1.65,-1.57,10.05,10.6,mat='trim')
        s.box(u-0.04,u+0.04,1.57,1.65,10.05,10.6,mat='trim')
    for i in range(8):
        v=-1.45+0.42*i
        s.box(-2.28,-2.2,v-0.04,v+0.04,10.05,10.6,mat='trim')
        s.box(1.2,1.28,v-0.04,v+0.04,10.05,10.6,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.0m/total 10.2m from nomination form, photo proportion and footprint scale; Overture height not used as eave.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
