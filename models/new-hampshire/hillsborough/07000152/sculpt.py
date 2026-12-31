#!/usr/bin/env python3
"""Woodbury, Levi, Homestead (07000152), 1 Main St., Francetown.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (photo 1 viewed).
Levi Woodbury Homestead: east-facing 2-story hip-roof main house 5x3 bays, granite foundation, clapboards, 12/12 sash with blinds, pedimented main entrance, brick chimney each hip slope; appended north 1.5-story 5x6-bay wing, gable roof, two brick chimneys on east slope. Photo 1 viewed (east facade, main left, wing right).
MATCH: confident: point-in-footprint score 90, 192.3m2, 21.6m N-S house+wing; footprint name is current cafe use, form/position match. North 301.8m2 candidate is 1979 barn, rejected. Outline west notch vs nomination flush wing flagged; split main/wing at u=1.5 from photo proportions.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 97.2deg from east.
Heights eave 6.0m/total 8.8m estimated from story count + photo proportion.
No procedural generator; explicit dimensions from evidence above."""
import sys
from pathlib import Path
REF="07000152"; NAME="Woodbury, Levi, Homestead"; GERS="eda7579e-ab07-40ee-9203-4b428668a3ef"
ANG=97.2; EAVE=6.0; TOTAL=8.8
WALL=[0.93, 0.92, 0.88, 1]; ROOF=[0.32, 0.32, 0.34, 1]; ACCENT=[0.22, 0.24, 0.24, 1]; TEXTURE="clapboard"
ANCHOR=(-71.81299976666666,42.9872293)
FOOTPRINTS=[
 {'gersId': 'eda7579e-ab07-40ee-9203-4b428668a3ef', 'version': 2, 'outline': [[-71.8130047, 42.9871491], [-71.8129191, 42.9871569], [-71.8129522, 42.987351], [-71.8130684, 42.9873404], [-71.8130424, 42.9871878], [-71.8130118, 42.9871906], [-71.8130047, 42.9871491]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000a27fdd4408f451c04f63d6e65a7e4540cd32d5dd06f451c0a8c244285b7e4540850daa6807f451c021567f84617e45404fda0a5009f451c08102942b617e4540ba90fde208f451c04e017a2b5c7e4540c610a56208f451c095f5f6425c7e4540a27fdd4408f451c04f63d6e65a7e4540",-71.81299976666666,42.9872293)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-8.8,1.5,-5.5,4.0,0,6.0); s.roof_hip(-8.8,1.5,-5.5,4.0,6.0,8.8,3.4,over=0.35)
    s.walls(1.5,12.9,-5.5,1.5,0,3.9); s.roof_gable(1.5,12.9,-5.5,1.5,3.9,6.9,axis='u',over=0.3)
    s.chimney(-6.0,-0.8,6.0,9.4,w=0.85,mat='accent'); s.chimney(-0.5,-0.8,6.0,9.4,w=0.85,mat='accent')
    s.chimney(4.5,-3.2,4.6,7.7,w=0.8,mat='accent'); s.chimney(11.0,-3.2,4.6,7.7,w=0.8,mat='accent')
    E=((-8.8,-5.5),(12.9,-5.5)); So=((-8.8,-5.5),(-8.8,4.0)); N=((12.9,1.5),(12.9,-5.5))
    s.win(E,(-3.65+8.8)/21.7,1.25,0.15,2.75,'door')
    for u in (-7.6,-5.6,-1.7,0.3):
        s.win(E,(u+8.8)/21.7,1.0,1.0,2.7); s.win(E,(u+8.8)/21.7,1.0,3.8,5.5)
    s.win(E,(-3.65+8.8)/21.7,1.0,3.8,5.5)
    for u in (3.5,6.0,9.5,12.0): s.win(E,(u+8.8)/21.7,0.95,0.95,2.55)
    s.win(E,(7.8+8.8)/21.7,1.1,0.1,2.6,'door')
    for t in (0.3,0.7):
        s.win(So,t,1.0,1.0,2.7); s.win(So,t,1.0,3.8,5.5); s.win(N,t,0.95,0.95,2.55)
    s.band(-8.8,1.5,-5.5,4.0,0,0.5,mat='accent',off=0.07)
    s.band(-8.8,1.5,-5.5,4.0,5.65,6.0,mat='trim',off=0.09)
    s.box(-4.55,-2.75,-5.95,-5.5,2.75,3.2,mat='trim')
    s.steps(E,(-3.65+8.8)/21.7,w=1.9,top=0.35,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.0m/total 8.8m from nomination story count + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
