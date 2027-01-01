#!/usr/bin/env python3
"""Spencerville School Campus (88001381), S of Spencerville, Spencerville.
Evidence read/viewed: NPS nomination Text Section 7/description + Photos PDF (cache-ok3-2). 1936-37 WPA Spencerville School Campus, two buildings: classroom single story rectangular 75x30 ft with offset, untooled uncoursed native stone, tin gabled roof with one step, two of three doors recessed behind archways, south windows reduced with wood inserts/metal sash, concrete sills/lintels; teacherage 28x26 ft stone bungalow 150 ft NE not modelled (matched building only). Photo viewed: long stone school, row of south windows, entry steps, brick chimney.
MATCH: Score 25.9 dist 14.1 m area 235 m2, bbox 23.5x10.6 m vs classroom 22.9x9.1 m excellent size fit; nearest <=25 m assumptive, identity_held; campus second building flagged.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 0.8deg, u -12.7..10.8 m, v -6.5..4.1 m; F=+v Bk=-v Lf=-u Rt=+u.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="88001381"; NAME="Spencerville School Campus"; GERS="40c3593c-088c-4a63-b9b5-de82c4f87b80"
ANG=0.76; EAVE=3.5; TOTAL=5.8; W=23.5; D=10.6
U0=-12.66; U1=10.81; V0=-6.54; V1=4.05
WALL=[0.53, 0.43, 0.35, 1]; ROOF=[0.62, 0.63, 0.64, 1]; ACCENT=[0.9, 0.87, 0.8, 1]; TEXTURE="stone"
ANCHOR=(-95.35987000,34.14193677)
FOOTPRINTS=[
 {'gersId': '40c3593c-088c-4a63-b9b5-de82c4f87b80', 'version': 2, 'outline': [[-95.360008, 34.1419719], [-95.3600065, 34.1418761], [-95.3597517, 34.1418789], [-95.359753, 34.1419606], [-95.3598503, 34.1419595], [-95.3598505, 34.1419736], [-95.360008, 34.1419719]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000070000001893fe5e0ad757c0bab99d222c1241403cf6b3580ad757c0c1cafcfe281241408c8bfe2b06d757c009bf791629124140d368723106d757c00729d3c32b1241402c7d8dc907d757c0a2ed98ba2b124140c03c64ca07d757c09c72e0302c1241401893fe5e0ad757c0bab99d222c124140",-95.35987000,34.14193677)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V1),(U0,V0)); Rt=((U1,V0),(U1,V1))
def build():
    # Stage 5 fix: south openings on offset wall planes, stepped tin roof
    # (two gable sections, step flashing), framed arched recessed doors,
    # sill/lintel bands. Teacherage unmodelled per complex rule.
    s=UVSculptor(PTS,T,_th)
    J=U0+7.0
    s.walls(U0,U1,V0+1.2,V1,0,3.5)
    s.walls(U0,J,V0,V0+1.2,0,3.5)
    s.roof_gable(U0,J,V0,V1,3.5,5.45,axis='u',over=0.4)
    s.roof_gable(J,U1,V0+1.2,V1,3.5,5.8,axis='u',over=0.4)
    s.box(J-0.18,J+0.18,V0+1.0,V1,3.5,5.0,mat='trim')
    BkE=((U1,V0+1.2),(J,V0+1.2)); BkW=((J,V0),(U0,V0))
    for t in (0.12,0.3,0.48,0.66,0.84): s.win(BkE,t,0.95,1.25,2.8)
    for t in (0.2,0.42,0.64,0.86): s.win(F,t,1.05,1.15,2.85)
    s.win(BkW,0.42,1.35,0.15,2.85,'arch')
    s.win(BkE,0.02,1.2,0.15,2.8,'arch')
    for u,v in [(U0+4.1,V0),(J+0.35,V0+1.2)]:
        s.box(u-1.0,u-0.72,v-0.22,v+0.05,0,3.05,mat='trim')
        s.box(u+0.72,u+1.0,v-0.22,v+0.05,0,3.05,mat='trim')
        s.box(u-1.0,u+1.0,v-0.22,v+0.05,2.9,3.2,mat='trim')
    s.win(Lf,0.42,1.0,1.2,2.8); s.win(Rt,0.42,1.0,1.2,2.8)
    s.band(U0,U1,V0+1.2,V1,1.1,1.25,mat='trim',off=0.08)
    s.band(U0,U1,V0+1.2,V1,2.8,2.95,mat='trim',off=0.08)
    s.chimney(U1-3.2,0.2,4.4,6.7,0.95,mat='wall')
    s.steps(BkW,0.42,w=2.0,top=0.55,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.5m/total 5.8m from nomination description + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
