#!/usr/bin/env python3
"""Welk, Ludwig and Christina, Homestead (93001102), 2.5 NW of Strasburg, Strasburg.
Evidence read/viewed 2026-12-30: 1899 house facing southwest, axes generally NW-SE, three linear rooms, exterior about 29x38ft, gabled 11x11ft Vorhausl at west end of southwest front, mud-brick walls with horizontal clapboard, shake/wood-shingle gable roof, brick chimney between kitchen/living room, exterior attic stair NW end, windows mainly SW/SE, deep sills. Photos: white one-story gabled house, front vorhausl, chimney, sparse windows. Section 7 + Photos read/viewed.
Match: certain: score 36.8, polygon-overlap 1.00, house footprint 113.2m2; house only modelled, summer kitchen/outhouse/granary-garage/blacksmith shop/barn not modelled, homestead complex flagged. Anchor = footprint ring vertex-mean, never NRHP point.
Frame u at ANG degrees from east, v 90deg CCW from u; U0/U1/V0/V1 are the
footprint extents in that frame. No procedural generator; explicit massing,
identity and finish below from the evidence above. Rounds: stage-1 massing,
stage-2 identity/openings, stage-3 materials/finish candidate (no stage-4;
separate judge follows, no self-judging). Stage-5 fix round 2026-12-30 addressing the independent judge's largest discrepancy (see README stage-5 note); regression-checked, regular openings kept."""
import math, sys
from pathlib import Path
REF='93001102'; NAME='Welk, Ludwig and Christina, Homestead'; GERS='3ea8467f-f6c0-496f-ae14-8bbc956d4344'
ANG=-39; EAVE=3.1; TOTAL=5.05
WALL=[0.92, 0.9, 0.85, 1]; ROOF=[0.42, 0.36, 0.3, 1]; ACCENT=[0.22, 0.24, 0.26, 1]; TEXTURE='clapboard'
ANCHOR=(-100.20746733333334,46.150346500000005)
FOOTPRINTS=[
 {"gersId": '3ea8467f-f6c0-496f-ae14-8bbc956d4344', "version": 4, "outline": [[-100.207468, 46.150363], [-100.207507, 46.150392], [-100.207571, 46.15035], [-100.207455, 46.150266], [-100.207363, 46.150326], [-100.20744, 46.150382], [-100.207468, 46.150363]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000007000000dcbddc27470d59c0a4c343183f1347403bac70cb470d59c03eca880b401347404626e0d7480d59c0107a36ab3e134740111956f1460d59c0b2d991ea3b134740a1d9756f450d59c087dee2e13d13474077f86bb2460d59c01bf4a5b73f134740dcbddc27470d59c0a4c343183f134740',-100.20746733333334,46.150346500000005)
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
    s.walls(U0,U1,V0+1.5,V1,0,EAVE)  # main linear house, SW front at V0+1.5
    s.roof_gable(U0,U1,V0+1.5,V1,EAVE,TOTAL,axis="u",over=0.35)
    s.walls(U0+0.35,U0+3.7,V0,V0+3.1,0,2.9)  # 11x11ft gabled Vorhausl
    s.roof_gable(U0+0.35,U0+3.7,V0,V0+3.1,2.9,4.55,axis="v",over=0.3)

def identity(s):
    s.win(((U0+0.4,V0),(U0+3.75,V0)),0.5,1.1,0.15,2.35,"door")
    for t in (0.4,0.58,0.76,0.92):  # SW front rhythm, deep sills
        s.win(((U0,V0+1.5),(U1,V0+1.5)),t,0.95,1.0,2.5)
        u=U0+WD*t; s.box(u-0.62,u+0.62,V0+1.32,V0+1.52,0.88,1.02,mat="trim")
    for t in (0.28,0.55,0.82): s.win(SEG_E,t,0.95,1.0,2.5)  # SE rhythm
    s.win(SEG_N,0.55,0.9,1.05,2.45)
    s.win(SEG_W,0.62,0.8,1.05,2.3)
    s.win(((U0+0.35,V0+3.1),(U0+0.35,V0)),0.5,0.8,1.05,2.35)  # Vorhausl NW window

def finish(s):
    s.band(U0,U1,V0+1.5,V1,0.0,0.45,mat="trim",off=0.05)
    s.chimney(CU-0.6,CV+0.75,4.55,6.05,0.8,mat="roof")  # brick chimney
    for i in range(8):  # exterior attic stair, NW end
        s.box(U0-0.95,U0-0.08,V0+2.0+i*0.42,V0+2.48+i*0.42,0,0.38+0.34*i,mat="trim")
    s.box(U0-1.02,U0-0.9,V0+1.95,V0+5.45,1.15,1.28,mat="accent")  # stair rail
    s.steps(((U0+0.4,V0),(U0+3.75,V0)),0.5,w=1.7,top=0.3,n=2)

def build():
    s=make(); massing(s); identity(s); finish(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 3.1m one-story, ridge 5.05m stage-5 (lowered from 5.9m roof-heavy read), 29ft width.',photo_credit='NRHP nomination Photos PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
