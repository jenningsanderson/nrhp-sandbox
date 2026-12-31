#!/usr/bin/env python3
"""Webster, Daniel, Family Home (74000196), S. Main St., West Franklin.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (see README for digitization).
Daniel Webster Family Home 'The Elms': 2.5-story frame rectangular clapboard, gable roof, 5 bays, shuttered 12/12 sash, 12/8 above front door, six-panel double door cornice/pilasters/5-panel transom, west side 2 bays 6/6, larger east attachment added later, central chimney removed above roof. Photo 1 viewed (front+gable end, sign).
MATCH: Top be1589f6 score108.3 point-in-footprint name-sim Daniel Webster Family Home; confident.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at -11deg.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="74000196"; NAME="Webster, Daniel, Family Home"; GERS="be1589f6-6502-45fe-adc7-da45ae00e6fd"
ANG=-11; EAVE=6.8; TOTAL=9.2
WALL=[0.93, 0.92, 0.88, 1]; ROOF=[0.25, 0.25, 0.27, 1]; ACCENT=[0.2, 0.2, 0.2, 1]; TEXTURE="clapboard"
ANCHOR=(-71.652379533,43.406337800)
FOOTPRINTS=[{'gersId': 'be1589f6-6502-45fe-adc7-da45ae00e6fd', 'version': 1, 'outline': [[-71.6523839, 43.4062913], [-71.6522725, 43.4062757], [-71.6522415, 43.4063921], [-71.6524875, 43.4064266], [-71.6525132, 43.40633], [-71.6523786, 43.4063111], [-71.6523839, 43.4062913]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000f7bb66a8c0e951c01d13735a01b4454021e527d5bee951c06b5496d700b4454004e62153bee951c0276d05a804b445402063ee5ac2e951c0bc9c6dc905b44540558db9c6c2e951c01cb1169f02b445400fe72b92c0e951c03b408b0002b44540f7bb66a8c0e951c01d13735a01b44540",-71.652379533,43.406337800)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=-10.4,9.8,-5.1,8.0
F=((-10.4,8.0),(0.6,8.0))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-10.4,0.6,-2.9,8,0,6.8); s.roof_gable(-10.4,0.6,-2.9,8,6.8,9.2,axis='u',over=0.35)
    s.walls(0.6,9.8,-5.1,8,0,6.2); s.roof_gable(0.6,9.8,-5.1,8,6.2,8.4,axis='v',over=0.3)
    for t in (0.1,0.3,0.7,0.9): s.win(F,t,1.0,1.1,3.2); s.win(F,t,1.0,4.1,6.2)
    s.win(F,0.5,1.4,0.3,2.9,'door'); s.win(F,0.5,0.9,4.1,5.9)
    for t in (0.3,0.7): s.win(((9.8,8),(9.8,-5.1)),t,1.0,1.1,3.2); s.win(((9.8,8),(9.8,-5.1)),t,1.0,4.0,6.0)
    s.win(((-10.4,8),(-10.4,-2.9)),0.5,0.9,7.0,8.4)
    s.box(-6.1,-3.7,7.9,8.25,3.0,3.25,mat='trim')
    for u in (-6.0,-3.8): s.column(u,8.1,0.3,3.0,0.08)
    s.band(-10.4,0.6,-2.9,8,0,0.45,mat='accent',off=0.06)
    s.steps(F,0.5,w=1.9,top=0.3,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.8m/total 9.2m from nomination form, stated dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
