#!/usr/bin/env python3
"""Morris Carnegie Library (83000943), Nevada and 6th Sts., Morris.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF. 1905 Morris Carnegie Library, one-story rectangular brick (Menominee Hydraulic Press Brick), brick parapet over projecting cornice with modillions and acanthus leaves at four corners, central recessed entrance topped by pediment in cornice and name plate CARNEGIE flanked by two granite columns, front/side windows in groups of threes on slightly recessed plane, upper sash multiple-triangle pattern, relief brick banding/pilasters at corners and entrance sides with Bedford stone capitals/bases, stone water table, now Stevens County Historical Society museum.
MATCH: score 37.0, dist 3.0m, area 613.9m2, margin 23.1, name Stevens County Historical Society & Museum (documented current use). Footprint is larger than 1905 block and includes later museum addition to north; historic block modelled as principal south mass, addition as lower secondary mass, footprint flagged too-big in report. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 35.1deg from east, coordinates in metres about anchor; explicit sub-masses in build().
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="83000943"; NAME="Morris Carnegie Library"; GERS="308ec22e-29e3-4a96-8890-b2f98ba9457c"
ANG=35.1; EAVE=5.9; TOTAL=7.0
WALL=[0.58, 0.34, 0.26, 1]; ROOF=[0.44, 0.4, 0.36, 1]; ACCENT=[0.86, 0.82, 0.74, 1]; TEXTURE="brick"
ANCHOR=(-95.91790077,45.58580559)
FOOTPRINTS=[
 {'gersId': '308ec22e-29e3-4a96-8890-b2f98ba9457c', 'version': 2, 'outline': [[-95.9179473, 45.5857409], [-95.917865, 45.5856595], [-95.9176945, 45.5857439], [-95.9177832, 45.5858316], [-95.917821, 45.5858129], [-95.9178267, 45.5858186], [-95.9177334, 45.5858648], [-95.9178697, 45.5859996], [-95.9180901, 45.5858905], [-95.9180239, 45.585825], [-95.9180719, 45.5858012], [-95.9180193, 45.5857492], [-95.9179472, 45.5857849], [-95.9179176, 45.5857556], [-95.9179473, 45.5857409]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000f000000e53c08a6bffa57c0fdb6cc8ef9ca46402849d74cbefa57c0bd8bf7e3f6ca4640054eb681bbfa57c06e2af7a7f9ca46405e34bff5bcfa57c04f7ba587fcca464040a54a94bdfa57c09789c7eafbca464052f932acbdfa57c0bb31981afcca46409adcde24bcfa57c055f0259efdca464051df8d60befa57c00bbcee0802cb46400292fafcc1fa57c0bf44bc75feca464091dc50e7c0fa57c0f0164850fcca46401a78a4b0c1fa57c091faa188fbca464032a605d4c0fa57c03fd46cd4f9ca46401bdd9ca5bffa57c0cdfee5fffaca46400f1b7629bffa57c074b91c0afaca4640e53c08a6bffa57c0fdb6cc8ef9ca4640",-95.91790077,45.58580559)
T,_th=uv_transform(ANG)
def S(u0,v0,u1,v1): return ((u0,v0),(u1,v1))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-7.0,9.2,-14.8,-2.9,0,EAVE)  # 1905 historic block
    s.box(-7.3,9.5,-15.1,-2.6,EAVE,EAVE+0.65,mat='wall')  # parapet
    s.walls(-6.7,14.4,-2.9,16.2,0,4.9)  # later museum addition (secondary)
    s.box(-6.9,14.6,-3.1,16.4,4.9,5.3,mat='roof')
    # Stage 2: openings/features
    for c in (0.22,0.78):
        for dt in (-0.09,0,0.09):
            s.win(((-7.0,-14.8),(9.2,-14.8)),c+dt,0.95,1.7,4.9)
    for c in (0.35,0.75):
        for dt in (-0.11,0,0.11):
            s.win(((-7.0,-14.8),(-7.0,-2.9)),c+dt,0.9,1.7,4.9)
            s.win(((9.2,-2.9),(9.2,-14.8)),c+dt,0.9,1.7,4.9)
    s.win(((-7.0,-14.8),(9.2,-14.8)),0.5,1.8,0.5,4.2,'door')
    for t in (0.2,0.45,0.7,0.9):
        s.win(((-6.7,16.2),(14.4,16.2)),t,1.2,1.4,3.9)
    # Stage 3: materials/refinement
    s.band(-7.0,9.2,-14.8,-2.9,5.35,5.9,mat='trim',off=0.16)  # projecting cornice
    s.band(-7.0,9.2,-14.8,-2.9,0.55,0.95,mat='trim',off=0.1)  # stone water table
    s.pyramid(1.1,-14.8,2.6,0.6,6.3,TOTAL+0.4,mat='wall')  # entrance pediment
    s.box(-0.9,3.1,-15.25,-14.95,5.55,6.15,mat='trim')  # CARNEGIE name plate, lettering not modelled
    for u in (-0.7,2.9): s.column(u,-15.35,0.5,5.5,0.26,mat='trim')
    for u in (-7.0,9.2): s.box(u-0.35,u+0.35,-15.15,-14.45,0,5.9,mat='accent')
    s.steps(((-7.0,-14.8),(9.2,-14.8)),0.5,w=3.0,top=0.55,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.9m/total 7.0m from nomination form, documented dimensions where given, and photo proportion; Overture height not used as authority.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
