#!/usr/bin/env python3
"""Washington School (92000035), 422 N. Sixth St., Grand Forks.
Evidence read/viewed 2026-12-30: Washington School 2 stories over raised basement Classical Revival brick cast stone 69x86.5ft, jack-arch lintels, metal cornice, balustraded parapet cartouche, entrance porch; text read.
Match: score 88.2 dist 0.7m area 543m2 evidence ['dist 0.7m', 'polygon-overlap 1.00', "name-sim 0.76 'Washington School Apartments'"]. Identity accepted pending judge.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u along longest
footprint edge (-130.23 deg), v across; X(f)/Y(f) map 0..1 across footprint extents.
No procedural generator; explicit massing, identity and finish below.
Rounds: stage-1 massing, stage-2 identity/openings, stage-3 materials/
finish candidate; stage-4 judge HELD (judge-n); stage-5 fix in refine() below."""
import math, sys
from pathlib import Path
REF='92000035'; NAME='Washington School'; GERS='5e24af8e-8b33-497a-9045-bec46b7d0fbd'
ANG=-130.23; EAVE=10.5; TOTAL=11.3
WALL=[0.48, 0.26, 0.18, 1]; ROOF=[0.32, 0.31, 0.3, 1]; ACCENT=[0.24, 0.34, 0.40, 1]; TEXTURE='brick'
ANCHOR=(-97.03890277, 47.9262827)
FOOTPRINTS=[{'gersId': '5e24af8e-8b33-497a-9045-bec46b7d0fbd', 'version': 2, 'outline': [[-97.0389117, 47.9261324], [-97.0386834, 47.9263146], [-97.0388938, 47.926433], [-97.0391222, 47.9262508], [-97.0389117, 47.9261324]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000005000000a2bb7f877d4258c00ce2a8818bf647407a79f0c9794258c05667107a91f6474019c16b3c7d4258c0b477465b95f647400b6366fa804258c069f2de628ff64740a2bb7f877d4258c00ce2a8818bf64740',-97.03890277,47.9262827)
T,_th=uv_transform(ANG)
UV=[(x*math.cos(_th)+y*math.sin(_th),-x*math.sin(_th)+y*math.cos(_th)) for x,y in PTS]
U0=min(q[0] for q in UV); U1=max(q[0] for q in UV)
V0=min(q[1] for q in UV); V1=max(q[1] for q in UV)
WD=U1-U0; DP=V1-V0
def X(f): return U0+f*WD
def Y(f): return V0+f*DP
def make(): return UVSculptor(PTS,T,_th)
def massing(s):
    s.walls(X(0.04),X(0.96),Y(0.04),Y(0.96),0,EAVE)
    s.box(X(0.04),X(0.96),Y(0.04),Y(0.96),EAVE,EAVE+0.45,mat='roof')
def identity(s):
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.071,1.1,0.90,2.80,'arch')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.214,1.1,0.90,2.80,'arch')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.357,1.1,0.90,2.80,'arch')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.643,1.1,0.90,2.80,'arch')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.786,1.1,0.90,2.80,'arch')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.929,1.1,0.90,2.80,'arch')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.071,1.1,4.00,5.90,'arch')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.214,1.1,4.00,5.90,'arch')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.357,1.1,4.00,5.90,'arch')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.500,1.1,4.00,5.90,'arch')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.643,1.1,4.00,5.90,'arch')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.786,1.1,4.00,5.90,'arch')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.929,1.1,4.00,5.90,'arch')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.071,1.1,7.10,9.00,'arch')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.214,1.1,7.10,9.00,'arch')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.357,1.1,7.10,9.00,'arch')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.500,1.1,7.10,9.00,'arch')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.643,1.1,7.10,9.00,'arch')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.786,1.1,7.10,9.00,'arch')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.929,1.1,7.10,9.00,'arch')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.071,1.1,0.90,2.80,'arch')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.214,1.1,0.90,2.80,'arch')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.357,1.1,0.90,2.80,'arch')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.500,1.1,0.90,2.80,'arch')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.643,1.1,0.90,2.80,'arch')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.786,1.1,0.90,2.80,'arch')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.929,1.1,0.90,2.80,'arch')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.071,1.1,4.00,5.90,'arch')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.214,1.1,4.00,5.90,'arch')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.357,1.1,4.00,5.90,'arch')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.500,1.1,4.00,5.90,'arch')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.643,1.1,4.00,5.90,'arch')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.786,1.1,4.00,5.90,'arch')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.929,1.1,4.00,5.90,'arch')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.071,1.1,7.10,9.00,'arch')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.214,1.1,7.10,9.00,'arch')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.357,1.1,7.10,9.00,'arch')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.500,1.1,7.10,9.00,'arch')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.643,1.1,7.10,9.00,'arch')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.786,1.1,7.10,9.00,'arch')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.929,1.1,7.10,9.00,'arch')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.071,1.1,0.90,2.80,'arch')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.214,1.1,0.90,2.80,'arch')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.357,1.1,0.90,2.80,'arch')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.500,1.1,0.90,2.80,'arch')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.643,1.1,0.90,2.80,'arch')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.786,1.1,0.90,2.80,'arch')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.929,1.1,0.90,2.80,'arch')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.071,1.1,4.00,5.90,'arch')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.214,1.1,4.00,5.90,'arch')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.357,1.1,4.00,5.90,'arch')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.500,1.1,4.00,5.90,'arch')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.643,1.1,4.00,5.90,'arch')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.786,1.1,4.00,5.90,'arch')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.929,1.1,4.00,5.90,'arch')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.071,1.1,7.10,9.00,'arch')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.214,1.1,7.10,9.00,'arch')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.357,1.1,7.10,9.00,'arch')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.500,1.1,7.10,9.00,'arch')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.643,1.1,7.10,9.00,'arch')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.786,1.1,7.10,9.00,'arch')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.929,1.1,7.10,9.00,'arch')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.071,1.1,0.90,2.80,'arch')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.214,1.1,0.90,2.80,'arch')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.357,1.1,0.90,2.80,'arch')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.500,1.1,0.90,2.80,'arch')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.643,1.1,0.90,2.80,'arch')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.786,1.1,0.90,2.80,'arch')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.929,1.1,0.90,2.80,'arch')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.071,1.1,4.00,5.90,'arch')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.214,1.1,4.00,5.90,'arch')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.357,1.1,4.00,5.90,'arch')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.500,1.1,4.00,5.90,'arch')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.643,1.1,4.00,5.90,'arch')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.786,1.1,4.00,5.90,'arch')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.929,1.1,4.00,5.90,'arch')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.071,1.1,7.10,9.00,'arch')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.214,1.1,7.10,9.00,'arch')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.357,1.1,7.10,9.00,'arch')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.500,1.1,7.10,9.00,'arch')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.643,1.1,7.10,9.00,'arch')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.786,1.1,7.10,9.00,'arch')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.929,1.1,7.10,9.00,'arch')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.5,1.7,0.12,3.0,'door')
def finish(s):
    s.band(X(0.04),X(0.96),Y(0.04),Y(0.96),0,0.85,mat='trim',off=0.06)
    s.band(X(0.04),X(0.96),Y(0.04),Y(0.96),EAVE-0.55,EAVE+0.05,mat='trim',off=0.10)
    s.brackets(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),EAVE-0.1,n=14)
    s.box(X(0.18),X(0.82),Y(0.04)-0.18,Y(0.04)+0.05,3.35,4.05,mat='accent')
