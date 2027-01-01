#!/usr/bin/env python3
"""Cayton Guard Station (05000335), Forest Service Road 814.1, Silt, Colorado.
Evidence: Section 7 read, Photo 1 landscape only: Pioneer Log guard station stone/concrete foundation log walls wood roof, Rustic forest service cabin porch chimney.
MATCH: score34 dist6m only candidate; 98m2.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 90.0deg, W=10.6m D=9.2m centred CU=0.0 CV=0.0 (footprint extents); front facade +v.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="05000335"; NAME='Cayton Guard Station'; GERS="cd38f7cc-9f32-42b4-b832-5cdb9228a49d"
ANG=90.0; EAVE=3.2; TOTAL=5.6; W=10.6; D=9.2; CU=0.0; CV=0.0
WALL=[0.54, 0.42, 0.32, 1]; ROOF=[0.48, 0.44, 0.4, 1]; ACCENT=[0.64, 0.58, 0.52, 1]; TEXTURE='log'
ANCHOR=(-107.56474349999999,39.305623)
FOOTPRINTS=[
 {'gersId': 'cd38f7cc-9f32-42b4-b832-5cdb9228a49d', 'version': 4, 'outline': [[-107.56469, 39.305575], [-107.56469, 39.305671], [-107.564797, 39.305671], [-107.564797, 39.305575], [-107.56469, 39.305575]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000359886E123E45AC0D3BCE3141DA74340359886E123E45AC0F52A323A20A7434040F850A225E45AC0F52A323A20A7434040F850A225E45AC0D3BCE3141DA74340359886E123E45AC0D3BCE3141DA74340",-107.56474349999999,39.305623)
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
    s.chimney(CU+W2-1.4,CV,4.4,6.6,0.7,mat='accent')
    s.box(CU-W2,CU+W2,CV+D2,CV+D2+1.8,2.7,2.92,mat='roof')
    for u in (CU-W2+0.5,CU+W2-0.5): s.column(u,CV+D2+1.6,0.4,2.7,0.12)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'one-story log form.',photo_credit='NRHP nomination Photos/Text PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
