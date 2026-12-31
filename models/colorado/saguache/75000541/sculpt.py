#!/usr/bin/env python3
"""Saguache School and Jail Buildings (75000541), U.S. 285 and San Juan Ave., Saguache.
Evidence: 1874 one-story adobe school, very thick walls, gabled roof tapering both sides from wood beam, wood shingles replaced rubberoid, gray cement patches, deep-seated high windows, no extra trim; 1908 jail adjoins, steel cell block front office/women's cell iron bars, metal sheet shingle-like roof; 1972 room + entrance porch joining jail and old building. Overall measurements on enclosed sheet (not extracted).
MATCH: score31.5 dist8.5m area138m2 L-shaped 13.3x11.2m; second 115m2 NE candidate separate building rejected; assumptive <=25m, school+jail modelled as adjoining blocks in L footprint. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 11.0m at 90deg, v depth 13.0m, front facade at +v unless noted in evidence.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="75000541"; NAME="Saguache School and Jail Buildings"; GERS="8096ddcd-bdc2-460e-ac5f-ff2065664b0a"
ANG=90; EAVE=3.8; TOTAL=5.8; W=11.0; D=13.0; CX=0; CY=0
WALL=[0.72, 0.66, 0.56, 1]; ROOF=[0.42, 0.36, 0.3, 1]; ACCENT=[0.88, 0.84, 0.76, 1]; TEXTURE="adobe"
ANCHOR=(-106.14454375000001,38.08785373333333)
FOOTPRINTS=[
 {'gersId': '8096ddcd-bdc2-460e-ac5f-ff2065664b0a', 'version': 3, 'outline': [[-106.1445477, 38.0878798], [-106.1446055, 38.0878802], [-106.1446066, 38.087781], [-106.1444783, 38.0877801], [-106.144477, 38.0879004], [-106.1445474, 38.0879009], [-106.1445477, 38.0878798]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000920dff4440895ac0517d31a53f0b434097546d3741895ac0a47b8ca83f0b43404a720a3c41895ac0e71a66683c0b4340d45ee9213f895ac0ac5ed9603c0b43408c81751c3f895ac015a7ff51400b434032eebc4340895ac0fd643156400b4340920dff4440895ac0517d31a53f0b4340",-106.14454375000001,38.08785373333333)
T,_th=uv_transform(ANG)
X0=CX-W/2; X1=CX+W/2; Y0=CY-D/2; Y1=CY+D/2
F=((X0,Y1),(X1,Y1)); Bk=((X1,Y0),(X0,Y0)); Lf=((X0,Y0),(X0,Y1)); Rt=((X1,Y1),(X1,Y0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(X0,X1,Y0+3,Y1,0,3.8); s.roof_gable(X0,X1,Y0+3,Y1,3.8,5.8,axis='v',over=0.3)
    s.walls(X0,X0+7,Y0,Y0+3.4,0,3.4); s.roof_gable(X0,X0+7,Y0,Y0+3.4,3.4,4.9,axis='u',over=0.25)
    # Stage 2: openings/features
    for t in (0.25,0.5,0.75): s.win(F,t,0.85,1.7,3.1); s.win(Bk,t,0.85,1.7,3.1)
    for seg in (Lf,Rt):
        for t in (0.35,0.65): s.win(seg,t,0.85,1.7,3.1)
    s.win(F,0.5,1.3,0.2,2.8,'door')
    s.win(((X0,Y0),(X0+7,Y0)),0.3,0.75,1.6,2.8); s.win(((X0,Y0),(X0+7,Y0)),0.7,1.2,0.2,2.7,'door')
    # Stage 3: materials/refinement
    s.box(CX-2.2,CX+2.2,Y1,Y1+1.8,0.15,0.32,mat='trim'); s.roof_shed_v(CX-2.2,CX+2.2,Y1,Y1+1.8,3.3,2.9,over=0.2)
    for u in (CX-2,CX+2): s.column(u,Y1+1.6,0.32,3.0,0.11)
    s.chimney(CX,CY+3,5.2,6.4,0.55)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.8m/total 5.8m from nomination form, story count and photo proportion; Overture height not used as authority.",photo_credit="NRHP nomination Photos PDF" if "text+photos"!="none-substitute" else "substitute evidence, see README")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
