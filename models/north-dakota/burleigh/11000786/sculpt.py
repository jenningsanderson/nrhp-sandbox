#!/usr/bin/env python3
"""Florence Lake School No. 3 (11000786), 10 mi. N. of Wing off ND 14, Wing.
Evidence read/viewed 2026-12-30: 1-story hip-roofed school box 35x20ft, narrow lap siding, decorative corner pilasters with built-up caps, south entrance vestibule (drop siding) with steep shingled dormer/arch cutout/brackets, single windows E/W (four large east originally), 30in eave overhang, rear shed dependency. Photos not digitized (text only). Sole footprint within 700m, 218m from GIS point, reassigned.
Match: reassigned sole footprint 218m; text-only; held. Anchor = footprint ring vertex-mean, never NRHP point.
Frame u=east, v=north; X(f)/Y(f) map 0..1 across footprint UV extents. No procedural
generator; explicit massing, identity and finish below from the evidence above. Rounds:
stage-1 massing, stage-2 identity/openings, stage-3 materials/finish candidate (no
stage-4; separate judge follows, no self-judging)."""
import math, sys
from pathlib import Path
REF='11000786'; NAME='Florence Lake School No. 3'; GERS='f94fe916-a979-460d-96be-af60b03eb897'
ANG=0; EAVE=3.9; TOTAL=6.2
WALL=[0.9, 0.88, 0.82, 1]; ROOF=[0.4, 0.36, 0.32, 1]; ACCENT=[0.34, 0.4, 0.44, 1]; TEXTURE='clapboard'
ANCHOR=(-100.2836575, 47.2722415)
FOOTPRINTS=[
 {"gersId": 'f94fe916-a979-460d-96be-af60b03eb897', "version": 4, "outline": [[-100.283605, 47.272186], [-100.283605, 47.272297], [-100.28371, 47.272297], [-100.28371, 47.272186], [-100.283605, 47.272186]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000005000000dafe9595261259c0eb36a8fdd6a24740dafe9595261259c043e6caa0daa2474015e3fc4d281259c043e6caa0daa2474015e3fc4d281259c0eb36a8fdd6a24740dafe9595261259c0eb36a8fdd6a24740',-100.2836575,47.2722415)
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
    s.walls(X(0.15),X(0.85),Y(0.28),Y(0.92),0,3.9)
    s.roof_hip(X(0.15),X(0.85),Y(0.28),Y(0.92),3.9,6.2,inset=min(WD,DP)*0.22)
    s.walls(X(0.38),X(0.62),Y(0.06),Y(0.28),0,3.2)
    s.roof_gable(X(0.38),X(0.62),Y(0.06),Y(0.28),3.2,4.9,axis='v')
    s.walls(X(0.30),X(0.70),Y(0.92),Y(0.99),0,2.6)
    s.roof_shed_v(X(0.30),X(0.70),Y(0.92),Y(0.99),3.1,2.6)

def identity(s):
    s.win(((X(0.85),Y(0.28)),(X(0.85),Y(0.92))),0.125,1.15,1.1,3.35,"rect")
    s.win(((X(0.85),Y(0.28)),(X(0.85),Y(0.92))),0.375,1.15,1.1,3.35,"rect")
    s.win(((X(0.85),Y(0.28)),(X(0.85),Y(0.92))),0.625,1.15,1.1,3.35,"rect")
    s.win(((X(0.15),Y(0.92)),(X(0.15),Y(0.28))),0.167,1.0,1.2,3.2,"rect")
    s.win(((X(0.15),Y(0.92)),(X(0.15),Y(0.28))),0.500,1.0,1.2,3.2,"rect")
    s.win(((X(0.15),Y(0.92)),(X(0.15),Y(0.28))),0.833,1.0,1.2,3.2,"rect")
    s.win(((X(0.62),Y(0.06)),(X(0.38),Y(0.06))),0.500,1.1,0.2,2.6,"door")
    s.win(((X(0.15),Y(0.92)),(X(0.85),Y(0.92))),0.250,1.0,1.2,3.2,"rect")
    s.win(((X(0.15),Y(0.92)),(X(0.85),Y(0.92))),0.750,1.0,1.2,3.2,"rect")
    s.win(((X(0.38),Y(0.06)),(X(0.62),Y(0.06))),0.5,0.7,3.3,4.3,'arch')

def finish(s):
    s.band(X(0.15),X(0.85),Y(0.28),Y(0.92),0,0.55,mat='trim',off=0.06)
    s.steps(((X(0.38),Y(0.06)),(X(0.62),Y(0.06))),0.5,w=1.6,top=0.55,n=3)

    # stage-5 fix (judge-k largest discrepancy; regression-checked vs stage-3)
    for f in (0.875,): s.win(((X(0.85),Y(0.28)),(X(0.85),Y(0.92))),f,1.15,1.1,3.35)  # four large east windows
    for x,y in ((0.15,0.28),(0.15,0.92),(0.85,0.28),(0.85,0.92)): s.box(X(x)-0.22,X(x)+0.22,Y(y)-0.22,Y(y)+0.22,0,3.9,mat='trim')  # corner pilasters
    s.brackets(((X(0.38),Y(0.05)),(X(0.62),Y(0.05))),3.25,n=5)  # vestibule dormer brackets
def build():
    s=make(); massing(s); identity(s); finish(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 3.9m, total 6.2m from Section 7/photo proportions; Overture height None.',photo_credit='NRHP nomination Photos PDF / Section 7 (substitute sources noted where not digitized)')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))  # stage-5: documented wall colour as baseColorFactor over near-white texture
if __name__=="__main__":
    main()
