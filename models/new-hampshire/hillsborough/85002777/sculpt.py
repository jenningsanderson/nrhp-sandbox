#!/usr/bin/env python3
"""Hoyt Shoe Factory (85002777), 477 Silver and 170 Lincoln Sts., Manchester.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (text+photos). Two identical brick shoe factories facing across Silver St, each original 220x43ft, regularly spaced 18/18 sash arched masonry openings granite sills, flush brick, slightly pitched roofs deep overhang exposed rafters; five-story 70ft projecting central tower on front (south #1 1892, north #2 1895), arched tower bays 9/9/blind, granite beltcourse above fourth story, arcaded corbeling, steep slate hip tower roof shed dormers iron cresting; #1 enlarged north additions incl. NE wing, office annex/machine shop; #2 small additions. Photo 1 (both towers across Silver/Lincoln) viewed.
MATCH: Chosen b0accf56 v2 score38.5 dist1.5 area2807.8 (#1+additions) + 69b386f8 v2 area1122.9 dist24.8 (#2, 68x14.5m + tower). REJECTED 5c9c313f 1294m2 N-S block east 16m (1919/Kimball Carriage side, not in nomination) and ce8536bb east block. Identity: confident complex: Factory#1 north b0accf56 score38.5 dist1.5 enlarged outline + Factory#2 south 69b386f8 (68m block + north tower projection = 220x43ft + tower) across Silver St; both contributing, primary GERS=#1. Anchor = primary footprint ring vertex-mean, never NRHP point.
Frame: u at 0.0deg from east. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="85002777"; NAME='Hoyt Shoe Factory'; GERS="b0accf56-0fb9-405f-bd93-e2cabf2c26d6"
ANG=0.0; EAVE=14.0; TOTAL=21.3; W=77.6; D=92.7; OX=-3.0; OY=-55.4
WALL=[0.56, 0.31, 0.26, 1]; ROOF=[0.4, 0.42, 0.45, 1]; ACCENT=[0.78, 0.75, 0.68, 1]; TEXTURE="brick"
ANCHOR=(-71.451217000,42.977632375)
FOOTPRINTS=[
 {'gersId': 'b0accf56-0fb9-405f-bd93-e2cabf2c26d6', 'version': 2, 'outline': [[-71.4513536, 42.9776548], [-71.4516921, 42.9776553], [-71.4516923, 42.9775766], [-71.4517829, 42.9775767], [-71.4517833, 42.9774415], [-71.4516675, 42.9774413], [-71.4516673, 42.9775229], [-71.4513389, 42.9775224], [-71.4513391, 42.9774777], [-71.451201, 42.9774774], [-71.4512009, 42.977523], [-71.4510425, 42.9775228], [-71.4510425, 42.9775261], [-71.4508967, 42.9775258], [-71.4508968, 42.9775166], [-71.4510275, 42.9775168], [-71.4510277, 42.9774334], [-71.4508307, 42.9774331], [-71.4508305, 42.9775327], [-71.4508546, 42.9775327], [-71.4508528, 42.9782714], [-71.4510256, 42.9782716], [-71.4510271, 42.9776537], [-71.4511369, 42.9776539], [-71.4511367, 42.9777163], [-71.4511883, 42.9777164], [-71.4511876, 42.9780067], [-71.4513526, 42.9780069], [-71.4513536, 42.9776548]]},
 {'gersId': '69b386f8-abcb-4952-9251-7ae441ad853b', 'version': 2, 'outline': [[-71.4513385, 42.9772088], [-71.4516906, 42.9772089], [-71.4516907, 42.9770771], [-71.4513276, 42.977077], [-71.4513277, 42.9770063], [-71.4511721, 42.9770062], [-71.4511721, 42.9770533], [-71.4511856, 42.9770533], [-71.4511856, 42.9770797], [-71.4508522, 42.9770796], [-71.4508521, 42.9772083], [-71.4512031, 42.9772084], [-71.4512031, 42.9772535], [-71.4513385, 42.9772536], [-71.4513385, 42.9772088]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000001d000000a4bb35fae2dc51c08363e0ca237d45402457fb85e8dc51c06b2112cf237d4540b916d286e8dc51c0dd2ae33a217d45401719d302eadc51c072eab93b217d454041988004eadc51c0682096cd1c7d4540a14acd1ee8dc51c03fa1e8cb1c7d45400c8bf61de8dc51c0a84b6b781f7d454068ba8dbce2dc51c0c08d39741f7d4540fd7964bde2dc51c0df0841fd1d7d45400abb287ae0dc51c020cabcfa1d7d4540405bbd79e0dc51c03d0b42791f7d4540caa65ce1dddc51c0148c94771f7d4540caa65ce1dddc51c0433e43931f7d4540f517d57ddbdc51c085ffbe901f7d4540bf77407edbdc51c0082692431f7d45402f8672a2dddc51c031a53f451f7d4540c44549a3dddc51c05182a3891c7d454019220269dadc51c092431f871c7d454084622b68dadc51c0a2a2a0ca1f7d4540139040cddadc51c0a2a2a0ca1f7d4540d8d3b3c5dadc51c05ace4aff377d4540296a7a9adddc51c0844df800387d45400607c5a0dddc51c01d28a6c1237d454034e14d6ddfdc51c047a753c3237d4540a021776cdfdc51c010a2c6ce257d45409f35e444e0dc51c0a5619dcf257d45401697f441e0dc51c06be2d3522f7d4540bcfd03f6e2dc51c0946181542f7d4540a4bb35fae2dc51c08363e0ca237d4540",-71.451217000,42.977632375)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-38.3,30.0,-12.2,2.4,0,14.0)  # Factory #1 main 220ft block, front south
    s.walls(-9.6,1.7,-17.2,-12.2,0,18.6)  # #1 five-story projecting tower
    s.roof_hip(-9.6,1.7,-17.2,-12.2,18.6,21.3,2.2,over=0.35)  # steep slate tower hip, 70ft
    s.walls(16.0,30.0,2.4,70.6,0,14.0)  # #1 NE wing addition north
    s.walls(2.8,15.8,2.4,41.3,0,11.5)  # #1 north additions
    s.walls(-45.7,-36.3,-21.2,-6.2,0,8.5)  # office annex/machine shop SW
    s.box(-38.6,30.3,-12.5,2.7,14.0,14.45,mat='roof')
    s.walls(OX-35.2,OX+33.1,OY-6.1,OY+8.5,0,14.0)  # Factory #2 main, front north
    s.walls(OX-6.5,OX+4.5,OY+8.5,OY+13.4,0,18.6)  # #2 tower
    s.roof_hip(OX-6.5,OX+4.5,OY+8.5,OY+13.4,18.6,21.3,2.2,over=0.35)
    s.box(OX-35.5,OX+33.4,OY-6.4,OY+8.8,14.0,14.45,mat='roof')
    # Openings/features
    F1=((-38.3,-12.2),(30.0,-12.2)); B1=((30.0,2.4),(-38.3,2.4)); F2=((OX+33.1,OY+8.5),(OX-35.2,OY+8.5)); B2=((OX-35.2,OY-6.1),(OX+33.1,OY-6.1)); E1=((30.0,2.4),(30.0,70.6))
    for seg,n in ((F1,24),(B1,24),(F2,24),(B2,24),(E1,20)):
        for i in range(n):
            t=(i+0.5)/n
            for h0,h1 in ((1.2,4.0),(4.7,7.5),(8.2,11.0),(11.6,13.8)):
                s.win(seg,t,1.3,h0,h1,'arch')
    for seg in (((-9.6,-17.2),(1.7,-17.2)),((OX+4.5,OY+13.4),(OX-6.5,OY+13.4))):
        for t in (0.25,0.5,0.75):
            for h0,h1 in ((1.2,4.4),(5.2,8.4),(9.2,12.4),(13.2,16.4),(17.0,18.4)):
                s.win(seg,t,1.25,h0,h1,'arch')
    # Refinement
    s.band(-38.3,30.0,-12.2,2.4,13.55,14.0,mat='trim',off=0.16)
    s.band(OX-35.2,OX+33.1,OY-6.1,OY+8.5,13.55,14.0,mat='trim',off=0.16)
    s.band(-9.6,1.7,-17.2,-12.2,16.55,17.0,mat='trim',off=0.15)  # granite beltcourse
    s.band(OX-6.5,OX+4.5,OY+8.5,OY+13.4,16.55,17.0,mat='trim',off=0.15)
    s.dormer(-4.0,-16.6,'S',19.2,w=1.4,h=1.4,depth=1.4)
    s.dormer(OX-1.0,OY+12.8,'N',19.2,w=1.4,h=1.4,depth=1.4)
    s.box(29.7,31.2,-6.0,-3.0,0,17.5,mat='accent')  # #1 east elevator shaft
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 14.0m/total 21.3m from nomination stories/dimensions + photo proportion; Overture height 9.196830749511719 checked, not copied.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
