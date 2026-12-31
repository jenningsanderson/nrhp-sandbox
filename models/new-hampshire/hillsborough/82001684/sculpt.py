#!/usr/bin/env python3
"""Milford Cotton and Woolen Manufacturing Company (82001684), 2 Bridge St., Milford.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-hillsborough-4). Mill complex by Souhegan River: 3-story frame cotton mill core, bell cupola mid-ridge, 3 south dormers, large stair/elevator tower south wall, paired sash granite sills/lintels; 1916 3-story brick flat-roof additions both ends, 1883 brick machine shop at right angle east with smokestack enveloped, 1-story south addition to Bridge St. Photo south elevation: long mill, cupola, tall stack east, low south range.
MATCH: score 90.0, dist 0.0m point-in-footprint, 2402m2, named Milford Mill. Identity: confident. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 14deg from east. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="82001684"; NAME="Milford Cotton and Woolen Manufacturing Company"; GERS="57bab3e4-f9b9-4558-8e75-96b3d2e8f166"
ANG=14; EAVE=10.0; TOTAL=13.0
WALL=[0.62, 0.34, 0.26, 1]; ROOF=[0.3, 0.28, 0.27, 1]; ACCENT=[0.85, 0.82, 0.75, 1]; TEXTURE="brick"
ANCHOR=(-71.64852924285715, 42.83670305)
FOOTPRINTS=[{'gersId': '57bab3e4-f9b9-4558-8e75-96b3d2e8f166', 'version': 2, 'outline': [[-71.6489574, 42.8366446], [-71.6492525, 42.83656], [-71.6491693, 42.8363889], [-71.6484988, 42.8365148], [-71.6485417, 42.8365718], [-71.6483754, 42.8366584], [-71.6484022, 42.8366879], [-71.6483593, 42.8367095], [-71.6480106, 42.8367449], [-71.6480428, 42.83692], [-71.6483942, 42.8368865], [-71.6483942, 42.8368649], [-71.6484961, 42.8368315], [-71.6485149, 42.836859], [-71.6489574, 42.8366446]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000f000000d25f9e8488e951c000b0952b176b454029965b5a8de951c02592e865146b45404d4464fd8be951c0641e9eca0e6b4540b25f1c0181e951c05c4fbeea126b4540e7e50bb581e951c0c0e0e4c8146b4540fba188fb7ee951c03bf6589f176b4540e3e9f06b7fe951c0bebacf96186b4540ad6301b87ee951c05260014c196b4540879d730179e951c0224cf6741a6b4540211a828879e951c025afce31206b4540a1fa624a7fe951c061fbc9181f6b4540a1fa624a7fe951c0cd5598631e6b45405945c9f580e951c09e616a4b1d6b4540ff9da34481e951c07f2e1a321e6b4540d25f9e8488e951c000b0952b176b4540",-71.64852924285715,42.83670305)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)

    s.walls(-36,14,-13,14,0,9.5); s.roof_gable(-36,14,-13,14,9.5,13.0,axis="u")  # frame core
    s.walls(-58,-36,-20,0,0,10.5); s.box(-58,-36,-20,0,10.5,11.0,mat='roof')  # west brick addition
    s.walls(14,43,-5,14,0,10.5); s.box(14,43,-5,14,10.5,11.0,mat='roof')  # east brick/machine shop
    s.walls(-36,12,-20,-13,0,4.0); s.box(-36,12,-20,-13,4.0,4.4,mat='roof')  # south 1-story
    s.walls(-8,-3,-16,-13,0,11.5); s.roof_hip(-8,-3,-16,-13,11.5,13.2,1.2)  # stair/elevator tower
#STAGE2
    for i in range(12):
        u=-33+i*4.0
        s.win(((-36,-13),(14,-13)),(u+36)/50,1.6,5.2,7.4); s.win(((-36,-13),(14,-13)),(u+36)/50,1.6,7.9,9.2)
        s.win(((-36,14),(14,14)),(u+36)/50,1.6,2.0,4.2); s.win(((-36,14),(14,14)),(u+36)/50,1.6,5.2,7.4)
    for i in range(5):
        u=-54+i*4.2; v=-2+i*3.6
        for z in (2,5.2,8.2): s.win(((-58,-20),(-36,-20)),(u+58)/22,1.5,z,z+1.9)
        for z in (2,5.2,8.2): s.win(((14,-5),(43,-5)),(v+16)/29,1.5,z,z+1.9)
    for i in range(10): s.win(((-36,-20),(12,-20)),(i+.5)/10,1.6,1.2,3.4)
    s.win(((-36,-20),(12,-20)),.3,1.6,0,3.2,'door'); s.win(((-36,-20),(12,-20)),.75,1.6,0,3.2,'door')
#STAGE3
    s.walls(-13,-9,-2,2,12.2,14.6); s.pyramid(-11,0,2.6,2.6,14.6,16.4)  # bell cupola
    for u in (-26,-11,4): s.dormer(u,-9,'S',10.2,w=1.4,h=1.6,depth=2.2)
    s.cyl(22,9,1.5,0,27,mat='wall',seg=14); s.cyl(22,9,1.75,25.5,27,mat='trim',seg=14)  # smokestack (above total_height_m roof)
    s.band(-58,-36,-20,0,10.1,10.5,mat='trim',off=.1); s.band(14,43,-5,14,10.1,10.5,mat='trim',off=.1)

    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 10.0m/total 13.0m from nomination form + photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
