#!/usr/bin/env python3
"""Somersworth High School (15000671), 17 Grand St., Somersworth.
Evidence read/viewed: NPS nomination Section 7 + photos. 1927 Georgian Revival Hilltop/Somersworth High School, three stories, water-struck red brick with Indiana limestone/cast trim, symmetrical SE facade 15 bays wide x 3 deep, slightly projecting two-story three-bay center entrance pavilion with limestone surround/open pediment/pineapple finial/frieze, flat roof, decorative cornice + brick parapet with copper flashing, high concrete foundation, limestone lintels/sills and block pattern between 2nd/3rd floors, side entrances mid-elevation, rear gymnasium/auditorium block 8x3 bays 3 stories, coal shed + brick chimney west of gym, 1939 NW classroom addition matching materials. Site/floor plans + photos in Text PDF; Photos PDF not digitized. Tranche name misspelled 'Somoresworth'.
MATCH: Top candidate score 90.0, dist 0.0 m (point-in-footprint), area 1013.5 m2, ML; footprint = main block (u-15..17,v-23..-4) + rear gym block + NW addition, facade axis -20 deg SE. Confident. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at -20.0 deg from east (footprint axes, see build dimensions).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="15000671"; NAME="Somersworth High School"; GERS="38b7eaa1-c225-470b-a32b-1ef985a4f4ea"
ANG=-20.0; EAVE=12.6; TOTAL=14.5
WALL=[0.56, 0.33, 0.27, 1]; ROOF=[0.35, 0.34, 0.33, 1]; ACCENT=[0.25, 0.3, 0.35, 1]; TEXTURE="brick"
ANCHOR=(-70.868022875,43.262207625)
FOOTPRINTS=[
 {'gersId': '38b7eaa1-c225-470b-a32b-1ef985a4f4ea', 'version': 4, 'outline': [[-70.868298, 43.262057], [-70.867927, 43.261958], [-70.867781, 43.262249], [-70.867923, 43.262287], [-70.867898, 43.262335], [-70.868024, 43.262369], [-70.868114, 43.262189], [-70.868218, 43.262217], [-70.868298, 43.262057]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000a94bc63192b751c00c5872158ba145402f14b01d8cb751c07976f9d687a14540c5c551b989b751c050340f6091a145408f1ce90c8cb751c03e95d39e92a14540e2900da48bb751c04fcc7a3194a14540290989b48db751c0fb3db14e95a14540c9cc052e8fb751c07b2fbe688fa145401bf33ae290b751c045ba9f5390a14540a94bc63192b751c00c5872158ba14540",-70.868022875,43.262207625)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-15.3,16.9,-23.3,-4.4,0,12.6)  # main block, SE facade v=-23.3
    s.box(-15.5,17.1,-23.5,-4.2,12.6,13.0,mat='roof')  # flat roof
    s.walls(-6.2,16.9,-4.4,11.0,0,11.4)  # rear gymnasium/auditorium block
    s.box(-6.4,17.1,-4.6,11.2,11.4,11.8,mat='roof')
    s.walls(-6.2,4.7,11.0,16.7,0,11.4)  # 1939 NW addition
    s.box(-6.4,4.9,10.8,16.9,11.4,11.8,mat='roof')
    s.walls(-2.4,4.0,-24.1,-23.3,0,8.6)  # projecting entrance pavilion
    s.box(-2.6,4.2,-24.3,-23.1,8.6,9.0,mat='trim')
    s.chimney(-5.6,8.0,0,14.5,1.4)  # brick chimney by coal shed/gym

    F=((16.9,-23.3),(-15.3,-23.3))
    for i in range(15):
        for y in (1.8,5.6,9.4):
            if i==7 and y<5: continue
            s.win(F,(i+0.5)/15,1.3,y,y+2.2)
    PF=((4.0,-24.1),(-2.4,-24.1))
    s.win(PF,0.5,1.8,0,3.0,'door'); s.win(PF,0.5,1.6,4.8,7.4)
    for seg in (((16.9,-23.3),(16.9,-4.4)),((-15.3,-4.4),(-15.3,-23.3))):  # side elevations, 3 bays deep
        for i in range(3):
            for y in (1.8,5.6,9.4): s.win(seg,(i+0.5)/3,1.3,y,y+2.2)
        s.win(seg,0.5,1.5,0,2.9,'door')  # side entrance
    GE=((16.9,-4.4),(16.9,11.0))
    for i in range(6):
        for y in (1.8,5.6,9.0): s.win(GE,(i+0.5)/6,1.3,y,y+2.0)
    AN=((-6.2,16.7),(4.7,16.7)); AW=((-6.2,16.7),(-6.2,11.0))
    for i in range(4):
        for y in (1.8,5.6,9.0): s.win(AN,(i+0.5)/4,1.3,y,y+2.0)
    for y in (1.8,5.6,9.0): s.win(AW,0.5,1.3,y,y+2.0)

    s.band(-15.3,16.9,-23.3,-4.4,11.9,12.6,mat='trim',off=0.10)  # decorative cornice
    s.band(-15.3,16.9,-23.3,-4.4,12.6,13.4,mat='wall',off=0.05)  # brick parapet
    s.band(-15.3,16.9,-23.3,-4.4,8.9,9.2,mat='trim',off=0.06)  # limestone block band 2nd/3rd
    s.band(-15.3,16.9,-23.3,-4.4,0,1.6,mat='trim',off=0.06)  # high concrete foundation
    s.band(-6.2,16.9,-4.4,11.0,10.8,11.4,mat='trim',off=0.08)  # gym limestone band/parapet base
    s.box(-1.6,3.2,-24.5,-24.1,3.6,4.0,mat='trim')  # entrance open-pediment slab
    s.column(-1.2,-24.35,0,3.6,0.13); s.column(2.8,-24.35,0,3.6,0.13)
    s.steps(PF,0.5,w=2.6,top=0.7,n=4)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Main eave 12.6 three stories + parapet 13.4; gym/addition 11.4; total 14.5 chimney.",photo_credit="NRHP nomination photos (Text PDF embedded / Photos PDF)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
