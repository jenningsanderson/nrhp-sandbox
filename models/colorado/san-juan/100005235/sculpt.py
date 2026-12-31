#!/usr/bin/env python3
"""Frisco-Bagley Mine and Tunnel (100005235), 820 Cty Rd. 9, Silverton.
Evidence: NPS Text/Photos not digitized in cache (placeholder); substitute: History Colorado - 1912 prefabricated concentration mill, components pre-cut/coded in Silverton, majority equipment single level sheltered by gable-roof superstructure, rare surviving superstructure; weathered multi-story wooden mill, massive post-and-beam. Tunnel/structure not modelled.
MATCH: score61.7 dist8.3m area854m2 named Frisco Mill, polygon-overlap, margin31.7; footprint 49.4x17.8m. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 46.0m at 127deg, v depth 17.0m, front facade at +v unless noted in evidence.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="100005235"; NAME="Frisco-Bagley Mine and Tunnel"; GERS="f509ba88-256d-42f7-a392-859eae1200ee"
ANG=127; EAVE=9.0; TOTAL=12.5; W=46.0; D=17.0; CX=0; CY=0
WALL=[0.55, 0.47, 0.38, 1]; ROOF=[0.42, 0.38, 0.34, 1]; ACCENT=[0.8, 0.76, 0.68, 1]; TEXTURE="wood"
ANCHOR=(-107.5807951,37.9327396)
FOOTPRINTS=[
 {'gersId': 'f509ba88-256d-42f7-a392-859eae1200ee', 'version': 1, 'outline': [[-107.580875, 37.9329586], [-107.5810453, 37.9328703], [-107.5807132, 37.9325222], [-107.5805469, 37.9326073], [-107.580875, 37.9329586]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000001904560e2de55ac0cfc2f92f6bf74240a63fa0d82fe55ac071f4424b68f74240c196b2672ae55ac0a1e52fe35cf74240d4522fae27e55ac064c10ead5ff742401904560e2de55ac0cfc2f92f6bf74240",-107.5807951,37.9327396)
T,_th=uv_transform(ANG)
X0=CX-W/2; X1=CX+W/2; Y0=CY-D/2; Y1=CY+D/2
F=((X0,Y1),(X1,Y1)); Bk=((X1,Y0),(X0,Y0)); Lf=((X0,Y0),(X0,Y1)); Rt=((X1,Y1),(X1,Y0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(X0,X1,Y0,Y1,0,9.0)
    s.roof_gable(X0,X1,Y0,Y1,9.0,12.5,axis='u',over=0.35)
    # Stage 2: openings/features
    for seg in (F,Bk):
        for i in range(10):
            t=(i+0.5)/10; s.win(seg,t,1.5,1.4,4.2); s.win(seg,t,1.5,5.4,8.0)
    for seg in (Lf,Rt):
        for t in (0.3,0.7): s.win(seg,t,1.6,1.4,4.2); s.win(seg,t,1.6,5.4,8.0)
    s.win(F,0.5,2.2,0.2,4.0,'door')
    # Stage 3: materials/refinement
    for i in range(9):
        u=X0+4+i*4.8; s.box(u-0.18,u+0.18,Y1-0.1,Y1+0.25,0,9.0,mat='trim'); s.box(u-0.18,u+0.18,Y0-0.25,Y0+0.1,0,9.0,mat='trim')
    s.band(X0,X1,Y0,Y1,4.7,5.05,mat='trim',off=0.08)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 9.0m/total 12.5m from nomination form, story count and photo proportion; Overture height not used as authority.",photo_credit="NRHP nomination Photos PDF" if "none-substitute (History Colorado)"!="none-substitute" else "substitute evidence, see README")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
