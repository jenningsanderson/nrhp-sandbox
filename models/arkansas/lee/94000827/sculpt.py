#!/usr/bin/env python3
"""Marianna Missouri--Pacific Depot (94000827), Carolina St. S., Marianna, Arkansas.
Evidence: c.1915 single-story brick Mediterranean/Italianate Missouri-Pacific depot, cruciform plan with telegrapher bay SW and projecting bay NE, hipped red clay tile roof, brick chimney NE slope, enclosed end porches with brick piers and vertical metal panels, 10-bay NE front, large wooden cargo door SE, Italianate brackets, concrete lintels/keystones. Section 7 read in full; text-led.
MATCH: cd91b32e score 104.8 point-in-footprint + name 'Mariana Depot', 764.4m2, 60.7x12.6m diagonal long depot plan, huge margin. Identity confident; length includes enclosed end porches.
Frame: u width 60.7m at -43.9deg, v depth 12.6m. Anchor = footprint ring vertex-mean, never NRHP point.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="94000827"; NAME="Marianna Missouri--Pacific Depot"; GERS="cd91b32e-56ca-4a14-a7f3-164cf84027dc"
ANG=-43.9; EAVE=4.3; TOTAL=6.6; W=60.7; D=12.6
WALL=[0.55, 0.34, 0.26, 1]; ROOF=[0.62, 0.3, 0.2, 1]; ACCENT=[0.82, 0.78, 0.7, 1]; TEXTURE="brick"
ANCHOR=(-90.76104607,34.77081623)
FOOTPRINTS=[
 {'gersId': 'cd91b32e-56ca-4a14-a7f3-164cf84027dc', 'version': 4, 'outline': [[-90.760759, 34.7706672], [-90.7612369, 34.771047], [-90.7613331, 34.7709653], [-90.7608553, 34.7705854], [-90.760759, 34.7706672]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000cf488446b0b056c0c90c0a39a56241408a80f91ab8b056c0e75608abb1624140307777aeb9b056c0e8ecaefdae624140409f6ddab1b056c036e3d98aa2624140cf488446b0b056c0c90c0a39a5624140",-90.76104607,34.77081623)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-W2,W2,-D2,D2,0,4.3); s.roof_hip(-W2,W2,-D2,D2,4.3,6.6,7.0,over=0.65)
    s.walls(-3.2,3.2,D2,D2+1.5,0,4.3); s.walls(-3.2,3.2,-D2-1.5,-D2,0,4.3)
    F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2))
    for t in (0.1,0.17,0.24,0.32,0.68,0.75,0.82):
     s.win(F,t,1.05,1.1,3.4); s.win(Bk,t,1.05,1.1,3.4)
    s.win(F,0.4,1.15,0.2,3.3,'door'); s.win(F,0.9,2.6,0.15,3.6,'door')
    s.win(Bk,0.6,1.15,0.2,3.3,'door')
    for t in (0.38,0.5,0.62):
     s.win(((-3.2,D2+1.5),(3.2,D2+1.5)),t,1.0,1.2,3.5)
     s.win(((3.2,-D2-1.5),(-3.2,-D2-1.5)),t,1.0,1.2,3.5)
    s.win(((W2,-D2),(W2,D2)),0.5,2.8,0.15,3.6,'door')
    for t in (0.35,0.65): s.win(((-W2,D2),(-W2,-D2)),t,1.05,1.1,3.4)
    for u0,u1 in ((-W2,-W2+7),(W2-7,W2)):
     s.box(u0,u1,-D2-0.08,D2+0.08,0.15,3.9,mat='accent')
    s.brackets(F,4.15,n=22); s.brackets(Bk,4.15,n=22)
    s.chimney(1.8,2.2,5.2,7.4,0.85); s.band(-W2,W2,-D2,D2,3.95,4.3,mat='trim',off=0.09)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.3m/total 6.6m from nomination form, story count and photo/text proportion; Overture height not used as truth.",photo_credit="NRHP nomination Text PDF (Photos PDF placeholder)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
