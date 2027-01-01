#!/usr/bin/env python3
"""Foidel Canyon School (83001332), NW of Oak Creek, Oak Creek, Colorado.
Evidence: Nomination + Photo 1 viewed: one-story rectangular ~25x35ft schoolhouse faces south, uncoursed stone rubble foundation, gable roof eave returns galvanized raised-seam metal, partially enclosed belfry above entrance gable roof square posts (bell gone), red brick chimney behind, full-width shed porch square posts, white clapboard, central paneled door transom 4/4 windows sides 8/8.
MATCH: assumptive nearest: score26.8 dist13.2m, 63m2/10.0x6.3m vs documented 81m2 10.7x7.6m — close; 14m2 candidate is shed-scale rejected. Flagged assumptive.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 0.0deg, W=10.0m D=6.3m centred CU=-0.0 CV=0.0 (footprint extents); front facade +v.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="83001332"; NAME='Foidel Canyon School'; GERS="763dccc7-243e-4c62-8e30-98661c58610e"
ANG=0.0; EAVE=3.5; TOTAL=6.1; W=10.0; D=6.3; CU=-0.0; CV=0.0
WALL=[0.9, 0.88, 0.84, 1]; ROOF=[0.55, 0.56, 0.58, 1]; ACCENT=[0.9, 0.88, 0.82, 1]; TEXTURE='wood'
ANCHOR=(-107.05559,40.3564905)
FOOTPRINTS=[
 {'gersId': '763dccc7-243e-4c62-8e30-98661c58610e', 'version': 4, 'outline': [[-107.055649, 40.356462], [-107.055531, 40.356462], [-107.055531, 40.356519], [-107.055649, 40.356519], [-107.055649, 40.356462]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000087C3D2C08FC35AC02522FC8BA02D4440823AE5D18DC35AC02522FC8BA02D4440823AE5D18DC35AC089B3226AA22D444087C3D2C08FC35AC089B3226AA22D444087C3D2C08FC35AC02522FC8BA02D4440",-107.05559,40.3564905)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((CU-W2,CV+D2),(CU+W2,CV+D2)); Bk=((CU+W2,CV-D2),(CU-W2,CV-D2)); Lf=((CU-W2,CV-D2),(CU-W2,CV+D2)); Rt=((CU+W2,CV+D2),(CU+W2,CV-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(CU-W2,CU+W2,CV-D2,CV+D2,0,EAVE)
    s.roof_gable(CU-W2,CU+W2,CV-D2,CV+D2,EAVE,TOTAL,axis='v',over=0.35)
    # Stage 2: openings/features (bays hand-specified from evidence)
    FB=3; SB=3
    for i,(h0,h1) in enumerate([(0.9, 2.95)]):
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
    s.box(CU-0.6,CU+0.6,CV+D2-1.5,CV+D2-0.4,5.0,6.3,mat='trim')
    s.pyramid(CU,CV+D2-0.95,0.8,0.8,6.3,7.1)
    s.chimney(CU,CV+1.5,5.2,7.0,0.65)
    s.box(CU-W2,CU+W2,CV+D2,CV+D2+1.9,2.8,3.0,mat='roof')
    for u in (CU-W2+0.4,CU,CU+W2-0.4): s.column(u,CV+D2+1.7,0.3,2.8,0.11)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'one-story school+belfry/photo.',photo_credit='NRHP nomination Photos/Text PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
