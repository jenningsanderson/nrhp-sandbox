#!/usr/bin/env python3
"""Hopkins Feed and Seed Store (08000728), 301 E. 3rd St., Texarkana.
Evidence: c1922 one-story brick vernacular commercial feed/seed store, flat tar roof brick parapet, beveled SW corner entry facing Wood/3rd, front plate-glass band with recessed entries+transoms, cast-iron storefront columns, tall 4/6 metal awning windows sides/rear, plate glass wrapping NE side. Section 7 read. Chosen rectangle lacks bevel - flagged.
MATCH: score 25.6 dist 14.4m area 403m2 nearest 31.0x13.2m; assumptive <=25m identity_held; rejected 384m2 NE candidate across alley.
Frame: u width 31.0m at -150deg, v depth 13.2m, front facade at +v (U0..U1 x V0..V1 extents from footprint outline in metres, offset from vertex-mean anchor).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="08000728"; NAME="Hopkins Feed and Seed Store"; GERS="ed7d4893-4617-4d4c-acde-bc3287b6da4c"
ANG=-150; EAVE=4.6; TOTAL=5.3; W=31.0; D=13.2
U0=-15.5; U1=15.5; V0=-6.6; V1=6.6
WALL=[0.55, 0.32, 0.24, 1]; ROOF=[0.36, 0.34, 0.33, 1]; ACCENT=[0.2, 0.22, 0.24, 1]; TEXTURE="brick"
ANCHOR=(-94.03596560,33.42537868)
FOOTPRINTS=[
 {'gersId': 'ed7d4893-4617-4d4c-acde-bc3287b6da4c', 'version': 2, 'outline': [[-94.0358558, 33.425499], [-94.0361455, 33.4253604], [-94.0360754, 33.4252583], [-94.0357857, 33.425397], [-94.0358558, 33.425499]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000cd1720764b8257c088bd50c076b6404072193735508257c0ba81a73572b640402bcc310f4f8257c0216d2ddd6eb6404087ca1a504a8257c08368ad6873b64040cd1720764b8257c088bd50c076b64040",-94.03596560,33.42537868)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); B=((U1,V0),(U0,V0)); L=((U0,V0),(U0,V1)); R=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)

    s.walls(U0,U1,V0,V1,0,4.6)
    s.box(U0,U1,V0,V1,4.6,4.85,mat='roof')
    s.band(U0,U1,V0,V1,4.6,5.3,mat='wall',off=0.05)
# STAGE2
    for t in (0.12,0.28,0.44,0.62,0.78): s.win(F,t,3.4,0.6,3.9)
    for t in (0.36,0.54,0.88): s.win(F,t,1.6,0.2,3.6,'door')
    s.win(F,0.97,1.5,0.2,3.6,'door')  # beveled-corner entry, at SW end of front
    for t in (0.2,0.45,0.7,0.9): s.win(B,t,1.4,1.2,3.9)
    for t in (0.3,0.65): s.win(L,t,1.4,1.2,3.9); s.win(R,t,1.8,0.7,3.9)
# STAGE3
    s.band(U0,U1,V0,V1,5.05,5.32,mat='trim',off=0.13)
    s.box(U0,U1,V1,V1+0.18,3.95,4.35,mat='trim')
    for u in (-13,-8,-3,2,7,12): s.column(u,V1+0.25,0,4.0,0.14,mat='accent')
    s.box(13.2,15.7,6.6,6.9,3.9,4.6,mat='accent')  # corner entry header marking bevel location
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.6m/total 5.3m from nomination form, storey count and photo proportion; Overture height 3.65m.",photo_credit="NRHP nomination Text PDF photo sheets / Section 7")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
