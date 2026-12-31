#!/usr/bin/env python3
"""Mayer Apartments (89000860), Central Ave. SW of Ash St., Mayer.
Evidence: c1902 Mayer Apartments: two identical separate 1-story red-brick buildings, each 38x27 ft with three apartments, three front entry doors each, side/rear exit doors, segmental-arch openings, 1/1 double-hung windows, transoms, decorative brick parapet trim, flat built-up roofs, stone rubble foundations, doors 30in above grade. Photo p.1 viewed.
MATCH: nearest 33.8, 6.2m, 182m2 L outline = two 38x27ft buildings merged/stepped in one footprint; modelled as two stepped blocks inside outline. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 160deg from east; openings placed on modelled sub-block walls, never bbox.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="89000860"; NAME='Mayer Apartments'; GERS="b701eaa4-1de5-449f-94c9-d549b3ff29d5"
ANG=160; EAVE=4.4; TOTAL=5.1
WALL=[0.54, 0.27, 0.2, 1]; ROOF=[0.3, 0.28, 0.26, 1]; ACCENT=[0.9, 0.85, 0.74, 1]; TEXTURE="brick"
ANCHOR=(-112.23428701666667,34.3983297)
FOOTPRINTS=[{'gersId': 'b701eaa4-1de5-449f-94c9-d549b3ff29d5', 'version': 1, 'outline': [[-112.2343134, 34.398347], [-112.2343011, 34.3983742], [-112.2343868, 34.3984005], [-112.2344223, 34.398322], [-112.2341608, 34.3982416], [-112.2341377, 34.3982929], [-112.2343134, 34.398347]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000ef80a1fdfe0e5cc0d8bad408fd324140ad7a0acafe0e5cc0fb4800edfd3241404d277e31000f5cc0e31a9fc9fe32414000fd63c6000f5cc07fa31d37fc3241405580947dfc0e5cc00ff4ab94f9324140af10b11cfc0e5cc050dd0143fb324140ef80a1fdfe0e5cc0d8bad408fd324140",-112.23428701666667,34.3983297)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-14.2,-2.8,-0.9,5.1,0,EAVE); s.box(-14.2,-2.8,-0.9,5.1,EAVE,EAVE+0.16,mat='roof'); s.walls(-14.2,-2.8,-0.9,5.1,EAVE,TOTAL,mat='wall')
    s.walls(0.2,11.4,-4.2,3.6,0,EAVE); s.box(0.2,11.4,-4.2,3.6,EAVE,EAVE+0.16,mat='roof'); s.walls(0.2,11.4,-4.2,3.6,EAVE,TOTAL,mat='wall')
    FA=((-14.2,-0.9),(-2.8,-0.9)); FB=((0.2,-4.2),(11.4,-4.2))
    for seg in (FA,FB):
        for t in (0.2,0.5,0.8):
            s.win(seg,t,1.0,0.75,3.15,'arch'); s.win(seg,t,0.95,0.8,2.95,'door')
        for t in (0.35,0.65): s.win(seg,t,0.9,1.3,3.1,'arch')
    BA=((-2.8,5.1),(-14.2,5.1)); BB=((11.4,3.6),(0.2,3.6))
    for seg in (BA,BB):
        for t in (0.25,0.5,0.75): s.win(seg,t,0.9,1.3,3.1,'arch')
    s.band(-14.2,-2.8,-0.9,5.1,4.05,4.4,mat='trim',off=0.1); s.band(0.2,11.4,-4.2,3.6,4.05,4.4,mat='trim',off=0.1)
    for seg in (FA,FB):
        for t in (0.2,0.5,0.8): s.steps(seg,t,w=1.5,top=0.8,n=3)
    s.chimney(-11,2.2,4.4,5.6,0.55); s.chimney(-5.5,2.2,4.4,5.6,0.55)
    s.chimney(3.2,-0.2,4.4,5.6,0.55); s.chimney(8.6,-0.2,4.4,5.6,0.55)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.4m/total 5.1m from nomination stories/dimensions + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
