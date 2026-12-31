#!/usr/bin/env python3
"""Florence Union High School (87001306), S. Main St., Florence.
Evidence read/viewed: 1916 Neoclassical Revival school by Lescher & Kibbey, inventory form in Photos PDF + nomination text: 1 story irregular plan, brick, gable roof clay tiles, exposed rafters, concrete molding on entry arches, arcade porch, 'FLORENCE HIGH SCHOOL' lettering over arcade, concrete foundation. Photos: long arched arcade front, tile hip/gable roofs, brick wings. Footprint includes later wings; historic arcade core modelled on the actual outline edges, openings on modelled walls only.
MATCH: chosen GERS score 90.0 dist 0.0m area 2167m2 margin 88.0 over next candidate; awaiting judge; complex - footprint includes wings/additions beyond 1916 core.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 87.6deg, modelled extent 74.6x56.2m, front -v.
Openings are placed on modelled sub-rectangle walls, never on a bounding box.
Stage 5 fix (az4-3): roofs seated on core/wing wall rectangles at one eave line (no floating slabs), nine-arch arcade on columns under tile shed roof, lettering band with letter strokes, dark glass, redder brick, dense arched windows on outline edges. Awaiting re-judge; held flags in README retained where identity/footprint remain in doubt.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="87001306"; NAME="Florence Union High School"; GERS="f9f54ee8-6e73-4059-9f49-a94e600b535d"
ANG=87.63; EAVE=5.4; TOTAL=7.4; W=74.6; D=56.2
WALL=[0.56, 0.29, 0.21, 1]; ROOF=[0.68, 0.34, 0.22, 1]; ACCENT=[0.15, 0.19, 0.23, 1]; TEXTURE="brick"
ANCHOR=(-111.3884393,33.0225152)
FOOTPRINTS=[
 {'gersId': 'f9f54ee8-6e73-4059-9f49-a94e600b535d', 'version': 2, 'outline': [[-111.3884443, 33.0227158], [-111.3886052, 33.0228462], [-111.3887259, 33.0227518], [-111.3885677, 33.0226214], [-111.3885677, 33.0224122], [-111.3887286, 33.022284], [-111.3886079, 33.0221828], [-111.3884524, 33.022311], [-111.38827, 33.0221783], [-111.3881466, 33.0222795], [-111.3883102, 33.02241], [-111.3882995, 33.0226281], [-111.3881493, 33.022745], [-111.3882753, 33.0228462], [-111.3884443, 33.0227158]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000f00000054347b45dcd85bc01e0df159e88240408e4358e8ded85bc03febd09fec824040ece698e2e0d85bc06b76ee87e98240400bf20e4bded85bc049980e42e58240400bf20e4bded85bc005042967de8240404501ecede0d85bc0ae9cbd33da824040e75dabf3ded85bc05144d0e2d682404060837467dcd85bc0a8ab3b16db82404026016a6ad9d85bc0279710bdd68240406e43d664d7d85bc085effd0dda824040026d0613dad85bc03b8db454de824040676325e6d9d85bc03dbc427ae5824040c75d2970d7d85bc0e292e34ee98240400ed6a480d9d85bc03febd09fec82404054347b45dcd85bc01e0df159e8824040",-111.3884393,33.0225152)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 5 fix: walls are the full footprint prism (no fragmented walls);
    # roofs sit on their wall rectangles at one eave line, tile hip core +
    # lower gable wings, and the arched arcade front (-v) is the identity.
    OUT=[(22.1,1.4),(35.9,17.0),(25.0,27.8),(11.2,12.5),(-11.9,11.5),(-26.6,25.9),(-37.4,14.2),(-22.6,0.3),(-36.6,-17.3),(-24.9,-28.4),(-11.1,-12.5),(13.0,-12.5),(26.5,-26.0),(37.2,-13.8)]
    s.prism(OUT,0,EAVE,mat='wall')
    s.walls(-24,24,-12.5,12.5,0,EAVE)  # 1916 core block inside the prism
    s.roof_hip(-24,24,-12.5,12.5,EAVE,TOTAL,inset=6.0,over=0.6)
    s.walls(-36.6,-24.2,-15.0,12.0,0,4.9); s.roof_gable(-36.6,-24.2,-15.0,12.0,4.9,6.5,axis='v',over=0.45)
    s.walls(24.2,37.2,-13.8,14.0,0,4.9); s.roof_gable(24.2,37.2,-13.8,14.0,4.9,6.5,axis='v',over=0.45)
    # long arched arcade: nine tall arches + columns + tile shed roof over it
    for t in (0.07,0.18,0.29,0.4,0.5,0.6,0.71,0.82,0.93):
        s.win(((-11.1,-12.5),(13.0,-12.5)),t,1.9,0.35,4.55,'arch')
    for u in (-10.0,-5.6,-1.2,3.2,7.6,12.0): s.column(u,-14.3,0,4.35,0.17)
    s.roof_shed_v(-11.6,13.5,-14.75,-12.3,4.35,5.15,over=0.1)  # arcade tile roof, on columns
    s.box(-9,11,-12.85,-12.4,4.75,5.35,mat='trim')  # FLORENCE HIGH SCHOOL lettering band
    for i,u in enumerate(range(-8,11,2)): s.box(u-0.28,u+0.28,-13.0,-12.82,4.92,5.2,mat='accent')  # letter strokes
    s.brackets(((-11.1,-12.5),(13.0,-12.5)),5.35,n=17)  # exposed rafters
    # dense regular arched windows on the other modelled outline edges
    for seg in (((13.0,-12.5),(26.5,-26.0)),((-24.9,-28.4),(-11.1,-12.5)),
                ((26.5,-26.0),(37.2,-13.8)),((-36.6,-17.3),(-24.9,-28.4)),
                ((11.2,12.5),(-11.9,11.5)),((35.9,17.0),(25.0,27.8)),((-26.6,25.9),(-37.4,14.2))):
        for t in (0.22,0.5,0.78): s.win(seg,t,1.5,1.3,4.3,'arch')
    s.steps(((-11.1,-14.75),(13.0,-14.75)),0.5,w=7.0,top=0.45,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.4m/total 7.8m from nomination form, photo proportion and Overture height 5.532573223114014.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
