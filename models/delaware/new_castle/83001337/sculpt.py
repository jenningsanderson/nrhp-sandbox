#!/usr/bin/env python3
"""Lore, Charles B., Elementary School (Fourth St. and Woodlawn Ave., Wilmington).
Evidence: two and one-half story E-shaped red brick Flemish bond, Collegiate Gothic, steep slate gable roof, stone surrounds, battlements above entryways; northern front facade 4-story central tower flanked by two stories classrooms/offices, three classrooms per floor either side tower each band of six 9/9 windows; east/west wing street facades four classrooms per floor, east wing two stories, west three; center tower/auditorium/gymnasium behind tower flat roofs; stone water table; basket-arch doors, tower oriel 3-sided 4-window floors 2-3, 6/6 tower windows, three-step buttresses tower front corners, Seth Thomas clock 4th story, brick battlements stone coping; east wing center door/bay battlements/gable dormer/chimney; west wing flat facade two gable dormers; four brick diagonal triple-stack chimneys front roofline; office bay west of tower 7 windows battlements; 11-window copper bay east wall west wing (Text Sec.7 pp.1-2). Photo p.1 front/west wing. Footprint 3851m2 merged E-plan with courtyards; simplified to front range + side wings + flat-roof centre rear, courtyard notches retained.
MATCH: top candidate score 53.7 dist 7.4m area 3851.0m2 name 'Charles B. Lore Elementary School' evidence ['dist 7.4m', "name-sim 0.84 'Charles B. Lore Elementary School'"]; anchor unverified.
Frame u at -27 deg from east, v 90 deg CCW; anchor = footprint ring vertex-mean, never NRHP point. No procedural generator; explicit dimensions."""
import math, sys
from pathlib import Path
REF="83001337"; NAME='Lore, Charles B., Elementary School'; GERS="e7b0cc1e-24de-43c6-b889-bc8d8a7d5d51"
ANG=-27; EAVE=9.0; TOTAL=16.8
WALL=[0.5, 0.28, 0.22, 1]; ROOF=[0.32, 0.34, 0.38, 1]; ACCENT=[0.16, 0.2, 0.28, 1]; TEXTURE="brick"
ANCHOR=(-75.57616022432433, 39.75013357027027)
FOOTPRINTS=[
 {'gersId': 'e7b0cc1e-24de-43c6-b889-bc8d8a7d5d51', 'version': 2, 'outline': [[-75.5764935, 39.7505102], [-75.5767349, 39.7501617], [-75.5765357, 39.7500746], [-75.5764908, 39.7501432], [-75.5764479, 39.7501225], [-75.576421, 39.7501679], [-75.5764579, 39.7501818], [-75.5763996, 39.7502751], [-75.5762112, 39.7502004], [-75.5762601, 39.7501308], [-75.5763272, 39.7501576], [-75.5763433, 39.750137], [-75.5763667, 39.7501488], [-75.5764016, 39.7501014], [-75.5763694, 39.7500911], [-75.5764338, 39.7499942], [-75.5760583, 39.7498436], [-75.5760268, 39.7498895], [-75.5759999, 39.7498792], [-75.5759376, 39.7499715], [-75.5759704, 39.7499844], [-75.575951, 39.7500045], [-75.5760214, 39.7500339], [-75.5759758, 39.7500957], [-75.5757746, 39.7500194], [-75.5759134, 39.749823], [-75.5757123, 39.7497426], [-75.5754742, 39.750106], [-75.575605, 39.7501591], [-75.5756164, 39.7501411], [-75.5759517, 39.7502834], [-75.5759403, 39.7502973], [-75.5760288, 39.7503344], [-75.5760402, 39.7503164], [-75.5763781, 39.7504463], [-75.576364, 39.7504623], [-75.5764935, 39.7505102]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000025000000d236fe44e5e452c03f28deb710e043408f7d7f39e9e452c01b1b704c05e043407e1efef5e5e452c0b747ca7102e04340791cab39e5e452c08ca83fb104e043404496bb85e4e452c034bf9a0304e0434091eee714e4e452c02781728005e043405501adafe4e452c0f7860cf505e043405cdb25bbe3e452c067c0b40309e04340b1e5f0a4e0e452c01ab9139106e0434057df0a72e1e452c075dc3a4904e04340e5f27a8be2e452c0456c0b2a05e04340333102cfe2e452c081423d7d04e0434038c02731e3e452c01b9139e004e043402c5789c3e3e452c087d79a5203e0434092da7a3ce3e452c0a5c233fc02e04340c7d3974ae4e452c0489858cfffdf4340b8c5a123dee452c0b58e05e0fadf4340a6e7829fdde452c0910e0f61fcdf4340f43faf2edde452c0aff9a70afcdf43405a226129dce452c04eb7ec10ffdf4340b3ddf3b2dce452c04e41237dffdf43404e469561dce452c02aadbf2500e04340f4b2dc88dde452c017b25f1c01e0434065129ac9dce452c0642fca2203e043408537b57dd9e452c0ca2ebda200e043400195e0c3dbe452c0f1643733fadf4340eb196778d8e452c081b5c590f7df4340462cbd91d4e452c04644317903e04340809a5ab6d6e452c0fda5a03605e04340a4422be6d6e452c057f1a19f04e04340d7e48464dce452c0a8dd544909e04340b33cb434dce452c078e3eebd09e043407763e6a7dde452c02a8826f50ae043409a0bb7d7dde452c084d3275e0ae043405c68f860e3e452c0bdf3d59f0ee04340dfa5d425e3e452c0c3b00d260fe04340d236fe44e5e452c03f28deb710e04340",-75.57616022432433,39.75013357027027)
T,_th=uv_transform(ANG)

def massing(s):
    s.box(-44,54,13,24,0,0.4,mat='trim'); s.box(-45,-25,-20,13,0,0.4,mat='trim'); s.box(34,54,-21,13,0,0.4,mat='trim'); s.box(-14,25,-24,13,0,0.4,mat='trim')
    s.walls(-44,54,13,24,0,9.0)  # northern front range
    s.roof_gable(-44,54,13,24,9.0,13.2,axis="u",over=0.4)
    s.walls(-45,-25,-20,13,0,11.0)  # west wing, three stories
    s.roof_gable(-45,-25,-20,13,11.0,14.6,axis="v",over=0.4)
    s.walls(34,54,-21,13,0,9.0)  # east wing, two stories
    s.roof_gable(34,54,-21,13,9.0,13.0,axis="v",over=0.4)
    s.walls(-14,25,-24,13,0,10.0)  # auditorium/gymnasium behind tower, flat roof
    s.box(-14,25,-24,13,10.0,10.35,mat='roof')
    s.walls(0,10,19,25.5,0,15.6)  # 4-story central tower
    s.box(0,10,19,25.5,15.6,16.0,mat='roof')
    s.walls(-44,-38,23,25,0,10.2); s.walls(48,54,23,25,0,10.2)  # end entry bays, battlemented
    s.walls(52,55.5,-6,4,0,10.2)  # east wing centre bay (street facade)

def openings(s):
    # front: 3 classrooms/floor each side of tower, band of six windows each (grouped as 6 narrow lights)
    for cx in (-36,-24,-12,18,30,42):
        for h0,h1 in ((1.6,4.6),(5.6,8.4)):
            for k in range(6): s.win(((cx-4.2+k*1.45,24),(cx-3.3+k*1.45,24)),0.5,0.82,h0,h1)
    s.win(((3.8,25.5),(6.2,25.5)),0.5,2.2,0.4,3.6,"door")  # tower main entrance, basket arch
    s.win(((3.6,25.5),(6.4,25.5)),0.5,2.6,3.7,4.6,"arch")
    for h0,h1 in ((5.2,8.2),(9.2,12.2)):  # tower oriel floors 2-3, four windows
        s.box(2.2,7.8,25.5,26.3,h0-0.3,h1+0.2,mat='wall')
        for u in (3.1,4.6,6.1,7.3): s.win(((u-0.45,26.3),(u+0.45,26.3)),0.5,0.8,h0,h1)
    s.win(((3.9,25.5),(6.1,25.5)),0.5,2.0,13.0,15.2,"disc")  # Seth Thomas clock
    for u in (-41,51): s.win(((u-1.0,25),(u+1.0,25)),0.5,1.8,0.4,3.4,"door")
    # west street facade: 4 classrooms/floor, 3 floors; east: 4/floor, 2 floors
    for cy in (-14,-5,4,10):
        for h0,h1 in ((1.6,4.4),(5.2,8.0),(8.8,10.7)):
            for k in range(4): s.win(((-45,cy-2.4+k*1.35),(-45,cy-1.6+k*1.35)),0.5,0.75,h0,h1)
        for h0,h1 in ((1.6,4.6),(5.6,8.4)):
            for k in range(4): s.win(((54,cy-2.4+k*1.35),(54,cy-1.6+k*1.35)),0.5,0.75,h0,h1)
    s.win(((55.5,-1.2),(55.5,1.2)),0.5,2.1,0.4,3.5,"door")  # east wing centre door
    # rear centre block windows (inferred rhythm)
    for u in (-8,0,8,16,22): s.win(((u-1.2,-24),(u+1.2,-24)),0.5,2.2,2.0,6.5)

def refine(s):
    # tower battlements: solid parapet + broad merlons
    s.band(0,10,19,25.5,15.6,16.15,mat='wall',off=0.16)
    for u in (1.2,3.7,6.2,8.7):
        s.box(u-0.8,u+0.8,25.35,25.75,16.15,16.8,mat='wall'); s.box(u-0.8,u+0.8,18.85,19.25,16.15,16.8,mat='wall')
    for v in (20.6,22.6,24.4):
        s.box(-0.25,0.25,v-0.7,v+0.7,16.15,16.8,mat='wall'); s.box(9.75,10.25,v-0.7,v+0.7,16.15,16.8,mat='wall')
    for u0,u1,v0,v1 in ((-44,-38,23,25),(48,54,23,25),(52,55.5,-6,4)): s.band(u0,u1,v0,v1,10.2,10.85,mat='wall',off=0.14)
    # tower corner three-step buttresses
    for u in (0.4,9.6):
        s.box(u-0.7,u+0.7,25.3,26.2,0,4.5,mat='wall'); s.box(u-0.55,u+0.55,25.3,25.95,4.5,8.5,mat='wall'); s.box(u-0.4,u+0.4,25.3,25.75,8.5,12.0,mat='wall')
    for u in (-32,-8,20,44):  # four diagonal triple-stack chimneys, front roofline
        for du in (-0.85,0,0.85): s.chimney(u+du,18.5,11.8,14.2,0.62,mat='accent')
    s.dormer(54,-1,"E",9.3,w=1.6,h=1.7,depth=2.0)  # east wing dormer above door
    s.dormer(-44,-8,"W",11.3,w=1.5,h=1.6,depth=2.0); s.dormer(-44,5,"W",11.3,w=1.5,h=1.6,depth=2.0)  # west wing dormers
    s.band(-44,54,13,24,1.15,1.55,mat='trim',off=0.1)  # stone water table
    s.band(-44,54,13,24,8.65,9.0,mat='trim',off=0.09)
    s.box(-24.2,-22.6,-2,7,0,4.2,mat='accent')  # copper growing-room bay, east wall of west wing (simplified)
    for v in (-0.5,1.7,3.9,6.0): s.win(((-22.6,v-0.6),(-22.6,v+0.6)),0.5,1.05,0.8,3.8)

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Front/side eave 9.0/ridge 13.2, west wing eave 11.0, tower battlement 16.8 from Text (2.5 story + 4-story tower) and Photo p.1; Overture height 10.10 m near eave, not total.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