def refine(s):
    # Stage-5 fix (2026-12-30, judge-n largest discrepancy): columned entrance porch with pediment, three regular rows of larger rectangular sash, projecting metal cornice, balustraded parapet and central cartouche panel (accent now glass).

    # entrance porch, balustraded parapet + cartouche, cornice, rectangular sash
    for i in range(7):
        t=(i+0.5)/7
        for h in (1.2,4.5,7.8): s.win(((X(0.04),Y(0.04)-0.20),(X(0.96),Y(0.04)-0.20)),t,1.6,h,h+2.3,'rect')
    s.box(X(0.38),X(0.62),Y(0.04)-2.6,Y(0.04),0,0.6,mat='trim')
    s.box(X(0.36),X(0.64),Y(0.04)-2.9,Y(0.04),3.6,4.0,mat='trim')
    s.roof_gable(X(0.38),X(0.62),Y(0.04)-2.8,Y(0.04)-0.6,4.0,5.0,axis='v')
    for f in (0.40,0.47,0.53,0.60): s.column(X(f),Y(0.04)-2.45,0.6,3.6,r=0.16)
    s.win(((X(0.04),Y(0.04)-0.24),(X(0.96),Y(0.04)-0.24)),0.5,2.2,0.6,3.5,'door')
    s.band(X(0.04),X(0.96),Y(0.04),Y(0.96),EAVE-0.3,EAVE+0.45,mat='trim',off=0.32)
    s.brackets(((X(0.04),Y(0.04)-0.30),(X(0.96),Y(0.04)-0.30)),EAVE-0.45,n=16)
    for i in range(25): s.box(X(0.05+0.0375*i)-0.09,X(0.05+0.0375*i)+0.09,Y(0.04)-0.34,Y(0.04)-0.08,EAVE+0.45,EAVE+1.25,mat='trim')
    s.box(X(0.04),X(0.96),Y(0.04)-0.36,Y(0.04)-0.06,EAVE+1.25,EAVE+1.45,mat='trim')
    s.seg((X(0.44),Y(0.04)-0.38),(X(0.56),Y(0.04)-0.38),EAVE-1.7,EAVE-0.45,'accent')
def build():
    s=make(); massing(s); identity(s); finish(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 10.5m total 11.3m from Section 7/photo proportions; Overture height 8.43858528137207.',photo_credit='NRHP nomination Section 7/photos or labelled substitute')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
