#!/usr/bin/env python3
"""Gadsden Hotel (76000371), 1046 G. Ave., Douglas.
Evidence read/viewed: 5-story (plus basement) Gadsden Hotel, Trost & Trost, light masonry block on corner of 11th & G Ave, front faces east, regular upper window bays, ground-floor storefronts with awning/marquee, parapet cornice, rooftop HOTEL GADSDEN sign. Photos 1-3 viewed.
MATCH: Named 'The Gadsden Hotel' score 50.8 dist 10.9m area 1406.9m2; modelled main block within L-shaped footprint. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 38.0m at -0.3deg, v depth 36.0m, modelled block offset (-0.9,2.0) within footprint; openings sit on modelled walls.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="76000371"; NAME='Gadsden Hotel'; GERS="0f49b7b6-704a-41b5-bd9a-57a34dc03fdd"
ANG=-0.3; EAVE=16.2; TOTAL=17.6; W=38.0; D=36.0; OX=-0.9; OY=2.0
WALL=[0.86, 0.8, 0.7, 1]; ROOF=[0.45, 0.42, 0.4, 1]; ACCENT=[0.35, 0.3, 0.26, 1]; TEXTURE="stucco"
ANCHOR=(-109.55492179,31.34521864)
FOOTPRINTS=[
 {'gersId': '0f49b7b6-704a-41b5-bd9a-57a34dc03fdd', 'version': 1, 'outline': [[-109.5551512, 31.3450528], [-109.5547143, 31.3450508], [-109.5547135, 31.3451929], [-109.5549904, 31.3451942], [-109.5549898, 31.3452912], [-109.5547188, 31.34529], [-109.554718, 31.3454206], [-109.5551489, 31.3454225], [-109.5551512, 31.3450528]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000090000007315e69887635bc0ab645b6155583f40e847687080635bc06975cd3f55583f4095490d6d80635bc0b84fd88f5e583f40036674f684635bc0d6c4a7a55e583f404527f0f384635bc0ba980b0165583f407d1e488380635bc0c6a2e9ec64583f402920ed7f80635bc05d5d047c6d583f40447a408f87635bc075cde49b6d583f407315e69887635bc0ab645b6155583f40",-109.55492179,31.34521864)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2+OX,D2+OY),(W2+OX,D2+OY)); Bk=((W2+OX,-D2+OY),(-W2+OX,-D2+OY))
Lf=((-W2+OX,-D2+OY),(-W2+OX,D2+OY)); Rt=((W2+OX,D2+OY),(W2+OX,-D2+OY))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    # stage 5: U-plan per footprint polygon (notch u>-6.5, v-2.7..8.0 open to east);
    # main floor square, upper floors U-shaped per nomination
    s.walls(-21.7,19.8,-18.4,-2.7,0,EAVE)   # south wing
    s.walls(-21.7,19.3,8.0,22.4,0,EAVE)     # north wing
    s.walls(-21.7,-6.5,-2.7,8.0,0,EAVE)     # west spine
    s.box(-20.7,18.8,-17.4,-3.7,EAVE,EAVE+0.35,mat='roof')
    s.box(-20.7,18.3,9.0,21.4,EAVE,EAVE+0.35,mat='roof')
    s.box(-20.7,-7.5,-1.7,7.0,EAVE,EAVE+0.35,mat='roof')
    # Stage 2: openings/features on modelled walls
    # openings only on modelled wing walls: outer faces + courtyard faces of the U
    outer=[((-21.7,-18.4),(19.8,-18.4)),((19.8,-18.4),(19.8,-2.7)),((-6.5,-2.7),(19.8,-2.7)),
           ((-6.5,8.0),(-6.5,-2.7)),((19.3,8.0),(-6.5,8.0)),((19.3,22.4),(19.3,8.0)),
           ((-21.7,22.4),(19.3,22.4)),((-21.7,-18.4),(-21.7,22.4))]
    for fl in range(4):
        z0=4.6+fl*2.95
        for seg in outer:
            n=max(2,int(((seg[1][0]-seg[0][0])**2+(seg[1][1]-seg[0][1])**2)**0.5/4.6))
            for i in range(n): s.win(seg,(i+0.5)/n,1.05,z0,z0+1.85)
    for seg in (((19.8,-18.4),(19.8,-2.7)),((19.3,22.4),(19.3,8.0)),((-21.7,-18.4),(19.8,-18.4))):
        for t in (0.2,0.5,0.8): s.win(seg,t,2.2,0.35,3.4)
    s.win(((19.8,-18.4),(19.8,-2.7)),0.5,2.0,0.2,3.4,'door')  # east front entry
    # Stage 3: materials/refinement (porches attached, documented features only)
    for (a,b,c,d) in ((-21.7,19.8,-18.4,-2.7),(-21.7,19.3,8.0,22.4),(-21.7,-6.5,-2.7,8.0)):
        s.band(a,b,c,d,EAVE-0.75,EAVE+0.25,mat='trim',off=0.16)
        s.band(a,b,c,d,3.85,4.25,mat='trim',off=0.12)
    # marquee/awning on east fronts of both wings + corner, rooftop sign (lettering not modelled)
    s.box(19.8,21.9,-17.5,-3.5,3.55,3.85,mat='accent')
    s.box(19.3,21.4,9.0,21.5,3.55,3.85,mat='accent')
    s.box(12.0,19.3,22.4,24.4,3.55,3.85,mat='accent')
    s.box(11.0,18.5,15.0,15.5,EAVE+0.35,TOTAL+1.6,mat='accent')
    for u in (12.0,17.5): s.column(u,15.25,EAVE,TOTAL+1.6,0.09,mat='accent')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 16.2m/total 17.6m from nomination form + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
