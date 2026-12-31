#!/usr/bin/env python3
"""Sunnyside Farm Barn (95001550), Approximately 1.7 mi. W of Mandan, 0.5 mi. S of W. Main St. on S side of Dead Heart Slough, Mandan.
Evidence: Two-story wood-frame dairy barn, concrete foundation, trussed gambrel roof, rectangular long narrow plan 36x180ft main axis north-south, horizontal drop siding with corner boards, overhanging eaves exposed rafter tails beadboard soffits, hay hood at each gable peak over hay-loft doors, five shed dormers evenly along each roof side, all exterior woodwork white. Section 7 + Photos read/viewed 2026-12-30.
Match: score 39.5 >=34, 0.5m from NRHP point, 715.6m2, 56.2x12.6m vs nomination 180x36ft. Anchor = footprint ring vertex-mean, never NRHP point.
Frame u at ANG degrees from east, v 90deg CCW from u; U0/U1/V0/V1 are the
footprint extents in that frame. No procedural generator; explicit massing,
identity and finish below from the evidence above. Rounds: stage-1 massing,
stage-2 identity/openings, stage-3 materials/finish candidate (no stage-4;
separate judge follows, no self-judging)."""
import math, sys
from pathlib import Path
REF='95001550'; NAME='Sunnyside Farm Barn'; GERS='2a9e2bc4-6edb-499e-9855-64b2e397e410'
ANG=89; EAVE=5.0; TOTAL=10.6
WALL=[0.93, 0.91, 0.86, 1]; ROOF=[0.5, 0.48, 0.45, 1]; ACCENT=[0.6, 0.55, 0.48, 1]; TEXTURE='clapboard'
ANCHOR=(-100.9472954, 46.820795)
FOOTPRINTS=[
 {"gersId": '2a9e2bc4-6edb-499e-9855-64b2e397e410', "version": 4, "outline": [[-100.947369, 46.820593], [-100.947203, 46.82059], [-100.947185, 46.821098], [-100.947351, 46.821101], [-100.947369, 46.820593]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000005000000a10f96b1a13c59c0cc2901310969474014eb54f99e3c59c05bb6d61709694740c190d5ad9e3c59c0cf6740bd196947404eb51666a13c59c040db6ad619694740a10f96b1a13c59c0cc29013109694740',-100.9472954,46.820795)
T,_th=uv_transform(ANG)
_c,_s=math.cos(math.radians(ANG)),math.sin(math.radians(ANG))
UV=[(x*_c+y*_s,-x*_s+y*_c) for x,y in PTS]
U0=min(p[0] for p in UV); U1=max(p[0] for p in UV)
V0=min(p[1] for p in UV); V1=max(p[1] for p in UV)
WD=U1-U0; DP=V1-V0; CU=(U0+U1)/2; CV=(V0+V1)/2
SEG_S=((U0,V0),(U1,V0)); SEG_N=((U1,V1),(U0,V1))
SEG_E=((U1,V0),(U1,V1)); SEG_W=((U0,V1),(U0,V0))
def make():
    return UVSculptor(PTS,T,_th)
def massing(s):
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_gable(U0,U1,V0,V1,EAVE,TOTAL,axis="u")

def identity(s):
    s.win(SEG_S,0.5,3.4,0.2,3.4,"door")
    s.win(SEG_N,0.5,3.4,0.2,3.4,"door")
    s.win(SEG_S,0.5,2.2,5.6,8.2,"door")
    s.win(SEG_N,0.5,2.2,5.6,8.2,"door")
    for i in range(9):
        t=(i+0.5)/9
        s.win(((U0,V0),(U1,V0)),t,0.95,1.6,3.0)
        s.win(((U0,V1),(U1,V1)),t,0.95,1.6,3.0)
    for t in (0.22,0.78): s.win(SEG_S,t,0.95,1.6,3.0)

def finish(s):
    for i in range(5):
        u=U0+WD*(i+0.5)/5
        s.box(u-1.5,u+1.5,V0+0.4,V0+2.9,6.1,7.5,mat="wall")  # shed dormers
        s.box(u-1.5,u+1.5,V1-2.9,V1-0.4,6.1,7.5,mat="wall")
        s.box(u-1.65,u+1.65,V0+0.25,V0+3.05,7.5,7.75,mat="roof")
        s.box(u-1.65,u+1.65,V1-3.05,V1-0.25,7.5,7.75,mat="roof")
    s.box(U0-0.9,U0+0.2,CV-1.3,CV+1.3,8.6,9.5,mat="wall")  # hay hoods
    s.box(U1-0.2,U1+0.9,CV-1.3,CV+1.3,8.6,9.5,mat="wall")
    s.band(U0,U1,V0,V1,0,0.5,mat="accent",off=0.05)

def build():
    s=make(); massing(s); identity(s); finish(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 5.0m; gambrel ridge total 10.6m from photos.',photo_credit='NRHP nomination Photos PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
