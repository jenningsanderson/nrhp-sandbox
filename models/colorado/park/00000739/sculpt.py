#!/usr/bin/env python3
"""Como School (00000739), Spruce St., Como, Colorado.
Evidence: Section 7 + Photo 1 viewed: 1883 one-story frame hipped wood-shingle school central projecting pavilion pediment pilasters open belltower bell pyramidal finial, clapboard frieze corner pilasters stone foundation, tall 2/2 windows hood molds, double doors.
MATCH: weak nearest score6 dist34m 90m2/12.9x7m; alternatives farther, size/form school convergence flagged assumptive.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at -65.9deg, W=12.9m D=7.0m centred CU=0.0 CV=-0.0 (footprint extents); front facade +v.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="00000739"; NAME='Como School'; GERS="5657c37e-f389-4ada-b6fd-c036a8a27663"
ANG=-65.9; EAVE=3.8; TOTAL=6.0; W=12.9; D=7.0; CU=0.0; CV=-0.0
WALL=[0.9, 0.87, 0.8, 1]; ROOF=[0.42, 0.38, 0.34, 1]; ACCENT=[0.9, 0.88, 0.82, 1]; TEXTURE='wood'
ANCHOR=(-105.896762375,39.31666145)
FOOTPRINTS=[
 {'gersId': '5657c37e-f389-4ada-b6fd-c036a8a27663', 'version': 1, 'outline': [[-105.89683, 39.3167018], [-105.8967692, 39.3165956], [-105.8966947, 39.3166211], [-105.8967556, 39.3167273], [-105.89683, 39.3167018]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000009604A8A965795AC0CBCA40AF89A84340D883A4AA64795AC05C07623486A84340C7BF2A7263795AC09DDC4A0A87A8434050A0997164795AC00CA029858AA843409604A8A965795AC0CBCA40AF89A84340",-105.896762375,39.31666145)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((CU-W2,CV+D2),(CU+W2,CV+D2)); Bk=((CU+W2,CV-D2),(CU-W2,CV-D2)); Lf=((CU-W2,CV-D2),(CU-W2,CV+D2)); Rt=((CU+W2,CV+D2),(CU+W2,CV-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(CU-W2,CU+W2,CV-D2,CV+D2,0,EAVE)
    s.roof_hip(CU-W2,CU+W2,CV-D2,CV+D2,EAVE,TOTAL,3,over=0.4)
    # Stage 2: openings/features (bays hand-specified from evidence)
    FB=5; SB=3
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
    s.box(CU-1.8,CU+1.8,CV+D2,CV+D2+1.6,0,4.0,mat='wall')
    s.roof_gable(CU-1.8,CU+1.8,CV+D2,CV+D2+1.6,4.0,5.0,axis='u',over=0.2)
    s.box(CU-0.6,CU+0.6,CV+D2-0.2,CV+D2+1.0,5.6,6.9,mat='trim'); s.pyramid(CU,CV+D2+0.4,0.85,0.85,6.9,8.1)
    s.steps(F,0.5,w=2.4,top=0.6,n=4)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'one-story+belltower form/photo.',photo_credit='NRHP nomination Photos/Text PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
