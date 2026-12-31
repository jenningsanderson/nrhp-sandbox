#!/usr/bin/env python3
"""Wakefield Town Hall and Opera House (07000550), 2 High St., Wakefield.
Evidence: text+photos. 1895 brick Romanesque town hall/opera house, 46x78ft 2-story hip-roof block on above-grade basement, faces west, 75ft square pyramid-roofed stair/bell/clock tower projecting slightly at SW corner with wall gables, belfry openings + clock faces + finial, large gabled dormers centered N/W/S with louvered lunettes, brick chimneys by S and N dormers, deep gable entry porch on granite Corinthian columns over recessed center entries under semicircular arch, large semicircular-arch tripartite window left of entry, triple window above porch, round-headed 2nd-story windows, segmental basement windows, belt/string courses, paired eave brackets. 1999 connector north (in footprint north protrusion) modelled low. Photos 1/3 viewed.
MATCH confident: 72144f9d-4e71-4899-8659-deb790809e0c v2 score 107.6 dist 0.0m area 498.3m2 name=Wakefield Town Hall evidence=['point-in-footprint', 'dist 0.0m', "name-sim 0.70 'Wakefield Town Hall'"]. Overture 2026-12-16.0. Anchor = primary footprint ring vertex-mean, never NRHP point [-71.03001540599996, 43.55406286700003].
Frame: u at 0deg from east, v 90deg CCW; explicit dimensions in build(), no generator."""
import math, sys
from pathlib import Path
REF="07000550"; NAME="Wakefield Town Hall and Opera House"; GERS="72144f9d-4e71-4899-8659-deb790809e0c"
ANG=0; EAVE=10.5; TOTAL=22.9
WALL=[0.5, 0.27, 0.2, 1]; ROOF=[0.32, 0.32, 0.35, 1]; ACCENT=[0.78, 0.72, 0.62, 1]; TEXTURE="brick"
ANCHOR=(-71.0301108125, 43.554095525)
FOOTPRINTS=[{'gersId': '72144f9d-4e71-4899-8659-deb790809e0c', 'version': 2, 'outline': [[-71.0299473, 43.5539833], [-71.0299609, 43.5541158], [-71.0300201, 43.5541126], [-71.0300285, 43.5541943], [-71.0302038, 43.5541848], [-71.0301956, 43.5541055], [-71.0302721, 43.5541014], [-71.0302582, 43.5539665], [-71.0299473, 43.5539833]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000009000000a08614a8eac151c0dc03beece8c64540296a1fe1eac151c033993b44edc6454040ee6cd9ebc151c099a66329edc64540ab5ca8fcebc151c09710bdd6efc64540c14debdbeec151c05cf80b87efc64540eb9e86b9eec151c05184d4edecc64540cdde63faefc151c07bd56fcbecc64540e5db16c0efc151c0304ad05fe8c64540a08614a8eac151c0dc03beece8c64540",-71.0301108125,43.554095525)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)

    s.walls(-12.5,12.8,-13.5,1.5,0,10.5)  # main block, west facade u=-12.5
    s.roof_hip(-12.5,12.8,-13.5,1.5,10.5,13.6,6.5,over=0.4)
    s.walls(-13.1,-7.6,-13.9,-8.4,0,16.8)  # SW tower, inset/projecting
    s.pyramid(-10.35,-11.15,2.95,2.95,16.8,22.3)
    s.walls(-6.5,6.0,1.5,9.5,0,6.5)  # 1999 north connector (footprint protrusion)
    s.roof_hip(-6.5,6.0,1.5,9.5,6.5,8.2,3.5,over=0.3)

    W=((-12.5,1.5),(-12.5,-13.5))  # west facade N->S, tower at S end
    s.win(W,0.42,2.6,1.2,5.2,'arch')  # semicircular entry arch
    s.win(W,0.42,1.7,1.0,3.9,'door')
    s.win(W,0.16,2.4,1.4,5.0,'arch')  # tripartite arch window N of entry
    for t in (0.16,0.42): s.win(W,t,1.7,6.2,8.6,'arch')
    S=((12.8,-13.5),(-12.5,-13.5)); N=((-12.5,1.5),(12.8,1.5)); E=((12.8,1.5),(12.8,-13.5))
    for t in (0.14,0.3,0.5,0.68,0.86):
        s.win(S,t,1.05,6.3,8.9,'arch'); s.win(S,t,1.05,2.6,5.2)
        s.win(N,t,1.05,6.3,8.9,'arch'); s.win(N,t,1.05,2.6,5.2)
    for t in (0.18,0.42,0.66,0.88): s.win(S,t,0.95,0.5,1.9,'arch')
    for t in (0.22,0.5,0.78):
        s.win(E,t,1.05,6.3,8.9); s.win(E,t,0.95,0.5,1.9,'arch')
    s.win(E,0.5,1.2,2.2,5.0,'door')
    TW=((-13.1,-8.4),(-13.1,-13.9)); TS=((-7.6,-13.9),(-13.1,-13.9))
    for seg in (TW,TS):
        for t in (0.35,0.65): s.win(seg,t,0.65,3.0,9.5,'arch')
        s.win(seg,0.5,1.7,12.6,14.6,'arch')  # belfry opening
        s.win(seg,0.5,1.5,14.9,16.4,'disc')  # clock face

    s.dormer(-2.0,-11.6,'S',10.1,w=4.6,h=2.6,depth=3.2)  # south dormer
    s.dormer(-2.0,0.2,'N',10.1,w=4.6,h=2.6,depth=3.2)  # north dormer
    s.dormer(-11.2,-4.2,'W',10.1,w=4.2,h=2.6,depth=3.0)  # west dormer
    s.box(-14.6,-12.5,-8.6,-3.4,5.4,5.7,mat='accent')  # entry porch entablature
    s.roof_gable(-14.6,-12.5,-8.6,-3.4,5.7,7.4,axis='u',over=0.2)
    for v in (-8.2,-3.8): s.column(-14.3,v,1.0,5.4,0.24)
    s.steps(((-14.6,-8.6),(-14.6,-3.4)),0.5,w=3.2,top=1.0,n=4)
    s.chimney(-6.2,-11.8,11.4,14.6,0.9,mat='wall'); s.chimney(3.0,-0.2,11.4,14.6,0.9,mat='wall')
    s.cone(-10.35,-11.15,0.16,22.3,23.1,mat='accent',seg=8)  # finial
    s.band(-12.5,12.8,-13.5,1.5,2.15,2.45,mat='accent',off=0.09)
    s.band(-12.5,12.8,-13.5,1.5,5.75,6.05,mat='accent',off=0.09)
    s.band(-12.5,12.8,-13.5,1.5,10.05,10.5,mat='accent',off=0.12)
    s.brackets(((-12.5,-13.9),(12.8,-13.9)),10.05,n=16)

    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 10.5m; total 22.9m = documented 75ft tower; main ridge 13.6m.",photo_credit="NRHP nomination (see README evidence)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
