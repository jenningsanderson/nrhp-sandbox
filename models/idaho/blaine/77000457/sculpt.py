#!/usr/bin/env python3
"""Emmanuel Episcopal Church (77000457), 101 2nd Ave., S., Hailey, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-2).
Brick Gothic parish church on raised local-stone foundation, steep gabled roof, bellcote terminating in Celtic cross, stained-glass lancet windows in pairs, Gothic arched entry up steps, corbelled chimney, front gable cross. Photo: front view from northwest. Later parish hall addition demoted.
MATCH: Point-in-footprint score 90 area 394m2 including hall addition; nave modelled at scale inset, hall demoted lower east. Merged-footprint flag.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 29deg.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="77000457"; NAME='Emmanuel Episcopal Church'; GERS="0d55ec7c-2911-4cbc-8546-4751b17d6f9c"
ANG=29; EAVE=5.4; TOTAL=9.2
x0,x1,y0,y1=(-5.5, 5.5, -9, 8.9)
WALL=[0.55, 0.28, 0.2, 1]; ROOF=[0.4, 0.36, 0.33, 1]; ACCENT=[0.85, 0.8, 0.7, 1]; TEXTURE="brick"
ANCHOR=(-114.3132070375,43.520253124999996)
FOOTPRINTS=[
 {'gersId': '0d55ec7c-2911-4cbc-8546-4751b17d6f9c', 'version': 5, 'outline': [[-114.3132851, 43.5203033], [-114.3134039, 43.5202551], [-114.3132951, 43.520114], [-114.3131727, 43.5201637], [-114.3132124, 43.5202153], [-114.3129809, 43.5203091], [-114.3130355, 43.5203799], [-114.3132707, 43.5202846], [-114.3132851, 43.5203033]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000beb4f2dc0c945cc01dc06c4c99c24540163c3bcf0e945cc0e20918b897c24540d01fe4060d945cc08b18761893c24540002082050b945cc07e0860b994c24540e8ac05ac0b945cc07d303a6a96c2454073710ae107945cc0d527147d99c245402bbf0cc608945cc075fffdce9bc24540e2d28ca00c945cc064ce8eaf98c24540beb4f2dc0c945cc01dc06c4c99c24540",-114.3132070375,43.520253124999996)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(x0,x1,y0,y1,0,EAVE)
    s.roof_gable(x0,x1,y0,y1,EAVE,TOTAL,axis='v',over=0.45)
    s.walls(5.5,15,-7,6,0,3.6,mat='accent'); s.roof_gable(5.5,15,-7,6,3.6,5.6,axis='v',over=0.4)
    s.win(((-5.5,8.9),(5.5,8.9)),0.5,1.5,0.3,3.4,'gothic')
    s.win(((-5.5,8.9),(5.5,8.9)),0.5,0.8,4.4,6.2,'gothic')
    for seg in (((-5.5,8.9),(-5.5,-9)),((5.5,-9),(5.5,8.9))):
     for t in (0.2,0.45,0.7,0.9): s.win(seg,t,0.95,1.7,4.5,'gothic')
    s.walls(-1.1,1.1,7.6,9.1,EAVE,10.6)
    s.pyramid(0,8.35,1.55,1.55,10.6,12.3)
    s.box(-0.09,0.09,8.26,8.44,12.2,13.15,mat='trim')
    s.box(-0.42,0.42,8.27,8.43,12.75,12.92,mat='trim')
    s.steps(((-5.5,8.9),(5.5,8.9)),0.5,2.6,0.7,4)
    s.chimney(-4.2,5.5,6.4,8.8,0.75)
    s.band(x0,x1,y0,y1,0,0.9,mat='accent')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.4m/total 9.2m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
