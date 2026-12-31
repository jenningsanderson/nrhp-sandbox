#!/usr/bin/env python3
"""Tufveson House (84002773), 426 4th Ave., NW, Minot.
Evidence read/viewed 2026-12-30: Tufveson House 2.5-story wood frame truncated hipped roof three gable peaks, cut fieldstone foundation, decorative shingled gable ends, wrap-around 1-story porch paneled skirt turned balustrade/newel Italianate brackets, six large beveled-glass fixed windows facade/east/west, Palladian window facade gable decorative shingles, 1/1 double-sash elsewhere, rear shed addition/garage excluded. Section 7 read; Photos PDF fetched.
Match: assumptive: nearest footprint 6.5m score 33.5; held. Anchor = footprint ring vertex-mean, never NRHP point.
Frame u at ANG degrees from east, v 90deg CCW from u; X(f)/Y(f) map 0..1
across footprint UV extents; front facade at Y(vol y0). No procedural
generator; explicit massing, identity and finish below from the evidence
above. Rounds: stage-1 massing, stage-2 identity/openings, stage-3
materials/finish candidate (no stage-4; separate judge follows, no
self-judging)."""
import math, sys
from pathlib import Path
REF='84002773'; NAME='Tufveson House'; GERS='1e89fc63-a73e-4929-b076-b0a77a7910ac'
ANG=-6.3; EAVE=7.4; TOTAL=11.2
WALL=[0.86, 0.8, 0.68, 1]; ROOF=[0.4, 0.36, 0.32, 1]; ACCENT=[0.52, 0.42, 0.32, 1]; TEXTURE='clapboard'
ANCHOR=(-101.30164233333333,48.240641333333336)
FOOTPRINTS=[
 {"gersId": '1e89fc63-a73e-4929-b076-b0a77a7910ac', "version": 2, "outline": [[-101.301708, 48.240616], [-101.301689, 48.240616], [-101.301689, 48.240565], [-101.301531, 48.240565], [-101.30153, 48.240743], [-101.301707, 48.240743], [-101.301708, 48.240616]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000007000000433c122f4f5359c07a724d81cc1e4840072461df4e5359c07a724d81cc1e4840072461df4e5359c0f7c77bd5ca1e4840bbeead484c5359c0f7c77bd5ca1e4840d3307c444c5359c0d7dea7aad01e48405a7ee02a4f5359c0d7dea7aad01e4840433c122f4f5359c07a724d81cc1e4840',-101.30164233333333,48.240641333333336)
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
    s.walls(X(0.12),X(0.88),Y(0.16),Y(0.92),0,7.4)
    s.roof_hip(X(0.12),X(0.88),Y(0.16),Y(0.92),7.4,11.2,3.2)
    s.box(X(0.06),X(0.94),Y(0.0),Y(0.16),0,0.7,mat="accent")
    s.roof_hip(X(0.06),X(0.94),Y(0.0),Y(0.19),3.6,4.5,1.2)

def identity(s):
    s.win(((X(0.12),Y(0.16)),(X(0.88),Y(0.16))),0.125,1.1,1.2,3.3,"rect")
    s.win(((X(0.12),Y(0.16)),(X(0.88),Y(0.16))),0.875,1.1,1.2,3.3,"rect")
    s.win(((X(0.88),Y(0.16)),(X(0.88),Y(0.92))),0.125,1.1,1.2,3.3,"rect")
    s.win(((X(0.12),Y(0.92)),(X(0.12),Y(0.16))),0.125,1.1,1.2,3.3,"rect")
    s.win(((X(0.88),Y(0.16)),(X(0.88),Y(0.92))),0.375,1.1,1.2,3.3,"rect")
    s.win(((X(0.12),Y(0.92)),(X(0.12),Y(0.16))),0.375,1.1,1.2,3.3,"rect")
    s.win(((X(0.88),Y(0.16)),(X(0.88),Y(0.92))),0.625,1.1,1.2,3.3,"rect")
    s.win(((X(0.12),Y(0.92)),(X(0.12),Y(0.16))),0.625,1.1,1.2,3.3,"rect")
    s.win(((X(0.88),Y(0.16)),(X(0.88),Y(0.92))),0.875,1.1,1.2,3.3,"rect")
    s.win(((X(0.12),Y(0.92)),(X(0.12),Y(0.16))),0.875,1.1,1.2,3.3,"rect")
    s.win(((X(0.12),Y(0.16)),(X(0.88),Y(0.16))),0.125,1.1,4.5,6.6,"rect")
    s.win(((X(0.12),Y(0.16)),(X(0.88),Y(0.16))),0.375,1.1,4.5,6.6,"rect")
    s.win(((X(0.12),Y(0.16)),(X(0.88),Y(0.16))),0.625,1.1,4.5,6.6,"rect")
    s.win(((X(0.12),Y(0.16)),(X(0.88),Y(0.16))),0.875,1.1,4.5,6.6,"rect")
    s.win(((X(0.88),Y(0.16)),(X(0.88),Y(0.92))),0.125,1.1,4.5,6.6,"rect")
    s.win(((X(0.12),Y(0.92)),(X(0.12),Y(0.16))),0.125,1.1,4.5,6.6,"rect")
    s.win(((X(0.88),Y(0.16)),(X(0.88),Y(0.92))),0.375,1.1,4.5,6.6,"rect")
    s.win(((X(0.12),Y(0.92)),(X(0.12),Y(0.16))),0.375,1.1,4.5,6.6,"rect")
    s.win(((X(0.88),Y(0.16)),(X(0.88),Y(0.92))),0.625,1.1,4.5,6.6,"rect")
    s.win(((X(0.12),Y(0.92)),(X(0.12),Y(0.16))),0.625,1.1,4.5,6.6,"rect")
    s.win(((X(0.88),Y(0.16)),(X(0.88),Y(0.92))),0.875,1.1,4.5,6.6,"rect")
    s.win(((X(0.12),Y(0.92)),(X(0.12),Y(0.16))),0.875,1.1,4.5,6.6,"rect")
    s.win(((X(0.12),Y(0.16)),(X(0.88),Y(0.16))),0.5,1.4,0.15,3.1,"door")

def finish(s):
    s.column(X(0.133),Y(0.02),0.7,3.6,0.14)
    s.column(X(0.280),Y(0.02),0.7,3.6,0.14)
    s.column(X(0.427),Y(0.02),0.7,3.6,0.14)
    s.column(X(0.573),Y(0.02),0.7,3.6,0.14)
    s.column(X(0.720),Y(0.02),0.7,3.6,0.14)
    s.column(X(0.867),Y(0.02),0.7,3.6,0.14)
    s.dormer(X(0.5),Y(0.2),"S",7.0,w=1.7,h=1.7,depth=1.7)
    s.dormer(X(0.84),Y(0.5),"E",7.0,w=1.7,h=1.7,depth=1.7)
    s.dormer(X(0.16),Y(0.5),"W",7.0,w=1.7,h=1.7,depth=1.7)
    s.chimney(X(0.7),Y(0.7),9.399999999999999,11.6,0.85)

def stage5(s):
# wrap porch balustrade + side porch, Palladian gable, shingle gable, three roof peaks
    s.rail(((X(0.07),Y(0.01)),(X(0.93),Y(0.01))),0.7,1.65,n=25)
    s.box(X(0.88),X(0.99),Y(0.16),Y(0.62),0,0.7,mat="accent")
    s.roof_hip(X(0.88),X(0.99),Y(0.16),Y(0.65),3.6,4.5,1.0)
    for fy in (0.20,0.40,0.60):
        s.column(X(0.97),Y(fy),0.7,3.6,0.13)
    s.rail(((X(0.98),Y(0.17)),(X(0.98),Y(0.61))),0.7,1.65,n=13)
    s.roof_gable(X(0.34),X(0.66),Y(0.14),Y(0.42),7.4,10.6,axis="v",over=0.15)
    s.win(((X(0.34),Y(0.14)),(X(0.66),Y(0.14))),0.5,1.9,7.9,10.0,"arch")
    s.roof_gable(X(0.80),X(0.94),Y(0.36),Y(0.64),7.4,9.8,axis="u",over=0.12)
    s.roof_gable(X(0.06),X(0.20),Y(0.36),Y(0.64),7.4,9.8,axis="u",over=0.12)
    s.brackets(((X(0.14),Y(0.15)),(X(0.86),Y(0.15))),7.45,n=18)
    s.band(X(0.12),X(0.88),Y(0.16),Y(0.92),0,0.85,mat="accent",off=0.07)

def build():
    s=make(); massing(s); identity(s); finish(s); stage5(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.4m, total 11.2m from Section 7/photo proportions; Overture height 6.876214981079102.',photo_credit='NRHP nomination Photos PDF / Section 7')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))  # stage-5: documented wall colour as baseColorFactor over near-white texture, so renders show it (not renderer tan)
if __name__=="__main__":
    main()
