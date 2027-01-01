#!/usr/bin/env python3
"""Healy House (70000164), 912 Harrison Ave., Leadville.
Evidence (text+photos): 1878 wood-frame house originally two stories nine rooms, third floor added 1898 (text also 1888 purchase), simple hipped roof, Victorian unpretentious exterior, two-story wooden porch plain square columns/pilasters cutwork balustrade dentil cornice scroll brackets, second balcony uncovered, east kitchen/barn additions ell south 1958 frame wood siding matching, shutters. Photo 1 viewed: three-story siding house, two-story porch left, bay window front, chimneys, lower east addition.
MATCH: score90 point-in dist0 margin73.5; footprint 17.2x12.4m includes additions/ell.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u=17.2m at -163.3deg, v=12.4m, front at +v unless noted in build.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="70000164"; NAME='Healy House'; GERS="c36baca0-5e9f-44ab-9e91-ec479fff01a5"
ANG=-163.3; EAVE=9.3; TOTAL=11.0; W=17.2; D=12.4
WALL=[0.62, 0.58, 0.5, 1]; ROOF=[0.3, 0.28, 0.27, 1]; ACCENT=[0.9, 0.87, 0.8, 1]; TEXTURE="wood"
ANCHOR=(-106.28891111666667,39.25221186666666)
FOOTPRINTS=[
 {'gersId': 'c36baca0-5e9f-44ab-9e91-ec479fff01a5', 'version': 2, 'outline': [[-106.2888483, 39.2522806], [-106.2890396, 39.2522359], [-106.2889982, 39.252129], [-106.2888612, 39.2521604], [-106.2888869, 39.2522265], [-106.2888325, 39.2522388], [-106.2888483, 39.2522806]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000070000005580947d7c925ac027350fbb4aa04340ee4ff39f7f925ac046b0164449a0434095664ef27e925ac0c4af58c345a0434055c5afb37c925ac053acbfca46a043408aef7a1f7d925ac09f573cf548a0434067614f3b7c925ac022646a5c49a043405580947d7c925ac027350fbb4aa04340",-106.28891111666667,39.25221186666666)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-W2+2,W2,-D2+1,D2-1,0,EAVE)
    s.roof_hip(-W2+2,W2,-D2+1,D2-1,EAVE,TOTAL,3.2,over=0.45)
    s.walls(-W2,-W2+2,-D2,D2-2,0,3.4,mat='wall'); s.roof_gable(-W2,-W2+2,-D2,D2-2,3.4,4.8,axis='v',over=0.3)
    #STAGE2
    for t in (0.2,0.45,0.7,0.9):
        for h in (1.1,4.2,7.3): s.win(((-W2+2,D2-1),(W2,D2-1)),t,0.95,h,h+1.9)
    for seg in (Lf,Rt):
        for t in (0.3,0.65):
            for h in (1.1,4.2,7.3): s.win(seg,t,0.9,h,h+1.9)
    s.win(((-W2+2,D2-1),(W2,D2-1)),0.32,1.15,0.15,2.6,'door')
    #STAGE3
    s.box(1.2,4.6,D2-1,D2+0.5,0.4,3.5,mat='wall'); s.box(1.2,4.6,D2-1,D2+0.5,3.5,3.75,mat='trim')
    s.win(((1.2,D2+0.5),(4.6,D2+0.5)),0.5,2.2,1.0,3.1)
    s.box(-W2+2,-1.5,D2-1,D2+1.3,3.35,3.6,mat='trim'); s.box(-W2+2,-1.5,D2-1,D2+1.3,0.35,0.6,mat='trim')
    for u in (-6,-3.8,-1.7): s.column(u,D2+1.15,0.6,3.35,0.13); s.column(u,D2+1.15,3.6,6.2,0.11)
    s.rail(((-W2+2,D2+1.25),(-1.5,D2+1.25)),3.6,4.5,n=12); s.rail(((-W2+2,D2+1.25),(-1.5,D2+1.25)),0.6,1.5,n=12)
    s.chimney(3,-2,9.5,12.0,0.8,mat='accent'); s.chimney(-4,1,9.5,12.0,0.8,mat='accent')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 9.3/total 11.0m three stories hip inferred; Overture 3.89m rejected.',photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
