#!/usr/bin/env python3
"""Holy Trinity Ukrainian Greek Orthodox Church (82001344), Bismarck Ave. and 6th St., Wilton.
Evidence read/viewed 2026-12-30: Small wood-frame church: five-sided apse east, square nave, square bell tower/vestibule center west front, narrow clapboards, concrete foundation, trio of mitered-arch windows N/S nave, louvered tower, truncated pyramid roofs nave+tower, apsidal hip, three green/gold lukovitsa onion domes on octagonal drums with Greek crosses, brick chimney NW nave. Photo viewed.
Match: certain: score 63, name-sim 0.93 Holy Trinity Ukrainian Orthodox Church, dist 0.2m. Anchor = footprint ring vertex-mean, never NRHP point.
Frame u at ANG degrees from east, v 90deg CCW from u; X(f)/Y(f) map 0..1
across footprint UV extents. No procedural generator; explicit massing,
identity and finish below from the evidence above. Rounds: stage-1 massing,
stage-2 identity/openings, stage-3 materials/finish candidate (no stage-4;
separate judge follows, no self-judging)."""
import math, sys
from pathlib import Path
REF='82001344'; NAME='Holy Trinity Ukrainian Greek Orthodox Church'; GERS='36e2fc70-112f-431f-9ba4-89ee1276073b'
ANG=0; EAVE=4.6; TOTAL=11.5
WALL=[0.94, 0.93, 0.89, 1]; ROOF=[0.3, 0.28, 0.27, 1]; ACCENT=[0.25, 0.45, 0.3, 1]; TEXTURE='wood'
ANCHOR=(-100.7904585,47.159680949999995)
FOOTPRINTS=[
 {"gersId": '36e2fc70-112f-431f-9ba4-89ee1276073b', "version": 1, "outline": [[-100.7903672, 47.1596432], [-100.7903672, 47.1597187], [-100.7905498, 47.1597187], [-100.7905498, 47.1596432], [-100.7903672, 47.1596432]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000500000031f54e60953259c0af8339306f94474031f54e60953259c0a28790a971944740ff36305e983259c0a28790a971944740ff36305e983259c0af8339306f94474031f54e60953259c0af8339306f944740',-100.7904585,47.159680949999995)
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
    s.walls(X(0.30),X(0.76),Y(0.08),Y(0.92),0,EAVE)
    s.pyramid(X(0.53),Y(0.5),WD*0.24,DP*0.44,EAVE,7.8)
    s.walls(X(0.04),X(0.30),Y(0.24),Y(0.76),0,6.2)
    s.pyramid(X(0.17),Y(0.5),WD*0.14,DP*0.28,6.2,8.6)
    s.prism([(X(0.76),Y(0.18)),(X(0.94),Y(0.30)),(X(0.98),Y(0.5)),(X(0.94),Y(0.70)),(X(0.76),Y(0.82))],0,4.0,cap='roof')
    s.walls(X(0.04),X(0.24),Y(0.02),Y(0.24),0,2.5)
    s.roof_hip(X(0.04),X(0.24),Y(0.02),Y(0.24),2.5,3.2,0.5)

def identity(s):
    s.win(((X(0.3),Y(0.08)),(X(0.76),Y(0.08))),0.167,0.85,1.5,3.6,"arch")
    s.win(((X(0.3),Y(0.08)),(X(0.76),Y(0.08))),0.500,0.85,1.5,3.6,"arch")
    s.win(((X(0.3),Y(0.08)),(X(0.76),Y(0.08))),0.833,0.85,1.5,3.6,"arch")
    s.win(((X(0.76),Y(0.92)),(X(0.3),Y(0.92))),0.167,0.85,1.5,3.6,"arch")
    s.win(((X(0.76),Y(0.92)),(X(0.3),Y(0.92))),0.500,0.85,1.5,3.6,"arch")
    s.win(((X(0.76),Y(0.92)),(X(0.3),Y(0.92))),0.833,0.85,1.5,3.6,"arch")
    s.win(((X(0.04),Y(0.76)),(X(0.04),Y(0.24))),0.5,1.3,0.15,2.7,"door")
    s.win(((X(0.04),Y(0.24)),(X(0.3),Y(0.24))),0.5,0.7,2.2,3.6,"arch")
    s.win(((X(0.3),Y(0.76)),(X(0.04),Y(0.76))),0.5,0.7,2.2,3.6,"arch")
    s.win(((X(0.98),Y(0.3)),(X(0.98),Y(0.7))),0.5,0.8,1.8,2.8,"disc")

def finish(s):
    s.cyl(X(0.17),Y(0.5),0.85,8.6,9.4,mat='accent',seg=8)
    s.cone(X(0.17),Y(0.5),1.05,9.4,10.7,mat='accent',seg=10)
    s.box(X(0.17)-0.06,X(0.17)+0.06,Y(0.5)-0.06,Y(0.5)+0.06,10.7,TOTAL,mat='trim')
    s.cyl(X(0.53),Y(0.5),0.95,7.8,8.6,mat='accent',seg=8)
    s.cone(X(0.53),Y(0.5),1.15,8.6,10.0,mat='accent',seg=10)
    s.box(X(0.53)-0.06,X(0.53)+0.06,Y(0.5)-0.06,Y(0.5)+0.06,10.0,11.0,mat='trim')
    s.cyl(X(0.87),Y(0.5),0.55,4.6,5.2,mat='accent',seg=8)
    s.cone(X(0.87),Y(0.5),0.72,5.2,6.3,mat='accent',seg=10)
    s.chimney(X(0.36),Y(0.82),6.0,7.6,0.55)

def build():
    s=make(); massing(s); identity(s); finish(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 4.6m, total 11.5m from Section 7/photo proportions; Overture height null.',photo_credit='NRHP nomination Photos PDF / Section 7')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
