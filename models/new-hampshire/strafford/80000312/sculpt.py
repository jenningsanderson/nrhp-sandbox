#!/usr/bin/env python3
"""New Durham Meetinghouse and Pound (80000312), Old Bay Rd., New Durham.
Evidence read/viewed: NPS nomination Section 7 (Text PDF) + Photos PDF viewed.
One story, 35x42 ft, 3 bays by 4, unpainted weathered clapboard, simple door/window treatment, windows boarded up, entrance east facade, pulpit west, large sliding barn door rear (west) wall c.1908, rubble/granite foundation, deteriorated; reduced from two stories 1838, external chimney/wood stove added then. Cattle pound 100 yd SW not modelled (structure). Photo viewed: weathered grey clapboard, boarded windows, barn door on gable end.
MATCH: Top candidate f6d7f968 score 39.3 name 'Old Meetinghouse' dist 51.2 m area 144.1 m2, plan 13.5x10.8 m vs nomination 12.8x10.7 m: name+size convergence, confident despite NRHP point offset.
Anchor = footprint ring vertex-mean (-71.1273989,43.4242348), never NRHP point.
Frame: u at 35.4 deg from east, dimensions explicit in build().
No procedural generator; explicit dimensions from evidence above."""
import sys
from pathlib import Path
REF="80000312"; NAME="New Durham Meetinghouse and Pound"; GERS="f6d7f968-6314-4bc2-9f79-8e44f39cccf1"
ANG=35.4; EAVE=3.9; TOTAL=6.9
WALL=[0.62, 0.58, 0.52, 1]; ROOF=[0.38, 0.36, 0.34, 1]; ACCENT=[0.45, 0.42, 0.38, 1]; TEXTURE="clapboard"
ANCHOR=(-71.1273989,43.4242348)
FOOTPRINTS=[{'gersId': 'f6d7f968-6314-4bc2-9f79-8e44f39cccf1', 'version': 2, 'outline': [[-71.1275057, 43.4242391], [-71.127428, 43.4241601], [-71.1272922, 43.4242305], [-71.1273699, 43.4243095], [-71.1275057, 43.4242391]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000006ee3aa0d29c851c09d1782774db645400f26c5c727c851c051e2cee04ab645404c022f8e25c851c09dbb5d2f4db64540abbf14d426c851c0e9f010c64fb645406ee3aa0d29c851c09d1782774db64540",-71.1273989,43.4242348)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-6.7,6.7,-5.4,5.4,0,EAVE)
    s.roof_gable(-6.7,6.7,-5.4,5.4,EAVE,TOTAL,axis='u',over=0.35)
    E=((6.7,-5.4),(6.7,5.4)); W=((-6.7,5.4),(-6.7,-5.4)); N=((-6.7,5.4),(6.7,5.4)); S=((6.7,-5.4),(-6.7,-5.4))
    s.win(E,0.5,1.1,0.3,2.5,'door')
    for t in (0.18,0.82): s.win(E,t,0.9,1.1,2.9)
    s.win(W,0.5,2.6,0.1,3.1,'door')
    for seg in (N,S):
        for t in (0.16,0.38,0.62,0.86): s.win(seg,t,0.9,1.1,2.9)
    s.band(-6.7,6.7,-5.4,5.4,0,0.5,mat='accent',off=0.06)
    s.chimney(-7.05,2.8,0,5.6,w=0.85)
    s.steps(E,0.5,w=1.7,top=0.3,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.9m/total 6.9m from nomination form, stated dimensions and photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
