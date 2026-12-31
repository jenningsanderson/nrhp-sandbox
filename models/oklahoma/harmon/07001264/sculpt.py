#!/usr/bin/env python3
"""Gould Community Building (07001264), Kennedy St., Gould.
Evidence: 1937-38 WPA two-story stone-veneer flat-roof building, 25x90 ft, west facade center door with sidelights/transom, two 6/6 windows each floor (upper pair nearer center), south side ten windows/floor in pairs, north second-floor paired windows, east center door, concrete cap, WPA shield. Photos viewed (west front).
MATCH: Chosen candidate 1 (score 20.0, dist 20.0m, area 214.4m2, 28.0x8.0m) by size convergence with documented 25x90ft=209m2; explicitly rejected nearest candidate 0 (18m, 74.7m2, far too small). Score<34 so identity_held assumptive. Anchor = footprint ring vertex-mean, never NRHP point.
Frame angle 0 deg; explicit dimensions/features from evidence; no procedural generator."""
import math, sys
from pathlib import Path
REF="07001264"; NAME='Gould Community Building'; GERS="58f46a6a-4f13-4576-85a0-01c92e6be906"
ANG=0; EAVE=7.0; TOTAL=7.4
WALL=[0.72, 0.66, 0.55, 1]; ROOF=[0.45, 0.45, 0.43, 1]; ACCENT=[0.25, 0.23, 0.2, 1]; TEXTURE="stone"
ANCHOR=(-99.77316810,34.67034040)
FOOTPRINTS=[{'gersId': '58f46a6a-4f13-4576-85a0-01c92e6be906', 'version': 4, 'outline': [[-99.7730152, 34.6703736], [-99.7733199, 34.6703767], [-99.773321, 34.6703072], [-99.7730163, 34.6703041], [-99.7730152, 34.6703736]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000e6d3be1479f158c0070d58cdce55414025f6bf127ef158c00d4059e7ce554140d7135d177ef158c0fd2257a0cc55414098f15b1979f158c0f7ef5586cc554140e6d3be1479f158c0070d58cdce554140",-99.77316810,34.67034040)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-14,14,-4,4,0,EAVE)
    s.box(-14.2,14.2,-4.2,4.2,EAVE,TOTAL,mat='roof')
#STAGE2
    Wf=((-14,-4),(-14,4)); Sf=((14,-4),(-14,-4)); Nf=((-14,4),(14,4)); Ef=((14,4),(14,-4))
    s.win(Wf,0.5,1.5,0.2,2.9,'door'); s.win(Wf,0.22,1.0,1.1,2.9); s.win(Wf,0.78,1.0,1.1,2.9)
    s.win(Wf,0.32,1.0,4.2,6.1); s.win(Wf,0.68,1.0,4.2,6.1)
    for i in range(10):
        t=0.06+i*0.097; s.win(Sf,t,0.95,1.1,2.9); s.win(Sf,t,0.95,4.2,6.1); s.win(Nf,t,0.95,4.2,6.1)
    s.win(Ef,0.5,1.1,0.2,2.7,'door')
#STAGE3
    s.band(-14,14,-4,4,6.75,7.0,mat='trim',off=0.08)
    s.box(-14.12,-14.02,-1.9,-1.4,1.5,2.1,mat='accent')  # WPA shield plaque, lettering not modelled
    s.steps(Wf,0.5,w=2.2,top=0.3,n=2)

    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.0m/total 7.4m from stories in nomination + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
