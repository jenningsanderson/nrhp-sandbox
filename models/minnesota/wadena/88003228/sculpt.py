#!/usr/bin/env python3
"""Wadena Fire and City Hall (88003228), 10 SE Bryant Ave., Wadena, Minnesota.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF. 1912-13 two-story red-brick Renaissance Revival fire/city hall, flat concrete roof, crenelated parapet, central semicircular arch (1912 keystone), corner doors with concrete hoods + semicircular windows above, small flanking windows, concrete stringcourses, upper centre two pairs 1/1 sash in recessed panel + one east window, dentillated false cornice, herringbone frieze, open bell tower SW corner with flared pyramidal roof on four brick columns + festoons; east/rear stucco, east upper seven tall openings, west upper five sash. Photos pp.1,3 viewed.
MATCH: score 90.0 point-in-footprint, dist 0.0m, area 1096.3m2, margin 77.7; 23.0x47.4m rectangle - much deeper than front block alone, modelled as front hall + lower rear extension filling footprint, flagged merged/deep. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at -25.0deg from east. No procedural generator; explicit dimensions from evidence."""
import math, sys
from pathlib import Path
REF="88003228"; NAME='Wadena Fire and City Hall'; GERS="d9763b11-7429-4c4e-b001-d5e1dc757318"
ANG=-25.0; EAVE=8.6; TOTAL=14.2
WALL=[0.5, 0.29, 0.23, 1]; ROOF=[0.38, 0.36, 0.34, 1]; ACCENT=[0.82, 0.79, 0.72, 1]; TEXTURE="brick"
ANCHOR=(-95.13652688,46.44019098)
FOOTPRINTS=[
 {'gersId': 'd9763b11-7429-4c4e-b001-d5e1dc757318', 'version': 2, 'outline': [[-95.1367942, 46.4400406], [-95.1365229, 46.4399532], [-95.1362595, 46.4403413], [-95.1365309, 46.4404288], [-95.1367942, 46.4400406]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000014d2753cc1c857c0c4f4184053384740eda98bcabcc857c0a1e2ee62503847403c11c479b8c857c0004a8d1a5d3847402e9919ecbcc857c0b71b8ef85f38474014d2753cc1c857c0c4f4184053384740",-95.13652688,46.44019098)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)

    # Stage 1: front two-storey hall + lower rear extension filling deep footprint
    s.walls(-11.6,11.6,-23.7,-4.0,0,EAVE)
    s.walls(-11.6,11.6,-4.0,23.7,0,6.2,mat='wall')
    s.box(-11.6,11.6,-23.7,-4.0,EAVE,EAVE+0.3,mat='roof')
    s.box(-11.6,11.6,-4.0,23.7,6.2,6.45,mat='roof')
    # STAGE2
    F=((-11.6,-23.7),(11.6,-23.7)); Bk=((11.6,23.7),(-11.6,23.7))
    Lf=((-11.6,23.7),(-11.6,-23.7)); Rt=((11.6,-23.7),(11.6,23.7))
    s.win(F,0.5,5.6,0.1,4.6,'arch')
    for t in (0.09,0.91):
        s.win(F,t,1.3,0.15,3.0,'door'); s.win(F,t,1.5,3.7,5.0,'arch')
    for t in (0.27,0.73): s.win(F,t,0.9,1.4,3.0)
    for t in (0.34,0.44,0.56,0.66,0.84): s.win(F,t,1.15,5.3,7.9)
    for i in range(7):
        t=0.08+i*0.13; s.win(Rt,t,1.0,3.4,5.8)
    for i in range(5):
        t=0.12+i*0.16; s.win(Lf,t,1.0,5.3,7.9)
    for t in (0.3,0.5,0.7): s.win(Bk,t,1.0,3.2,5.4)
    # STAGE3
    for h0,h1 in ((3.15,3.4),(4.95,5.2),(8.15,8.6)):
        s.band(-11.6,11.6,-23.7,-4.0,h0,h1,mat='trim',off=0.08)
    for i in range(9):  # crenelated parapet merlons, front
        u=-10.4+i*2.6; s.box(u-0.7,u+0.7,-23.95,-23.55,8.6,9.35,mat='wall')
    for t in (0.09,0.91):  # door hoods
        u=-11.6+23.2*t; s.box(u-1.15,u+1.15,-24.55,-23.7,3.25,3.5,mat='trim')
    # open bell tower, front-left corner: 4 brick columns, flared pyramid roof, finial
    for du,dv in ((-1.5,-1.5),(1.5,-1.5),(-1.5,1.5),(1.5,1.5)):
        s.box(-9.9+du-0.35,-9.9+du+0.35,-21.9+dv-0.35,-21.9+dv+0.35,8.6,12.3,mat='wall')
    s.box(-12.1,-7.7,-24.1,-19.7,12.3,12.65,mat='trim')
    s.pyramid(-9.9,-21.9,2.5,2.5,12.65,14.2,mat='roof')
    s.column(-9.9,-21.9,14.2,15.6,0.05,mat='trim')
    s.win(F,0.5,0.8,8.75,9.25,'disc')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.6m/total 14.2m from nomination form, photo proportion and footprint scale.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
