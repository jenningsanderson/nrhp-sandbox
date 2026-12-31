#!/usr/bin/env python3
"""Madison County Courthouse (93001253), 1 Main St., Huntsville, Arkansas.
Evidence: 1939-42 Art Deco courthouse, three stories + full basement (summary says four), glazed brick, limestone watertable/belt course/coping, flat roof, rectangular plan + one-story south addition/jail, north front central recessed 3 glass/wood doors in limestone surround, MADISON COUNTY COURT HOUSE inscription over seven two-story metal casements, 10 street casements, east/west 7 windows upper floors. Frame u=west, front north=-v. Section 7 read; text-led.
MATCH: 933ff5c1 score 57.7, dist 7.3m, name-sim 1.00 'Madison County Courthouse', 719.5m2, 29.7x28.4m. Identity confident.
Frame: u width 29.7m at 177.6deg, v depth 28.4m. Anchor = footprint ring vertex-mean, never NRHP point.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="93001253"; NAME="Madison County Courthouse"; GERS="933ff5c1-40fe-4299-95fd-eadc7b1d16f8"
ANG=177.6; EAVE=10.8; TOTAL=11.5; W=29.7; D=28.4
WALL=[0.62, 0.45, 0.34, 1]; ROOF=[0.34, 0.34, 0.35, 1]; ACCENT=[0.84, 0.8, 0.72, 1]; TEXTURE="glazed brick"
ANCHOR=(-93.73656935,36.08706923)
FOOTPRINTS=[
 {'gersId': '933ff5c1-40fe-4299-95fd-eadc7b1d16f8', 'version': 2, 'outline': [[-93.7364089, 36.0872031], [-93.7367387, 36.0872145], [-93.7367522, 36.0869578], [-93.736552, 36.0869509], [-93.7365469, 36.0870468], [-93.7364174, 36.0870423], [-93.7364089, 36.0872031]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000ef7ecb52216f57c00f4e9f78290b4240a58c13ba266f57c0569e40d8290b42406310b3f2266f57c0e990e56e210b42406bf3ffaa236f57c0cbed0335210b424017de9b95236f57c0599c7b59240b4240244d7276216f57c02fefbb33240b4240ef7ecb52216f57c00f4e9f78290b4240",-93.73656935,36.08706923)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-W2,W2,-D2,8,0,10.8); s.box(-W2,W2,-D2,8,10.8,11.5,mat='trim')
    s.walls(-9,9,8,D2,0,3.8); s.box(-9,9,8,D2,3.8,4.15,mat='roof')
    F=((W2,-D2),(-W2,-D2))
    for t in (0.42,0.5,0.58): s.win(F,t,1.35,0.2,3.4,'door')
    for t in (0.1,0.2,0.3,0.7,0.8,0.9): s.win(F,t,1.15,1.2,3.6)
    for t in (0.32,0.41,0.5,0.59,0.68): s.win(F,t,1.15,4.6,9.9)
    for t in (0.14,0.86): s.win(F,t,1.15,4.8,7.2); s.win(F,t,1.15,8.0,10.2)
    for u in (-W2,W2):
     seg=((u,-D2),(u,8))
     for t in (0.14,0.28,0.42,0.56,0.7,0.84,0.95):
      s.win(seg,t,1.1,4.8,7.2); s.win(seg,t,1.1,8.0,10.2)
     for t in (0.2,0.4,0.65,0.85): s.win(seg,t,1.1,1.2,3.6)
    Bk=((-W2,8),(W2,8))
    for t in (0.15,0.3,0.7,0.85): s.win(Bk,t,1.1,4.8,7.2); s.win(Bk,t,1.1,8.0,10.2)
    s.box(-6.5,6.5,-D2-0.18,-D2,10.05,10.65,mat='trim')
    s.band(-W2,W2,-D2,8,3.85,4.25,mat='trim',off=0.1); s.band(-W2,W2,-D2,8,0.55,0.95,mat='trim',off=0.1)
    s.box(-4.6,4.6,-D2-0.35,-D2,0,3.85,mat='trim')
    s.chimney(3,7.2,9.5,12.3,1.0); s.steps(((W2,-D2),(-W2,-D2)),0.5,w=5.5,top=0.45,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 10.8m/total 11.5m from nomination form, story count and photo/text proportion; Overture height not used as truth.",photo_credit="NRHP nomination Text PDF (Photos PDF placeholder)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
