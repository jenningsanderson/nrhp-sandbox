#!/usr/bin/env python3
"""Webb Brothers Block (83004060), 317 E. Main Ave., Bismarck.
Evidence read/viewed 2026-12-30: Webb Brothers Block: 2-story Classical Revival brick, red sandstone sills/heads, north facade A-B-A-C-A rhythm, east A-B-A, squared parapets corbelled dentils/ornate friezes/heavy cornices, gabled parapet B bay east, wreath/garland friezes, 1/1 upper sash, altered ground floor. Photo viewed (from northeast). Footprint 2648m2 merged; NE portion modelled.
Match: merged footprint; portion modelled, held. Anchor = footprint ring vertex-mean, never NRHP point.
Frame u=east, v=north; X(f)/Y(f) map 0..1 across footprint UV extents. No procedural
generator; explicit massing, identity and finish below from the evidence above. Rounds:
stage-1 massing, stage-2 identity/openings, stage-3 materials/finish candidate (no
stage-4; separate judge follows, no self-judging)."""
import math, sys
from pathlib import Path
REF='83004060'; NAME='Webb Brothers Block'; GERS='433a6b59-5ec3-46a4-aeff-54b7cf28682e'
ANG=0; EAVE=8.6; TOTAL=9.8
WALL=[0.64, 0.46, 0.36, 1]; ROOF=[0.44, 0.42, 0.4, 1]; ACCENT=[0.62, 0.36, 0.3, 1]; TEXTURE='brick'
ANCHOR=(-100.7867833, 46.8051184)
FOOTPRINTS=[
 {"gersId": '433a6b59-5ec3-46a4-aeff-54b7cf28682e', "version": 2, "outline": [[-100.7863281, 46.8053239], [-100.7875274, 46.8053358], [-100.7875325, 46.8050932], [-100.7867291, 46.8050852], [-100.7867314, 46.8049804], [-100.7865433, 46.8049785], [-100.7865412, 46.8050762], [-100.7863334, 46.8050742], [-100.7863281, 46.8053239]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000009000000415b1833533259c0f59782da146747400ded52d9663259c025a6553e156747406002b7ee663259c0b21d424b0d674740f0d302c5593259c02f3f26080d6747401f6fa8ce593259c0e3f5059909674740d498b5b9563259c0d7bd15890967474039bde6b0563259c0dce4a6bc0c67474029305349533259c03beddfab0c674740415b1833533259c0f59782da14674740',-100.7867833,46.8051184)
T,_th=uv_transform(ANG)
_c,_s=math.cos(math.radians(ANG)),math.sin(math.radians(ANG))
UV=[(x*_c+y*_s,-x*_s+y*_c) for x,y in PTS]
U0=min(p[0] for p in UV); U1=max(p[0] for p in UV)
V0=min(p[1] for p in UV); V1=max(p[1] for p in UV)
WD=U1-U0; DP=V1-V0; CU=(U0+U1)/2; CV=(V0+V1)/2
def X(f): return U0+f*WD
def Y(f): return V0+f*DP
def make(): return UVSculptor(PTS,T,_th)
def massing(s):
    s.walls(X(0.38),X(0.97),Y(0.14),Y(0.90),0,8.6)
    s.box(X(0.38),X(0.97),Y(0.14),Y(0.90),8.6,9.5,mat='roof')
    s.box(X(0.60),X(0.76),Y(0.86),Y(0.94),8.6,9.7,mat='wall')
    s.pyramid(X(0.68),Y(0.90),3.6,1.2,9.7,10.6,mat='wall')
    s.box(X(0.93),X(0.99),Y(0.40),Y(0.64),8.6,9.7,mat='wall')

def identity(s):
    s.win(((X(0.38),Y(0.90)),(X(0.97),Y(0.90))),0.056,1.3,0.7,3.9,"rect")
    s.win(((X(0.38),Y(0.90)),(X(0.97),Y(0.90))),0.167,1.3,0.7,3.9,"rect")
    s.win(((X(0.38),Y(0.90)),(X(0.97),Y(0.90))),0.278,1.3,0.7,3.9,"rect")
    s.win(((X(0.38),Y(0.90)),(X(0.97),Y(0.90))),0.389,1.3,0.7,3.9,"rect")
    s.win(((X(0.38),Y(0.90)),(X(0.97),Y(0.90))),0.500,1.3,0.15,3.10,"door")
    s.win(((X(0.38),Y(0.90)),(X(0.97),Y(0.90))),0.611,1.3,0.7,3.9,"rect")
    s.win(((X(0.38),Y(0.90)),(X(0.97),Y(0.90))),0.722,1.3,0.7,3.9,"rect")
    s.win(((X(0.38),Y(0.90)),(X(0.97),Y(0.90))),0.833,1.3,0.7,3.9,"rect")
    s.win(((X(0.38),Y(0.90)),(X(0.97),Y(0.90))),0.944,1.3,0.7,3.9,"rect")
    s.win(((X(0.38),Y(0.90)),(X(0.97),Y(0.90))),0.056,1.3,5.0,7.8,"rect")
    s.win(((X(0.38),Y(0.90)),(X(0.97),Y(0.90))),0.167,1.3,5.0,7.8,"rect")
    s.win(((X(0.38),Y(0.90)),(X(0.97),Y(0.90))),0.278,1.3,5.0,7.8,"rect")
    s.win(((X(0.38),Y(0.90)),(X(0.97),Y(0.90))),0.389,1.3,5.0,7.8,"rect")
    s.win(((X(0.38),Y(0.90)),(X(0.97),Y(0.90))),0.500,1.3,5.0,7.8,"rect")
    s.win(((X(0.38),Y(0.90)),(X(0.97),Y(0.90))),0.611,1.3,5.0,7.8,"rect")
    s.win(((X(0.38),Y(0.90)),(X(0.97),Y(0.90))),0.722,1.3,5.0,7.8,"rect")
    s.win(((X(0.38),Y(0.90)),(X(0.97),Y(0.90))),0.833,1.3,5.0,7.8,"rect")
    s.win(((X(0.38),Y(0.90)),(X(0.97),Y(0.90))),0.944,1.3,5.0,7.8,"rect")
    s.win(((X(0.97),Y(0.14)),(X(0.97),Y(0.90))),0.100,1.3,0.7,3.9,"arch")
    s.win(((X(0.97),Y(0.14)),(X(0.97),Y(0.90))),0.300,1.3,0.7,3.9,"arch")
    s.win(((X(0.97),Y(0.14)),(X(0.97),Y(0.90))),0.500,1.3,0.7,3.9,"arch")
    s.win(((X(0.97),Y(0.14)),(X(0.97),Y(0.90))),0.700,1.3,0.7,3.9,"arch")
    s.win(((X(0.97),Y(0.14)),(X(0.97),Y(0.90))),0.900,1.3,0.7,3.9,"arch")
    s.win(((X(0.97),Y(0.14)),(X(0.97),Y(0.90))),0.100,1.3,5.0,7.8,"rect")
    s.win(((X(0.97),Y(0.14)),(X(0.97),Y(0.90))),0.300,1.3,5.0,7.8,"rect")
    s.win(((X(0.97),Y(0.14)),(X(0.97),Y(0.90))),0.500,1.3,5.0,7.8,"rect")
    s.win(((X(0.97),Y(0.14)),(X(0.97),Y(0.90))),0.700,1.3,5.0,7.8,"rect")
    s.win(((X(0.97),Y(0.14)),(X(0.97),Y(0.90))),0.900,1.3,5.0,7.8,"rect")
    s.win(((X(0.97),Y(0.14)),(X(0.38),Y(0.14))),0.100,1.1,1.0,3.4,"rect")
    s.win(((X(0.97),Y(0.14)),(X(0.38),Y(0.14))),0.300,1.1,1.0,3.4,"rect")
    s.win(((X(0.97),Y(0.14)),(X(0.38),Y(0.14))),0.500,1.1,1.0,3.4,"rect")
    s.win(((X(0.97),Y(0.14)),(X(0.38),Y(0.14))),0.700,1.1,1.0,3.4,"rect")
    s.win(((X(0.97),Y(0.14)),(X(0.38),Y(0.14))),0.900,1.1,1.0,3.4,"rect")
    s.win(((X(0.97),Y(0.14)),(X(0.38),Y(0.14))),0.100,1.1,5.0,7.8,"rect")
    s.win(((X(0.97),Y(0.14)),(X(0.38),Y(0.14))),0.300,1.1,5.0,7.8,"rect")
    s.win(((X(0.97),Y(0.14)),(X(0.38),Y(0.14))),0.500,1.1,5.0,7.8,"rect")
    s.win(((X(0.97),Y(0.14)),(X(0.38),Y(0.14))),0.700,1.1,5.0,7.8,"rect")
    s.win(((X(0.97),Y(0.14)),(X(0.38),Y(0.14))),0.900,1.1,5.0,7.8,"rect")

def finish(s):
    s.band(X(0.38),X(0.97),Y(0.14),Y(0.90),8.0,8.65,mat='trim',off=0.13)
    s.band(X(0.38),X(0.97),Y(0.14),Y(0.90),4.25,4.65,mat='accent',off=0.08)

    # stage-5 fix (judge-k largest discrepancy; regression-checked vs stage-3)
    for i,f in enumerate((0.42,0.54,0.66,0.78,0.90)): s.box(X(f)-0.38,X(f)+0.38,Y(0.888),Y(0.905),4.6,8.6,mat='accent')  # A-B-A-C-A north piers
    for f in (0.26,0.52,0.78): s.box(X(0.960),X(0.978),Y(f)-0.38,Y(f)+0.38,4.6,8.6,mat='accent')  # A-B-A east piers
    s.box(X(0.58),X(0.78),Y(0.84),Y(0.96),8.6,10.1,mat='wall'); s.pyramid(X(0.68),Y(0.90),4.2,1.4,10.1,11.3,mat='wall')  # gabled parapet bay enlarged, north
    s.box(X(0.94),X(0.995),Y(0.38),Y(0.66),8.6,10.1,mat='wall'); s.pyramid(X(0.955),Y(0.52),1.4,4.2,10.1,11.3,mat='wall')  # gabled parapet bay, east
    s.brackets(((X(0.38),Y(0.93)),(X(0.97),Y(0.93))),8.1,n=22); s.brackets(((X(0.99),Y(0.14)),(X(0.99),Y(0.90))),8.1,n=16)  # heavy dentil cornices
    for f in (0.48,0.60,0.72,0.84): s.win(((X(0.38),Y(0.90)),(X(0.97),Y(0.90))),f,0.8,7.0,7.9,'disc')  # wreath frieze discs
def build():
    s=make(); massing(s); identity(s); finish(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 8.6m, total 9.8m from Section 7/photo proportions; Overture height 6.346189975738525.',photo_credit='NRHP nomination Photos PDF / Section 7 (substitute sources noted where not digitized)')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))  # stage-5: documented wall colour as baseColorFactor over near-white texture
if __name__=="__main__":
    main()
