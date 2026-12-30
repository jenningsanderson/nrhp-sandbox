#!/usr/bin/env python3
"""Bradford Hotel (87001766), 18 Fourth Ave. W., Lisbon.
Evidence: Three full stories over partially raised basement, rectangular T-shaped 12,320sqft brick hotel, symmetrical window locations, flat roof with parapet and small corbel, high basement windows in concrete area wells with wrought-iron spindle fences, stone trim. Section 7 + Photos read/viewed 2026-12-30.
Match: held ambiguous: nearest 290.1m2 T-plan footprint 4.8m from point chosen over 276.4m2 rival 5.4m NE; three-story T form converges, identity not certain. Anchor = footprint ring vertex-mean, never NRHP point.
Frame u at ANG degrees from east, v 90deg CCW from u; U0/U1/V0/V1 are the
footprint extents in that frame. No procedural generator; explicit massing,
identity and finish below from the evidence above. Rounds: stage-1 massing,
stage-2 identity/openings, stage-3 materials/finish candidate (no stage-4;
separate judge follows, no self-judging)."""
import math, sys
from pathlib import Path
REF='87001766'; NAME='Bradford Hotel'; GERS='30acd565-a5b4-4ad4-b361-455f22b7c697'
ANG=0; EAVE=10.5; TOTAL=11.2
WALL=[0.42, 0.2, 0.15, 1]; ROOF=[0.32, 0.3, 0.29, 1]; ACCENT=[0.16, 0.18, 0.2, 1]; TEXTURE='brick'
ANCHOR=(-97.6826379333, 46.4427187333)
FOOTPRINTS=[
 {"gersId": '30acd565-a5b4-4ad4-b361-455f22b7c697', "version": 2, "outline": [[-97.6825873, 46.4427894], [-97.6827009, 46.4427892], [-97.6827006, 46.4427093], [-97.6828044, 46.4427092], [-97.6828042, 46.4426312], [-97.6824847, 46.4426317], [-97.682485, 46.4427097], [-97.682587, 46.4427095], [-97.6825873, 46.4427894]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('010300000001000000090000008e8aa482af6b58c0fb01b452ad384740c99c1d5fb16b58c0d1820651ad3847406a7ddb5db16b58c04991c6b2aa38474027e43911b36b58c0b5d1efb1aa38474093246310b36b58c03918a023a83847404ea14ed4ad6b58c021d6d127a8384740adc090d5ad6b58c09d8f21b6aa3847402f6b6281af6b58c0731074b4aa3847408e8aa482af6b58c0fb01b452ad384740',-97.6826379333,46.4427187333)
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
    s.prism(UV,0,EAVE,cap="roof")
    s.prism(UV,EAVE,TOTAL,mat="wall",cap="roof")

def identity(s):
    for h0,h1 in ((3.9,6.0),(7.3,9.4)):
        for t in (0.1,0.24,0.38,0.5,0.62,0.76,0.9): s.win(SEG_S,t,1.05,h0,h1)
        for t in (0.25,0.5,0.75): s.win(((U1,V0),(U1,-1.0)),t,1.0,h0,h1); s.win(((U0,-1.0),(U0,V0)),t,1.0,h0,h1)
    s.win(SEG_S,0.5,1.7,0.9,3.3,"door")
    for t in (0.16,0.84): s.win(SEG_S,t,2.2,1.1,3.2)
    for t in (0.1,0.3,0.7,0.9): s.win(SEG_S,t,0.9,0.25,1.0)

def finish(s):
    for u in (U0+0.35,U1-0.35): s.box(u-0.3,u+0.3,V0-0.12,V0+0.25,0.85,10.5,mat="trim")
    s.steps(SEG_S,0.5,w=2.4,top=0.9,n=4)
    # stage-5 fix: solid T-plan roof/parapet following footprint (no floating rectangle), area wells/fences
    s.box(U0,U1,V0,-1.0,EAVE-0.05,TOTAL,mat="roof")  # front bar flat roof, solid
    s.box(-4.8,3.9,-1.0,V1,EAVE-0.05,TOTAL,mat="roof")  # rear stem flat roof, solid
    s.prism(UV,10.0,10.55,mat="trim")  # corbel course following T outline
    s.prism(UV,0,0.85,mat="accent")  # stone-trim basement following T outline
    for h0,h1 in ((3.9,6.0),(7.3,9.4)):
        for t in (0.22,0.5,0.78):
            s.win(((3.9,-1.0),(3.9,V1)),t,1.0,h0,h1); s.win(((-4.8,V1),(-4.8,-1.0)),t,1.0,h0,h1)
        for t in (0.3,0.7): s.win(((-4.8,V1),(3.9,V1)),t,1.0,h0,h1)
    for u in (U0+3.2,U0+7.5,U1-7.5,U1-3.2):  # basement area wells with iron spindle fences
        s.box(u-0.85,u+0.85,V0-0.75,V0+0.05,0,0.55,mat="accent")
        s.rail(((u-0.85,V0-0.7),(u+0.85,V0-0.7)),0.55,1.35,n=7)
    for t in (0.1,0.24,0.38,0.62,0.76,0.9):
        u=U0+WD*t; s.box(u-0.68,u+0.68,V0-0.16,V0+0.04,6.05,6.32,mat="trim"); s.box(u-0.68,u+0.68,V0-0.16,V0+0.04,9.45,9.72,mat="trim")

def build():
    s=make(); massing(s); identity(s); finish(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 10.5m three stories over raised basement; parapet total 11.2m.',photo_credit='NRHP nomination Photos PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
