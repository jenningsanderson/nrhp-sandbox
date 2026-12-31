#!/usr/bin/env python3
"""St. James Episcopal Church (77000460), 305 N. 3rd, East, Mountain Home, Idaho.
Evidence read/viewed: NPS nomination Section 7 + photos (see README).
1895 Gothic English-country brick church: abbreviated buttresses, lancet stained-glass windows, inset open belfry, fish-scale shingles in vestibule/nave gables and belfry, apse with memorial window. Photo viewed: side from north, steep nave roof, five lancets, small belfry near east end, buttresses between bays.
MATCH: Top candidate score 57.3, exact name 'St James Episcopal Church', 7.7 m, but 414 m2/29.4x14.1 m is merged with later parish fabric; historic nave modelled at documented/photo scale inset within it (footprint_problem: merged), additions demoted/omitted. Rejected 1856 m2 unnamed block west.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 30deg.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="77000460"; NAME='St. James Episcopal Church'; GERS="e46d9159-7ce3-47b7-ba4d-feebf2172e8a"
ANG=30; EAVE=4.3; TOTAL=9.2; W=21.0; D=9.5
WALL=[0.55, 0.32, 0.24, 1]; ROOF=[0.3, 0.26, 0.24, 1]; ACCENT=[0.78, 0.7, 0.58, 1]; TEXTURE="brick"
ANCHOR=(-115.6939918,43.1334766)
FOOTPRINTS=[
 {'gersId': 'e46d9159-7ce3-47b7-ba4d-feebf2172e8a', 'version': 2, 'outline': [[-115.6939017, 43.1335739], [-115.6942148, 43.1334405], [-115.6941269, 43.1333306], [-115.6938138, 43.133464], [-115.6939017, 43.1335739]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000e208ade268ec5cc0b20c16f3189145408c99e9036eec5cc01fbb0b941491454087b13b936cec5cc02d4723fa10914540dd20ff7167ec5cc0bf982d5915914540e208ade268ec5cc0b20c16f318914540",-115.6939918,43.1334766)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
def build():
    s=UVSculptor(PTS,T,_th)
    CX=-2.0
    s.walls(CX-W2,CX+W2,-D2,D2,0,EAVE)
    s.roof_gable(CX-W2,CX+W2,-D2,D2,EAVE,7.6,axis='u',over=0.4)
    s.walls(CX+W2,CX+W2+3.2,-2.6,2.6,0,3.6)
    s.roof_gable(CX+W2,CX+W2+3.2,-2.6,2.6,3.6,5.6,axis='u',over=0.3)
    s.cyl(CX-W2,0,3.4,0,3.9)
    s.cone(CX-W2,0,3.7,3.9,6.2,seg=10)
    # openings/features
    for i in range(5):
        u=CX-7.6+i*3.8
        s.win(((-14,-D2),(14,-D2)),(u+14)/28,0.95,1.15,3.65,'gothic')
        s.win(((-14,D2),(14,D2)),(u+14)/28,0.95,1.15,3.65,'gothic')
    s.win(((CX+W2+3.2,-2.6),(CX+W2+3.2,2.6)),0.5,1.5,0.2,2.9,'gothic')
    s.win(((CX-W2-3.35,-1.2),(CX-W2-3.35,1.2)),0.5,1.1,1.2,3.4,'gothic')
    # refinement
    for i in range(6):
        u=CX-9.5+i*3.8
        s.box(u-0.32,u+0.32,-D2-0.55,-D2+0.1,0,3.1,mat='wall')
        s.box(u-0.32,u+0.32,D2-0.1,D2+0.55,0,3.1,mat='wall')
    s.walls(CX+W2-1.5,CX+W2+0.3,-1.05,1.05,5.4,7.7)
    s.pyramid(CX+W2-0.6,0,1.25,1.25,7.7,9.2)
    s.box(CX+W2-0.68,CX+W2-0.52,-0.08,0.08,9.2,9.75,mat='accent')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.3m/total 9.2m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
