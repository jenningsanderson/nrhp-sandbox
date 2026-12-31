#!/usr/bin/env python3
"""Humphreys Drugstore Building (92000797), 106 E. 2nd St., Grandfield.
Evidence: c.1914 one-story 25ft buff-brick Early Commercial drugstore, recessed entry pair wood doors sidelights, two display windows, five DRUGS transoms (lettering not modelled), flat wood canopy, prism-glass clerestory, raised brick sign panel, corbelled red/buff row, plain cornice capped pilasters. Photos viewed.
MATCH: REJECT point-in Winchell Insurance footprint; choose named HUMPHREYS DRUG STORE score54.6 dist5.2 area158 (25ft front); GERS 8a10ea4c-ee22-4cbd-9053-69225fc03d72 v1 score 54.6 dist 5.2m area 157.7m2.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u 7.9m at 181.6deg, v depth 20.9m, front at +v, centre offset (-0.04,-0.07).
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="92000797"; NAME='Humphreys Drugstore Building'; GERS="8a10ea4c-ee22-4cbd-9053-69225fc03d72"
ANG=181.6; EAVE=5.2; TOTAL=5.7; W=7.9; D=20.9; CU=-0.04; CV=-0.07
WALL=[0.72, 0.6, 0.44, 1]; ROOF=[0.45, 0.43, 0.4, 1]; ACCENT=[0.25, 0.3, 0.32, 1]; TEXTURE="brick"
ANCHOR=(-98.68297477,34.23104925)
FOOTPRINTS=[{'gersId': '8a10ea4c-ee22-4cbd-9053-69225fc03d72', 'version': 1, 'outline': [[-98.6829344, 34.2311421], [-98.6830204, 34.2311433], [-98.6830121, 34.2309552], [-98.6829322, 34.2309564], [-98.6829344, 34.2311421]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000000e547c32b5ab58c0481d7810961d41400e20329bb6ab58c04218891a961d41406d116278b6ab58c0aa6ba3f08f1d4140a9184229b5ab58c0a466b4fa8f1d41400e547c32b5ab58c0481d7810961d4140",-98.68297477,34.23104925)
T0,_th=uv_transform(ANG)
def T(u,v): return T0(u+CU,v+CV)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.box(-W2-.15,W2+.15,-D2-.15,D2+.15,EAVE,TOTAL,mat='roof')
    # Stage 2: openings/features
    s.win(F,.5,1.9,.15,3.0,'door')
    for t in (.18,.82): s.win(F,t,2.3,.65,3.05)
    for t in (.3,.42,.5,.58,.7): s.win(F,t,.75,3.25,3.85)
    s.win(Bk,.5,1.8,.2,2.8,'door')
    # Stage 3: materials/refinement
    s.box(-W2,W2,D2,D2+1.15,3.35,3.55,mat='trim')
    for u in (-W2+.35,W2-.35): s.box(u-.35,u+.35,D2-.05,D2+.28,0,5.55,mat='wall')
    s.band(-W2,W2,-D2,D2,5.05,5.35,mat='trim',off=.1)
    s.box(-W2+1,W2-1,D2,D2+.14,4.25,4.95,mat='wall')
    for t in (.2,.35,.5,.65,.8): s.win(F,t,.9,3.95,4.25)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.2m/total 5.7m from story count, nomination dims and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
