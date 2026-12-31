#!/usr/bin/env python3
"""Mee, Joe, House (87000739), 265 W. Stewart, Willcox.
Evidence read/viewed: Ca.1920 Craftsman Bungalow, adobe/stucco, documented 40x30ft, off-centre entry, open porch with plain posts and gabled roof/wood-shingle pediment, front gable + side roof in photo, 1930s rear addition and guest house/garage not modelled. Inventory form + photo; Text is resubmission sheet only.
MATCH: Score 90 point-in-footprint area 403.5m2; footprint merged with rear addition/guest house, modelled documented 12.6x9.4m main house within footprint, merged flag. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 12.6m at 155.4deg, v depth 9.4m, modelled block offset (-1.9,0.7) within footprint; openings sit on modelled walls.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="87000739"; NAME='Mee, Joe, House'; GERS="654b1860-fcda-430c-a2a8-9373a1dda112"
ANG=155.4; EAVE=3.5; TOTAL=5.25; W=12.6; D=9.4; OX=-1.9; OY=0.7
WALL=[0.92, 0.88, 0.79, 1]; ROOF=[0.4, 0.36, 0.32, 1]; ACCENT=[0.48, 0.4, 0.32, 1]; TEXTURE="stucco"
ANCHOR=(-109.83368703,32.25496711)
FOOTPRINTS=[
 {'gersId': '654b1860-fcda-430c-a2a8-9373a1dda112', 'version': 4, 'outline': [[-109.8337507, 32.2550826], [-109.8338382, 32.2549216], [-109.8337187, 32.2548751], [-109.8336861, 32.254935], [-109.8335599, 32.2548859], [-109.8335049, 32.254987], [-109.8337507, 32.2550826]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000070000001861e52b5c755bc0ab63f08ba6204040f4c9e59a5d755bc0a2855f45a120404013a4ada55b755bc049884dbf9f2040404ea8f11c5b755bc08acdc7b5a120404073709f0b59755bc0135be619a020404091a3ef2458755bc0dcf3fc69a32040401861e52b5c755bc0ab63f08ba6204040",-109.83368703,32.25496711)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2+OX,D2+OY),(W2+OX,D2+OY)); Bk=((W2+OX,-D2+OY),(-W2+OX,-D2+OY))
Lf=((-W2+OX,-D2+OY),(-W2+OX,D2+OY)); Rt=((W2+OX,D2+OY),(W2+OX,-D2+OY))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2+OX,W2+OX,-D2+OY,D2+OY,0,EAVE)
    s.roof_gable(-W2+OX,W2+OX,-D2+OY,D2+OY,EAVE,TOTAL,axis='v',over=0.32)
    s.roof_gable(OX-0.5,W2+OX,-D2+OY+0.8,D2+OY,EAVE-0.25,TOTAL-0.85,axis='u',over=0.28)  # cross-gable, subordinate
    # Stage 2: openings/features on modelled walls
    s.win(F,0.62,1.15,0.2,2.65,'door')  # off-centre entry
    for t in (0.16,0.36,0.86): s.win(F,t,1.05,0.95,2.6)
    s.win(F,0.62,0.85,3.85,4.75)  # front gable window
    for t in (0.3,0.7):
        s.win(Lf,t,1.0,0.95,2.6); s.win(Rt,t,1.0,0.95,2.6); s.win(Bk,t,1.0,0.95,2.6)
    # Stage 3: materials/refinement (porches attached, documented features only)
    # attached gabled front porch (pediment) on plain posts
    # stage 5: gabled porch pediment over off-centre entry, plain posts, trim pediment face
    s.box(OX-0.9,W2+OX-0.2,D2+OY,D2+OY+2.5,0,0.28,mat='trim')
    for u in (OX-0.55,W2+OX-0.55): s.column(u,D2+OY+2.2,0.28,2.9,0.13)
    s.roof_gable(OX-1.15,W2+OX+0.05,D2+OY-0.1,D2+OY+2.75,2.9,4.15,axis='v',over=0.16)
    s.box(OX-0.7,W2+OX-0.4,D2+OY+2.45,D2+OY+2.62,2.9,3.25,mat='trim')
    s.win(((OX-0.7,D2+OY+2.62),(W2+OX-0.4,D2+OY+2.62)),0.5,0.6,3.3,3.85,'disc')
    s.rail(((OX-0.8,D2+OY+2.35),(W2+OX-0.35,D2+OY+2.35)),0.28,1.0,n=8)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.5m/total 5.25m from nomination form + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
