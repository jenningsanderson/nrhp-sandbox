#!/usr/bin/env python3
"""District No. 70--Hoff Rural School (08000233), Fire No. 6591 123rd Ave. NE (Norton Township), Adams.
Evidence read/viewed 2026-12-30: Hoff Rural School 1885 one-room school, rectangular gabled 1-story with attic, 27ft N-S x 19ft E-W plus 8ft south entry projection, 13.5ft ceiling, wood frame white 6in cedar lap siding, corner trim boards, symmetrical window pattern. Photos PDF is placeholder; photos embedded in Text PDF. Section 7 read.
Match: assumptive: nearest footprint 16.9m score 23.1, size matches 27x19ft+entry; held. Anchor = footprint ring vertex-mean, never NRHP point.
Frame u at ANG degrees from east, v 90deg CCW from u; X(f)/Y(f) map 0..1
across footprint UV extents; front facade at Y(vol y0). No procedural
generator; explicit massing, identity and finish below from the evidence
above. Rounds: stage-1 massing, stage-2 identity/openings, stage-3
materials/finish candidate (no stage-4; separate judge follows, no
self-judging)."""
import math, sys
from pathlib import Path
REF='08000233'; NAME='District No. 70--Hoff Rural School'; GERS='e8c4426c-0d20-4704-b29d-ca1d98cc7b51'
ANG=0.3; EAVE=4.0; TOTAL=6.6
WALL=[0.93, 0.91, 0.86, 1]; ROOF=[0.4, 0.36, 0.32, 1]; ACCENT=[0.3, 0.35, 0.4, 1]; TEXTURE='clapboard'
ANCHOR=(-97.9903057,48.36919575)
FOOTPRINTS=[
 {"gersId": 'e8c4426c-0d20-4704-b29d-ca1d98cc7b51', "version": 4, "outline": [[-97.9902672, 48.3692458], [-97.990345, 48.3692455], [-97.9903442, 48.3691457], [-97.9902664, 48.369146], [-97.9902672, 48.3692458]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('010300000001000000050000004c93ad89607f58c0ba974572432f484075b0fecf617f58c0fb58c16f432f484021b2a3cc617f58c0c17a922a402f4840f8945286607f58c080b9162d402f48404c93ad89607f58c0ba974572432f4840',-97.9903057,48.36919575)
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
    s.walls(X(0.12),X(0.88),Y(0.22),Y(0.97),0,4.0)
    s.roof_gable(X(0.12),X(0.88),Y(0.22),Y(0.97),4.0,6.6,axis="v")
    s.walls(X(0.32),X(0.68),Y(0.02),Y(0.24),0,3.2)
    s.roof_gable(X(0.32),X(0.68),Y(0.02),Y(0.24),3.2,4.6,axis="v")

def identity(s):
    s.win(((X(0.12),Y(0.22)),(X(0.88),Y(0.22))),0.250,1.0,1.3,3.3,"rect")
    s.win(((X(0.12),Y(0.22)),(X(0.88),Y(0.22))),0.750,1.0,1.3,3.3,"rect")
    s.win(((X(0.88),Y(0.22)),(X(0.88),Y(0.97))),0.167,1.0,1.3,3.3,"rect")
    s.win(((X(0.12),Y(0.97)),(X(0.12),Y(0.22))),0.167,1.0,1.3,3.3,"rect")
    s.win(((X(0.88),Y(0.22)),(X(0.88),Y(0.97))),0.500,1.0,1.3,3.3,"rect")
    s.win(((X(0.12),Y(0.97)),(X(0.12),Y(0.22))),0.500,1.0,1.3,3.3,"rect")
    s.win(((X(0.88),Y(0.22)),(X(0.88),Y(0.97))),0.833,1.0,1.3,3.3,"rect")
    s.win(((X(0.12),Y(0.97)),(X(0.12),Y(0.22))),0.833,1.0,1.3,3.3,"rect")

def finish(s):
    s.chimney(X(0.5),Y(0.8),4.8,6.95,0.45)
    s.steps(((X(0.12),Y(0.22)),(X(0.88),Y(0.22))),0.5,w=2.8,top=0.75,n=3)

def stage5(s):
# corner trim boards, symmetrical sash rhythm, entry projection trim
    for fx,fy in ((0.12,0.22),(0.88,0.22),(0.12,0.97),(0.88,0.97)):
        s.box(X(fx)-0.16,X(fx)+0.16,Y(fy)-0.16,Y(fy)+0.16,0,4.0,mat="trim")
    for t in (0.25,0.5,0.75):
        s.win(((X(0.88),Y(0.22)),(X(0.88),Y(0.97))),t,1.0,1.3,3.3,"rect")
        s.win(((X(0.12),Y(0.97)),(X(0.12),Y(0.22))),t,1.0,1.3,3.3,"rect")
    s.win(((X(0.32),Y(0.02)),(X(0.68),Y(0.02))),0.5,1.25,0.1,3.0,"door")
    s.band(X(0.12),X(0.88),Y(0.22),Y(0.97),3.75,4.02,mat="trim",off=0.05)

def build():
    s=make(); massing(s); identity(s); finish(s); stage5(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 4.0m, total 6.6m from Section 7/photo proportions; Overture height 5.228423118591309.',photo_credit='NRHP nomination Photos PDF / Section 7')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))  # stage-5: documented wall colour as baseColorFactor over near-white texture, so renders show it (not renderer tan)
if __name__=="__main__":
    main()
