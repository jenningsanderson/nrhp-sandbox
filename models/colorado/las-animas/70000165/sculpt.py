#!/usr/bin/env python3
"""Baca House and Outbuilding (70000165), 300 block of Main St., Trinidad, Colorado.
Evidence: Nomination + Photo 1 viewed: 1869 ten-room two-story adobe Baca house, hip roof cupola/chimney, porch entry, small sash windows; 160ft adobe outbuilding/museum behind NOT modelled.
MATCH: score39 dist1m but footprint 49m2/7.7x6.3m partial house only; 308m2 named museum candidate is outbuilding rejected. Flagged partial.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 23.7deg, W=7.7m D=6.3m centred CU=0.0 CV=0.0 (footprint extents); front facade +v.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="70000165"; NAME='Baca House and Outbuilding'; GERS="b56f095d-3603-49ee-9c48-73b3aa2ad777"
ANG=23.7; EAVE=6.2; TOTAL=8.2; W=7.7; D=6.3; CU=0.0; CV=0.0
WALL=[0.72, 0.58, 0.44, 1]; ROOF=[0.45, 0.42, 0.4, 1]; ACCENT=[0.9, 0.88, 0.82, 1]; TEXTURE='adobe'
ANCHOR=(-104.50285835,37.16910195)
FOOTPRINTS=[
 {'gersId': 'b56f095d-3603-49ee-9c48-73b3aa2ad777', 'version': 1, 'outline': [[-104.502833, 37.1691419], [-104.5029125, 37.1691139], [-104.5028837, 37.169062], [-104.5028042, 37.16909], [-104.502833, 37.1691419]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000005F96766A2E205AC010711871A6954240F90FE9B72F205AC046E63686A5954240414C1D3F2F205AC0887FD8D2A3954240A7D2AAF12D205AC0520ABABDA49542405F96766A2E205AC010711871A6954240",-104.50285835,37.16910195)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((CU-W2,CV+D2),(CU+W2,CV+D2)); Bk=((CU+W2,CV-D2),(CU-W2,CV-D2)); Lf=((CU-W2,CV-D2),(CU-W2,CV+D2)); Rt=((CU+W2,CV+D2),(CU+W2,CV-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(CU-W2,CU+W2,CV-D2,CV+D2,0,EAVE)
    s.roof_hip(CU-W2,CU+W2,CV-D2,CV+D2,EAVE,TOTAL,2.2,over=0.4)
    # Stage 2: openings/features (bays hand-specified from evidence)
    FB=2; SB=2
    for i,(h0,h1) in enumerate([(0.9, 2.55), (4.1, 5.65)]):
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
    s.box(CU-1.0,CU+1.0,CV-1.0,CV+1.0,7.8,8.7,mat='trim')
    s.box(CU-W2,CU+W2,CV+D2,CV+D2+1.7,3.0,3.25,mat='roof')
    for u in (CU-W2+0.4,CU+W2-0.4): s.column(u,CV+D2+1.5,0.4,3.0,0.12)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'two-story adobe/photo.',photo_credit='NRHP nomination Photos/Text PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
