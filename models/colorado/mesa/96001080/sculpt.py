#!/usr/bin/env python3
"""Fruita Museum (96001080), 432 E. Aspen, Fruita, Colorado.
Evidence: Section 7 + Photo 1 viewed: Fruita Museum one-story masonry full basement irregular fieldstone/sandstone, main 26x21ft wing, stripped log/plank asphalt roof center north gable, sandstone lugsills/lintels Museum carved, casements steps ramp.
MATCH: assumptive nearest score27 dist13m 168m2; flagged.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at -88.8deg, W=14.9m D=11.2m centred CU=0.0 CV=0.0 (footprint extents); front facade +v.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="96001080"; NAME='Fruita Museum'; GERS="8f2391b0-1663-485d-85de-10de42b07f6e"
ANG=-88.8; EAVE=3.8; TOTAL=6.4; W=14.9; D=11.2; CU=0.0; CV=0.0
WALL=[0.68, 0.56, 0.46, 1]; ROOF=[0.46, 0.42, 0.38, 1]; ACCENT=[0.9, 0.88, 0.82, 1]; TEXTURE='fieldstone'
ANCHOR=(-108.72956175,39.1497185)
FOOTPRINTS=[
 {'gersId': '8f2391b0-1663-485d-85de-10de42b07f6e', 'version': 4, 'outline': [[-108.7296249, 39.1496503], [-108.729495, 39.1496524], [-108.7294986, 39.1497867], [-108.7296285, 39.1497846], [-108.7296249, 39.1496503]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000003AF6A22CB22E5BC0152BB4BD279343401DE6CB0BB02E5BC04BE251CF27934340945EE51AB02E5BC019F0E8352C934340B16EBC3BB22E5BC0E3384B242C9343403AF6A22CB22E5BC0152BB4BD27934340",-108.72956175,39.1497185)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((CU-W2,CV+D2),(CU+W2,CV+D2)); Bk=((CU+W2,CV-D2),(CU-W2,CV-D2)); Lf=((CU-W2,CV-D2),(CU-W2,CV+D2)); Rt=((CU+W2,CV+D2),(CU+W2,CV-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(CU-W2,CU+W2,CV-D2,CV+D2,0,EAVE)
    s.roof_gable(CU-W2,CU+W2,CV-D2,CV+D2,EAVE,TOTAL,axis='u',over=0.35)
    # Stage 2: openings/features (bays hand-specified from evidence)
    FB=3; SB=2
    for i,(h0,h1) in enumerate([(0.9, 3.25)]):
        for j in range(FB):
            t=(j+0.5)/FB
            if i==0 and abs(t-0.5)<0.51/FB: continue
            s.win(F,t,1.05,h0,h1,'rect')
            s.win(Bk,t,1.05,h0,h1,'rect')
        for j in range(SB):
            t=(j+0.5)/SB
            s.win(Lf,t,1.05,h0,h1,'rect')
            s.win(Rt,t,1.05,h0,h1,'rect')
    s.win(F,0.5,1.4,0.15,2.6,'door')
    # Stage 3: materials/refinement
    s.band(CU-W2,CU+W2,CV-D2,CV+D2,0.0,0.55,mat='trim',off=0.07)
    s.box(CU-2.4,CU+2.4,CV+D2-1.6,CV+D2+0.4,3.8,5.8,mat='wall')
    s.roof_gable(CU-2.4,CU+2.4,CV+D2-1.6,CV+D2+0.4,5.8,7.2,axis='v',over=0.2)
    s.steps(F,0.5,w=2.6,top=0.9,n=5)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Overture 3.38m ~eave; ridge form.',photo_credit='NRHP nomination Photos/Text PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
