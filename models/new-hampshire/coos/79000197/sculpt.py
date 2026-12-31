#!/usr/bin/env python3
"""St. Anne Church (79000197), 58 Church St., Berlin, Coos County NH.
Evidence read/viewed: NPS nomination Section 7 text + Photos PDF (cache-coos-1). 1900 red-brick Romanesque/Victorian church, granite foundation, long gabled slate nave roof, two square front towers (left pressed-metal belfry+steeple, right unadorned after statue removal), recessed arcaded porch with 3 double doors + tower doors, belt course, central 3-part round stained-glass window flanked by niches, circular brick motif, dentil rake, cross+orb, tower tall arched windows (1 lower, 2 staggered upper), 7 narrow double round-head side windows, small rotunda sacristy at altar end. Front (south) facade photo viewed.
MATCH: Top candidate cbcdf925 score56.4 dist0.9m area1072.7 named 'St. Anne Hall' (OSM alias for St Anne Church at same coords, class church); 25.0x42.3m rectangle = monumental nave+towers. REJECT 409af2db First Baptist 136.7m. Confident. Anchor = footprint ring vertex-mean, never NRHP point [-71.17761643599994, 44.472870717000035].
Frame: u width 25.0m at 28.6deg, v depth 42.3m. Heights eave 10.5m/total 26.0m from nomination form/photo proportion (Overture height 7.317357063293457 not used as total).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="79000197"; NAME="St. Anne Church"; GERS="cbcdf925-79b4-41fe-9684-e3476eb1e82e"
ANG=28.6; EAVE=10.5; TOTAL=26.0; W=25.0; D=42.3
WALL=[0.55, 0.25, 0.2, 1]; ROOF=[0.25, 0.28, 0.32, 1]; ACCENT=[0.85, 0.8, 0.7, 1]; TEXTURE="brick"
ANCHOR=(-71.177495350,44.472963750)
FOOTPRINTS=[
 {'gersId': 'cbcdf925-79b4-41fe-9684-e3476eb1e82e', 'version': 2, 'outline': [[-71.1777624, 44.4730772], [-71.177505, 44.4727421], [-71.1772283, 44.4728503], [-71.1774857, 44.4731854], [-71.1777624, 44.4730772]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000589d8b7560cb51c0db3d2fcb8d3c46401878ee3d5ccb51c09f7829d0823c46403e1b5eb557cb51c0af33cf5b863c46407e40fbec5bcb51c0ebf8d456913c4640589d8b7560cb51c0db3d2fcb8d3c4640",-71.177495350,44.472963750)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-9.5,9.5,-21.1,19.0,0,10.5)  # nave between towers
    s.roof_gable(-9.5,9.5,-21.1,19.0,10.5,15.8,axis='v',over=0.35)
    s.walls(-12.5,-7.0,-21.1,-15.6,0,16.5)  # left/west tower in photo (+u is NE; photo-left tower at -u end of facade as drawn)
    s.walls(7.0,12.5,-21.1,-15.6,0,17.5)  # right tower, flat/unadorned
    s.walls(-11.9,-7.6,-20.5,-16.2,16.5,20.5,mat='accent')  # pressed-metal belfry stage
    s.pyramid(-9.75,-18.35,2.5,2.5,20.5,26.0)  # steeple
    s.cyl(0,19.6,2.6,0,6.0)  # rotunda sacristy, altar end
    s.cone(0,19.6,2.9,6.0,8.2,seg=12)

    for u in (-4.5,0,4.5):  # arcaded porch, 3 arches/doors
        s.win(((-9.5,-21.1),(9.5,-21.1)),(u+9.5)/19,2.6,0.8,5.2,'arch')
        s.win(((-9.5,-21.1),(9.5,-21.1)),(u+9.5)/19,1.8,0.8,3.6,'door')
    s.win(((-9.5,-21.1),(9.5,-21.1)),0.5,3.4,6.8,11.8,'arch')  # 3-part central window
    for u in (-6.5,6.5): s.win(((-9.5,-21.1),(9.5,-21.1)),(u+9.5)/19,1.4,7.2,10.8,'arch')  # niches
    for cu in (-9.75,9.75):  # tower windows front
        s.win(((cu-2.7,-21.1),(cu+2.7,-21.1)),0.5,1.3,2.0,7.5,'arch')
        s.win(((cu-2.7,-21.1),(cu+2.7,-21.1)),0.35,0.9,10.5,13.5,'arch')
        s.win(((cu-2.7,-21.1),(cu+2.7,-21.1)),0.65,0.9,12.0,15.0,'arch')
    for i in range(7):  # 7 side windows each side
        v=-12+i*4.6
        s.win(((-9.5,v-1),(-9.5,v+1)),0.5,1.5,3.0,8.5,'arch')
        s.win(((9.5,v+1),(9.5,v-1)),0.5,1.5,3.0,8.5,'arch')
    for a in (0.25,0.75): s.win(((-11.9,-20.5),(-7.6,-20.5)),a,1.2,17.2,20.0,'arch')  # belfry openings

    s.band(-12.5,12.5,-21.1,-15.6,5.6,6.1,mat='trim',off=0.08)  # belt course
    s.band(-12.5,-7.0,-21.1,-15.6,15.6,16.5,mat='trim',off=0.12)  # corbel table L
    s.band(7.0,12.5,-21.1,-15.6,16.6,17.5,mat='trim',off=0.12)  # corbel table R
    s.band(-9.5,9.5,-21.1,19.0,0,1.0,mat='accent',off=0.07)  # granite foundation
    s.box(-0.12,0.12,-21.3,-21.0,15.8,17.4,mat='trim'); s.box(-0.7,0.7,-21.3,-21.0,16.7,16.95,mat='trim')  # cross
    s.win(((-9.5,-21.1),(9.5,-21.1)),0.5,1.6,12.6,14.2,'disc')  # circular brick motif
    s.steps(((-9.5,-21.1),(9.5,-21.1)),0.5,w=12.0,top=0.8,n=5)  # wide stair
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 10.5m/total 26.0m from nomination + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
