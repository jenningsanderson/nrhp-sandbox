#!/usr/bin/env python3
"""Minot Carnegie Library (80002929), 105 2nd Ave., SE, Minot.
Evidence read/viewed 2026-12-30: Minot Carnegie Library Neo-Classical Revival, rectangular symmetrical, buff/brown brick white-painted late 1970s, sandstone elements, high brick foundation double sash windows, central stair/portico sandstone door surround tall narrow windows ancons entablature, pediment two Ionic sandstone columns brick sidewalls, dentiled cornice cartouche 1911 frieze Carnegie Library (sign board only), parapet, flanking large double-hung transom windows brick pilasters Ionic volutes, rear chimney. Section 7 read; Photos PDF fetched.
Match: certain: score 39.3 dist 0.7m, library footprint. Anchor = footprint ring vertex-mean, never NRHP point.
Frame u at ANG degrees from east, v 90deg CCW from u; X(f)/Y(f) map 0..1
across footprint UV extents; front facade at Y(vol y0). No procedural
generator; explicit massing, identity and finish below from the evidence
above. Rounds: stage-1 massing, stage-2 identity/openings, stage-3
materials/finish candidate (no stage-4; separate judge follows, no
self-judging)."""
import math, sys
from pathlib import Path
REF='80002929'; NAME='Minot Carnegie Library'; GERS='e193219b-c735-4bda-a06a-83eae9989a13'
ANG=1.6; EAVE=6.8; TOTAL=7.8
WALL=[0.88, 0.84, 0.74, 1]; ROOF=[0.42, 0.4, 0.38, 1]; ACCENT=[0.8, 0.74, 0.62, 1]; TEXTURE='brick'
ANCHOR=(-101.2911864,48.234682525)
FOOTPRINTS=[
 {"gersId": 'e193219b-c735-4bda-a06a-83eae9989a13', "version": 2, "outline": [[-101.2913257, 48.2347341], [-101.291321, 48.2346257], [-101.2910471, 48.234631], [-101.2910518, 48.2347393], [-101.2913257, 48.2347341]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000005000000ff7e8c14a55259c0c46059c40b1e4840d5e8d500a55259c08b260637081e48401f060484a05259c05bd07b63081e4840499cba97a05259c0004bf8ef0b1e4840ff7e8c14a55259c0c46059c40b1e4840',-101.2911864,48.234682525)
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
    s.walls(X(0.07),X(0.93),Y(0.08),Y(0.92),0,6.8)
    s.box(X(0.07),X(0.93),Y(0.08),Y(0.92),6.8,7.8,mat="roof")
    s.box(X(0.31),X(0.69),Y(0.0),Y(0.08),0,0.7,mat="accent")
    s.box(X(0.31),X(0.69),Y(0.0),Y(0.1),6.4,6.95,mat="trim")

def identity(s):
    s.win(((X(0.07),Y(0.08)),(X(0.93),Y(0.08))),0.125,1.3,2.2,5.6,"rect")
    s.win(((X(0.07),Y(0.08)),(X(0.93),Y(0.08))),0.375,1.3,2.2,5.6,"rect")
    s.win(((X(0.07),Y(0.08)),(X(0.93),Y(0.08))),0.625,1.3,2.2,5.6,"rect")
    s.win(((X(0.07),Y(0.08)),(X(0.93),Y(0.08))),0.875,1.3,2.2,5.6,"rect")
    s.win(((X(0.93),Y(0.08)),(X(0.93),Y(0.92))),0.167,1.3,2.2,5.6,"rect")
    s.win(((X(0.07),Y(0.92)),(X(0.07),Y(0.08))),0.167,1.3,2.2,5.6,"rect")
    s.win(((X(0.93),Y(0.08)),(X(0.93),Y(0.92))),0.500,1.3,2.2,5.6,"rect")
    s.win(((X(0.07),Y(0.92)),(X(0.07),Y(0.08))),0.500,1.3,2.2,5.6,"rect")
    s.win(((X(0.93),Y(0.08)),(X(0.93),Y(0.92))),0.833,1.3,2.2,5.6,"rect")
    s.win(((X(0.07),Y(0.92)),(X(0.07),Y(0.08))),0.833,1.3,2.2,5.6,"rect")

def finish(s):
    s.band(X(0.07),X(0.93),Y(0.08),Y(0.92),6.25,6.8,mat="trim",off=0.09)
    s.band(X(0.07),X(0.93),Y(0.08),Y(0.92),0,0.9,mat="accent",off=0.07)
    s.column(X(0.405),Y(0.02),0.7,6.4,0.2)
    s.column(X(0.595),Y(0.02),0.7,6.4,0.2)
    s.roof_gable(X(0.31),X(0.69),Y(0.0),Y(0.1),6.95,8.1,axis="v",over=0.18)
    s.box(X(0.33999999999999997),X(0.66),Y(0.08)-0.14,Y(0.08)+0.02,5.65,6.35,mat="trim")
    s.chimney(X(0.5),Y(0.92),6.3999999999999995,8.6,0.85)
    s.steps(((X(0.07),Y(0.08)),(X(0.93),Y(0.08))),0.5,w=2.8,top=0.75,n=3)
    s.box(X(0.070)-0.28,X(0.070)+0.28,Y(0.08)-0.16,Y(0.08)+0.05,0.4,6.3999999999999995,mat="trim")
    s.box(X(0.357)-0.28,X(0.357)+0.28,Y(0.08)-0.16,Y(0.08)+0.05,0.4,6.3999999999999995,mat="trim")
    s.box(X(0.643)-0.28,X(0.643)+0.28,Y(0.08)-0.16,Y(0.08)+0.05,0.4,6.3999999999999995,mat="trim")
    s.box(X(0.930)-0.28,X(0.930)+0.28,Y(0.08)-0.16,Y(0.08)+0.05,0.4,6.3999999999999995,mat="trim")

def stage5(s):
# dentiled cornice/cartouche, Ionic capitals, tall transom windows, parapet coping
    s.brackets(((X(0.08),Y(0.07)),(X(0.92),Y(0.07))),6.85,n=22)
    s.band(X(0.07),X(0.93),Y(0.08),Y(0.92),7.55,7.85,mat="trim",off=0.06)
    s.win(((X(0.07),Y(0.08)),(X(0.93),Y(0.08))),0.5,0.95,5.75,6.65,"disc")
    for f in (0.405,0.595):
        s.box(X(f)-0.34,X(f)+0.34,Y(0.02)-0.34,Y(0.02)+0.34,6.05,6.45,mat="trim")
    for t in (0.125,0.375,0.625,0.875):
        s.win(((X(0.07),Y(0.08)),(X(0.93),Y(0.08))),t,1.35,5.65,6.35,"rect")
    s.box(X(0.42),X(0.58),Y(0.08)-0.24,Y(0.08)-0.02,0.5,5.9,mat="trim")
    s.win(((X(0.07),Y(0.08)),(X(0.93),Y(0.08))),0.5,1.7,0.6,4.4,"door")
    s.steps(((X(0.07),Y(0.08)),(X(0.93),Y(0.08))),0.5,w=5.0,top=1.35,n=6)

def build():
    s=make(); massing(s); identity(s); finish(s); stage5(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.8m, total 7.8m from Section 7/photo proportions; Overture height 6.36738395690918.',photo_credit='NRHP nomination Photos PDF / Section 7')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))  # stage-5: documented wall colour as baseColorFactor over near-white texture, so renders show it (not renderer tan)
if __name__=="__main__":
    main()
