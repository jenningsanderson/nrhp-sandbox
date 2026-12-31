#!/usr/bin/env python3
"""Hall Memorial Library (78000217), Park St., Northfield.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (see README for digitization).
Hall Memorial Library 1887 Romanesque: cut-stone foundation, brick, slate roof gable north/hip south, off-center gable-front west projection tripartite stained-glass round arches voussoirs/engaged columns, corner buttresses, patterned brick peak, double-leaf door segmental arch on projection south side, north gable wall dormer, terra-cotta panel, corbelled brick chimney, large round-arched south openings, stone coping/sill, copper cresting. Photo 1 viewed.
MATCH: Top e969a043 score39.7 name-sim 1.00 Hall Memorial Library, 25.3m; REJECTED nearer 96be82d9 2389m2 unnamed (school-scale). Confident by exact name.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at -33deg.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="78000217"; NAME="Hall Memorial Library"; GERS="e969a043-b396-43c1-8000-6d74eeb2a197"
ANG=-33; EAVE=6.0; TOTAL=10.5
WALL=[0.5, 0.3, 0.25, 1]; ROOF=[0.3, 0.32, 0.36, 1]; ACCENT=[0.6, 0.55, 0.48, 1]; TEXTURE="brick"
ANCHOR=(-71.592602613,43.442052893)
FOOTPRINTS=[{'gersId': 'e969a043-b396-43c1-8000-6d74eeb2a197', 'version': 2, 'outline': [[-71.5928126, 43.4421024], [-71.5926356, 43.4420187], [-71.5926839, 43.4419651], [-71.5925914, 43.4419252], [-71.5925471, 43.4419719], [-71.5924572, 43.4419272], [-71.5923969, 43.4419914], [-71.5924881, 43.4420372], [-71.5924666, 43.4420596], [-71.5925484, 43.4421083], [-71.5925726, 43.4420849], [-71.592645, 43.4421219], [-71.5926235, 43.4421433], [-71.5927496, 43.4422017], [-71.5928207, 43.4421346], [-71.5928126, 43.4421024]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000010000000086a42a4f0e551c0d7bdbacf96b84540801cdebdede551c0375c9a1194b8454068d77388eee551c0973cf94f92b8454004b97a04ede551c09ea3440191b84540bdf5ab4aece551c02020048992b84540e7919ad1eae551c03f9b0b1291b845401df0afd4e9e551c07f0e982c93b845403a313553ebe551c0c6cecaac94b845403abe07f9eae551c00171b26895b8454004d31f50ece551c024e5380197b845405d60a0b5ece551c018c7ed3c96b84540d4484be5ede551c035ac4e7397b84540d4d51d8bede551c0a0d2d22698b84540e5ad049cefe551c028deb7109ab8454014b93bc6f0e551c00cb7d7dd97b84540086a42a4f0e551c0d7bdbacf96b84540",-71.592602613,43.442052893)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=-19.7,17.6,-11.7,7.5
F=((-19.7,7.5),(0.3,7.5))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage-5: ONE compact main block in west segment of merged outline;
    # separate 15.6m east wing deleted (merged footprint excess left empty).
    # Composite roof: gable at north (west, -u) end, hip at south (east) end.
    s.walls(-16,2,-5,7.5,0,6)
    s.roof_gable(-16,-1,-5,7.5,6,10.5,axis='u',over=0.35)
    s.roof_hip(-3,2,-5,7.5,6,10.2,2.4,over=0.3)
    s.walls(-11,-5,7.5,9.3,0,7.2); s.roof_gable(-11,-5,7.5,9.3,7.2,10.8,axis='v',over=0.25)
    for t in (0.3,0.5,0.7): s.win(((-11,9.3),(-5,9.3)),t,1.15,2.2,6.4,'arch')
    s.win(((-5,9.3),(-5,7.5)),0.5,1.4,0.5,3.4,'arch')
    F2=((-16,7.5),(2,7.5))
    for t in (0.1,0.24,0.76,0.9): s.win(F2,t,1.4,1.6,4.8,'arch')  # denser regular front fenestration
    for t in (0.18,0.42,0.66,0.88): s.win(((2,-5),(-16,-5)),t,1.6,1.3,4.9,'arch')  # large round-arched south openings
    for t in (0.3,0.7): s.win(((-16,-5),(-16,7.5)),t,1.3,1.6,4.6,'arch')
    s.box(-8.9,-7.1,9.3,9.48,6.9,8.1,mat='accent')  # terra-cotta panel over tripartite window
    # north gable wall dormer on west gable face
    s.walls(-16.9,-16,0.4,2.1,4.6,7.4); s.roof_gable(-16.9,-16,0.4,2.1,7.4,8.5,axis='u',over=0.15)
    s.win(((-16.9,0.4),(-16.9,2.1)),0.5,0.85,5.1,6.9,'arch')
    s.rail(((-14.5,1.25),(-0.5,1.25)),10.45,11.05,n=15)  # copper cresting along ridge
    for uu in (-14.5,-7.5,-0.5): s.cone(uu,1.25,0.16,11.0,11.6,seg=8)
    s.band(-16,2,-5,7.5,1.25,1.5,mat='accent',off=0.1)  # stone sill course
    s.band(-16,2,-5,7.5,5.75,6.05,mat='accent',off=0.12)  # stone coping/eave course
    s.chimney(-14.5,5.5,8.0,12.6,1.5,mat='wall')
    s.box(-15.45,-13.55,4.55,6.45,11.5,12.0,mat='wall')  # corbelled chimney cap
    for u in (-11.2,-4.8): s.box(u-0.35,u+0.35,8.9,9.5,0,5.5,mat='accent')
    s.band(-16,2,-5,7.5,0,0.7,mat='accent',off=0.09)
    s.steps(((-5,9.3),(-5,7.5)),0.5,w=1.8,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.0m/total 10.5m from nomination form, stated dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
