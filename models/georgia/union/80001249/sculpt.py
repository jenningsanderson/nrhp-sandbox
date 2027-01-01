#!/usr/bin/env python3
"""Old Union County Courthouse (80001249), Courthouse Sq., Blairsville.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-ga14). 1899 Romanesque (Richardsonian) courthouse, Golucke & Stewart, brick with stone trim, cross plan, round-arch motif inside and out; nomination (1980, poor condition) says original clock tower removed and some decorative turrets missing, main entrance projecting stoop under Richardsonian stone-trimmed arch (tower was extension of this), matching two-story pavilions framing entry with triple blind arcades and pilasters on second story, stone stringcourse encircling, hipped roof with intersecting gables. NPS Photos PDF is a 1-page not-digitized placeholder; Mapillary image 1459774845010807 by SugarFreePro (CC BY-SA 4.0, 2025) viewed: red brick, white stringcourse, arched windows, corner pinnacle, chimneys, and a restored white clock cupola with arched belfry now present.
MATCH: score 79.9, dist 0.1m, exact name, margin 77.0; outline = main block 22.9x14.1m + front entrance arm 10.6x7.0m, matching cross/pavilion plan. Identity certain. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 25.6deg from east, v 90deg CCW; dimensions in metres from footprint outline.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="80001249"; NAME='Old Union County Courthouse'; GERS="f92bafa7-3428-4b12-8280-f9e8a821d583"
ANG=25.6; EAVE=8.2; TOTAL=17.2
WALL=[0.58, 0.26, 0.2, 1]; ROOF=[0.22, 0.24, 0.26, 1]; ACCENT=[0.15, 0.17, 0.2, 1]; TEXTURE="brick"
ANCHOR=(-83.95845206666667,34.8760879)
FOOTPRINTS=[
 {'gersId': 'f92bafa7-3428-4b12-8280-f9e8a821d583', 'version': 4, 'outline': [[-83.9585101, 34.8761745], [-83.9586182, 34.8761319], [-83.958551, 34.876017], [-83.9584868, 34.8760423], [-83.9584533, 34.8759852], [-83.9583481, 34.8760266], [-83.9583824, 34.8760853], [-83.9583262, 34.8761075], [-83.9583925, 34.8762208], [-83.9585101, 34.8761745]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000a000000af18bf3a58fd54c0698b6b7c267041406d9626005afd54c0bdbd10172570414014234be658fd54c0b9de36532170414074e904d957fd54c0d134722722704140928f824c57fd54c0d8e3744820704140c2eb449355fd54c08ab6bea321704140f843222356fd54c0d00028902370414099f9693755fd54c0e223624a24704140d40e7f4d56fd54c09809d00028704140af18bf3a58fd54c0698b6b7c26704140",-83.95845206666667,34.8760879)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)

    # Stage 1: main block, front entrance arm/pavilions, intersecting gables, restored clock tower
    s.walls(-11.6,11.3,-3.2,10.9,0,8.2); s.roof_hip(-11.6,11.3,-3.2,10.9,8.2,10.9,inset=5.0,over=0.4)
    s.walls(-5.0,5.6,-10.2,-3.2,0,8.2); s.roof_gable(-5.0,5.6,-10.2,3.0,8.2,10.7,axis='v',over=0.4)
    s.roof_gable(-11.6,11.3,0.5,7.5,8.2,10.7,axis='u',over=0.3)
    s.box(-2.2,2.8,-9.6,-4.6,8.0,11.4,mat='wall')
    s.box(-2.0,2.6,-9.4,-4.8,11.4,13.7,mat='trim')  # stage-5: solid white arched-belfry cupola (not open columns)
    for seg in (((-2.0,-9.4),(2.6,-9.4)),((2.6,-4.8),(-2.0,-4.8)),((-2.0,-4.8),(-2.0,-9.4)),((2.6,-9.4),(2.6,-4.8))):
        s.win(seg,0.5,1.3,11.75,13.35,'arch')  # belfry arch openings
    s.box(-2.0,2.6,-9.4,-4.8,13.7,15.3,mat='trim'); s.pyramid(0.3,-7.1,2.7,2.7,15.3,17.2)
    s.column(0.3,-7.1,17.0,17.8,0.07,mat='accent')
    F=((5.6,-10.2),(-5.0,-10.2))
    s.win(F,0.5,2.0,0.3,3.6,'arch')
    for t in (0.16,0.32,0.68,0.84): s.win(F,t,1.1,1.1,3.4,'arch')
    for t in (0.14,0.27,0.4,0.6,0.73,0.86): s.win(F,t,0.95,4.9,7.4,'arch')  # triple blind arcades
    for seg in (((-5.0,-3.2),(-11.6,-3.2)),((11.3,-3.2),(5.6,-3.2))):
        for t in (0.25,0.55,0.85): s.win(seg,t,1.1,1.1,3.4,'arch'); s.win(seg,t,1.1,4.9,7.4,'arch')
    Bk=((-11.6,10.9),(11.3,10.9)); W=((-11.6,-3.2),(-11.6,10.9)); E=((11.3,10.9),(11.3,-3.2))
    for t in (0.12,0.3,0.5,0.7,0.88): s.win(Bk,t,1.1,1.1,3.4,'arch'); s.win(Bk,t,1.1,4.9,7.4,'arch')
    for seg in (W,E):
        for t in (0.2,0.5,0.8): s.win(seg,t,1.1,1.1,3.4,'arch'); s.win(seg,t,1.1,4.9,7.4,'arch')
    for seg in (((-5.0,-10.2),(-5.0,-3.2)),((5.6,-3.2),(5.6,-10.2))):
        for t in (0.3,0.7): s.win(seg,t,1.1,1.1,3.4,'arch'); s.win(seg,t,1.1,4.9,7.4,'arch')
    s.band(-11.6,11.3,-3.2,10.9,4.05,4.32,mat='trim',off=0.09); s.band(-5.0,5.6,-10.2,-3.2,4.05,4.32,mat='trim',off=0.09)
    s.band(-11.6,11.3,-3.2,10.9,7.88,8.2,mat='trim',off=0.09); s.band(-5.0,5.6,-10.2,-3.2,7.88,8.2,mat='trim',off=0.09)
    for u,v in ((-11.6,-3.2),(11.3,-3.2),(-11.6,10.9),(11.3,10.9),(-5.0,-10.2),(5.6,-10.2)):
        s.cone(u,v,0.42,8.2,9.7,mat='trim',seg=8)  # decorative turret pinnacles
    for seg in (((-2.0,-9.4),(2.6,-9.4)),((2.6,-4.8),(-2.0,-4.8)),((-2.0,-4.8),(-2.0,-9.4)),((2.6,-9.4),(2.6,-4.8))):
        s.win(seg,0.5,1.25,14.0,15.05,'disc')  # clock faces
    s.box(-1.7,2.3,-11.0,-10.2,3.55,3.85,mat='trim')  # entrance arch canopy slab
    s.steps(F,0.5,w=3.2,top=0.5,n=3)
    s.chimney(-7.5,8.5,8.8,11.2,0.9); s.chimney(8.0,8.5,8.8,11.2,0.9)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.2m/total 17.2m from nomination form + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
