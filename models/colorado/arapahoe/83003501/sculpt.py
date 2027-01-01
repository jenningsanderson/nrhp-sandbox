#!/usr/bin/env python3
"""Seventeen Mile House (83003501), 8181 S. Parker Rd., Parker, Colorado.
Evidence: Nomination + Photo 1 distant viewed: squared-log one-story house enlarged to 1.5 story front covered clapboard, L addition NW, early front porch, oriented NE Parker Rd; adjoining pegged-beam barn NOT modelled.
MATCH: score120 point-in+address but footprint only 40m2/10.2x3.9m — partial house wing; 355m2 candidate 12m likely barn+house merged rejected for house-only model. Flagged partial.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at -65.4deg, W=10.2m D=3.9m centred CU=0.02 CV=-0.01 (footprint extents); front facade +v.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="83003501"; NAME='Seventeen Mile House'; GERS="889ce0b4-b83a-406c-84e9-2d6f5fa68ee5"
ANG=-65.4; EAVE=3.2; TOTAL=5.4; W=10.2; D=3.9; CU=0.02; CV=-0.01
WALL=[0.86, 0.83, 0.76, 1]; ROOF=[0.4, 0.36, 0.32, 1]; ACCENT=[0.9, 0.88, 0.82, 1]; TEXTURE='wood'
ANCHOR=(-104.78763599999999,39.567973325)
FOOTPRINTS=[
 {'gersId': '889ce0b4-b83a-406c-84e9-2d6f5fa68ee5', 'version': 1, 'outline': [[-104.787632, 39.5679246], [-104.7875905, 39.5679384], [-104.78764, 39.5680225], [-104.7876815, 39.5680078], [-104.787632, 39.5679246]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000001E520C9068325AC004CCD7C0B1C84340FA08FCE167325AC040129B34B2C843405F419AB168325AC0327216F6B4C84340838AAA5F69325AC0BB6FC67AB4C843401E520C9068325AC004CCD7C0B1C84340",-104.78763599999999,39.567973325)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((CU-W2,CV+D2),(CU+W2,CV+D2)); Bk=((CU+W2,CV-D2),(CU-W2,CV-D2)); Lf=((CU-W2,CV-D2),(CU-W2,CV+D2)); Rt=((CU+W2,CV+D2),(CU+W2,CV-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(CU-W2,CU+W2,CV-D2,CV+D2,0,EAVE)
    s.roof_gable(CU-W2,CU+W2,CV-D2,CV+D2,EAVE,TOTAL,axis='u',over=0.35)
    # Stage 2: openings/features (bays hand-specified from evidence)
    FB=3; SB=1
    for i,(h0,h1) in enumerate([(0.9, 2.65)]):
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
    s.box(CU-W2,CU+W2,CV+D2,CV+D2+1.6,2.6,2.85,mat='roof')
    for u in (CU-W2+0.4,CU+W2-0.4): s.column(u,CV+D2+1.4,0.3,2.6,0.11)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'1.5-story form/photo.',photo_credit='NRHP nomination Photos/Text PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
