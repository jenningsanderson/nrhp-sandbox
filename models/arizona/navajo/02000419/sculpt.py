#!/usr/bin/env python3
"""Wigwam Village #6 (02000419), 811 W. Hopi Dr., Holbrook.
Evidence: 15 identical teepee units, cone 21ft wide at base, 28ft to top of yellow 2ft tip, 16 triangular sides, wood frame/chicken-wire/stucco, recessed windows, doorway tongue; office+smaller wigwams and other units in complex not modelled. Photo 1 viewed.
MATCH: score35.0 dist5.0m area40.6; identical neighbouring teepees (score33) so unit identity within complex is assumptive; one representative unit modelled, complex flagged. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 7.4m at 0deg, v depth 7.3m. No procedural generator; explicit dimensions from evidence."""
import math, sys
from pathlib import Path
REF="02000419"; NAME="Wigwam Village #6"; GERS="87a8a44c-8055-42cb-9b3b-b678116d04bf"
ANG=0; EAVE=0.3; TOTAL=8.5; W=7.4; D=7.3
WALL=[0.92, 0.9, 0.85, 1]; ROOF=[0.94, 0.92, 0.88, 1]; ACCENT=[0.85, 0.65, 0.15, 1]; TEXTURE="stucco"
ANCHOR=(-110.16890945,34.90219068)
FOOTPRINTS=[{'gersId': '87a8a44c-8055-42cb-9b3b-b678116d04bf', 'version': 1, 'outline': [[-110.1689484, 34.9021949], [-110.168946, 34.9021786], [-110.1689344, 34.9021652], [-110.1689163, 34.902158], [-110.1688946, 34.9021594], [-110.1688768, 34.9021698], [-110.1688682, 34.9021862], [-110.1688713, 34.9022039], [-110.1688852, 34.9022177], [-110.1689057, 34.9022237], [-110.1689255, 34.9022206], [-110.168941, 34.9022102], [-110.1689484, 34.9021949]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d0000008a2df30cd08a5bc01a0f5b1f7b7341409032e202d08a5bc056139f967a734140d7ca3ad2cf8a5bc06ecb36267a734140ba105086cf8a5bc092e9d0e97973414025de4b2bcf8a5bc0b6638ff5797341406743a3e0ce8a5bc02d38cd4c7a734140671591bcce8a5bc086f35fd67a734140eaae91c9ce8a5bc06e69da6a7b734140d2b1de03cf8a5bc0a9af9dde7b734140e966da59cf8a5bc08b96f2107c734140787de6accf8a5bc08563f1f67b734140077de9edcf8a5bc00e8fb39f7b7341408a2df30cd08a5bc01a0f5b1f7b734140",-110.16890945,34.90219068)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 5 fix: door/windows on cone-surface chords (radius tapers with
    # height), not the rectangular bbox frame; yellow tip as a slim pipe.
    s.cone(0,0,3.7,0,8.0,mat='wall',seg=16)
    s.cyl(0,0,3.75,0,0.3,mat='trim',seg=16)
    # chord segments hugging the cone at each opening's mid-height
    s.win(((0.55,-3.02),(-0.55,-3.02)),0.5,1.0,0.2,2.3,'door')   # south door
    s.win(((-2.82,-0.35),(-2.82,0.35)),0.5,0.7,1.2,2.2)          # west window
    s.win(((2.82,0.35),(2.82,-0.35)),0.5,0.7,1.2,2.2)            # east window
    # doorway tongue: stepped trim flanking/above the door, on the cone
    for du in (-0.72,0.72): s.box(du-0.09,du+0.09,-3.18,-2.98,0.2,2.5,mat='accent')
    for i,du in enumerate((-0.5,0.0,0.5)):
        s.box(du-0.22,du+0.22,-3.05,-2.88,2.5+0.18*(1-abs(i-1)),2.68+0.18*(1-abs(i-1)),mat='accent')
    s.cyl(0,0,0.17,7.55,8.5,mat='accent',seg=12)  # 2ft yellow tip pipe
    s.box(-0.7,0.7,-3.95,-3.55,0,0.18,mat='trim')  # threshold at cone base
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 0.3m/total 8.5m from nomination form, photo proportion and footprint scale; Overture height not used as eave.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
