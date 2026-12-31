#!/usr/bin/env python3
"""Union Block (85003353), 21--25 Main St. W, Mayville.
Evidence read/viewed 2026-12-30: 2-story brown brick Union Block spanning two lots, fine brick parapet/cornice/pilasters/dentils, 1900 date centre parapet, nine 2nd-story windows (west original 2/2), sandstone sills/corner stones, two storefront halves split by central stair door. Photo viewed (from north).
Match: confident: point-in-footprint, score 90. Anchor = footprint ring vertex-mean, never NRHP point.
Frame u=east, v=north; X(f)/Y(f) map 0..1 across footprint UV extents. No procedural
generator; explicit massing, identity and finish below from the evidence above. Rounds:
stage-1 massing, stage-2 identity/openings, stage-3 materials/finish candidate (no
stage-4; separate judge follows, no self-judging)."""
import math, sys
from pathlib import Path
REF='85003353'; NAME='Union Block'; GERS='7fad3a9f-160f-4cf2-aced-0aa80290e313'
ANG=0; EAVE=7.6; TOTAL=8.5
WALL=[0.54, 0.36, 0.28, 1]; ROOF=[0.42, 0.4, 0.38, 1]; ACCENT=[0.78, 0.7, 0.58, 1]; TEXTURE='brick'
ANCHOR=(-97.3269535, 47.4997782)
FOOTPRINTS=[
 {"gersId": '7fad3a9f-160f-4cf2-aced-0aa80290e313', "version": 1, "outline": [[-97.326981, 47.4996279], [-97.3267906, 47.4996742], [-97.3269259, 47.4999285], [-97.3271163, 47.4998823], [-97.326981, 47.4996279]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000005000000755ab741ed5458c0a75599cef3bf4740f9e81e23ea5458c0d6d3fd52f5bf4740c92d9c5aec5458c04feb36a8fdbf4740449f3479ef5458c0b52ca924fcbf4740755ab741ed5458c0a75599cef3bf4740',-97.3269535,47.4997782)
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
    s.walls(X(0.04),X(0.96),Y(0.10),Y(0.92),0,7.6)
    s.box(X(0.04),X(0.96),Y(0.10),Y(0.92),7.6,8.5,mat='roof')

def identity(s):
    s.win(((X(0.04),Y(0.92)),(X(0.96),Y(0.92))),0.056,0.95,4.6,6.9,"rect")
    s.win(((X(0.04),Y(0.92)),(X(0.96),Y(0.92))),0.167,0.95,4.6,6.9,"rect")
    s.win(((X(0.04),Y(0.92)),(X(0.96),Y(0.92))),0.278,0.95,4.6,6.9,"rect")
    s.win(((X(0.04),Y(0.92)),(X(0.96),Y(0.92))),0.389,0.95,4.6,6.9,"rect")
    s.win(((X(0.04),Y(0.92)),(X(0.96),Y(0.92))),0.500,0.95,4.6,6.9,"rect")
    s.win(((X(0.04),Y(0.92)),(X(0.96),Y(0.92))),0.611,0.95,4.6,6.9,"rect")
    s.win(((X(0.04),Y(0.92)),(X(0.96),Y(0.92))),0.722,0.95,4.6,6.9,"rect")
    s.win(((X(0.04),Y(0.92)),(X(0.96),Y(0.92))),0.833,0.95,4.6,6.9,"rect")
    s.win(((X(0.04),Y(0.92)),(X(0.96),Y(0.92))),0.944,0.95,4.6,6.9,"rect")
    s.win(((X(0.04),Y(0.92)),(X(0.96),Y(0.92))),0.125,1.7,0.6,3.7,"rect")
    s.win(((X(0.04),Y(0.92)),(X(0.96),Y(0.92))),0.500,1.7,0.15,3.10,"door")
    s.win(((X(0.04),Y(0.92)),(X(0.96),Y(0.92))),0.500,1.7,0.15,3.10,"door")
    s.win(((X(0.04),Y(0.92)),(X(0.96),Y(0.92))),0.875,1.7,0.6,3.7,"rect")
    s.win(((X(0.96),Y(0.10)),(X(0.04),Y(0.10))),0.125,1.0,1.0,3.2,"rect")
    s.win(((X(0.96),Y(0.10)),(X(0.04),Y(0.10))),0.375,1.0,1.0,3.2,"rect")
    s.win(((X(0.96),Y(0.10)),(X(0.04),Y(0.10))),0.625,1.0,1.0,3.2,"rect")
    s.win(((X(0.96),Y(0.10)),(X(0.04),Y(0.10))),0.875,1.0,1.0,3.2,"rect")
    s.win(((X(0.96),Y(0.10)),(X(0.04),Y(0.10))),0.125,1.0,4.6,6.9,"rect")
    s.win(((X(0.96),Y(0.10)),(X(0.04),Y(0.10))),0.375,1.0,4.6,6.9,"rect")
    s.win(((X(0.96),Y(0.10)),(X(0.04),Y(0.10))),0.625,1.0,4.6,6.9,"rect")
    s.win(((X(0.96),Y(0.10)),(X(0.04),Y(0.10))),0.875,1.0,4.6,6.9,"rect")
    s.box(X(0.44),X(0.56),Y(0.88),Y(0.96),7.6,8.5,mat='wall')

def finish(s):
    s.band(X(0.04),X(0.96),Y(0.10),Y(0.92),7.2,7.7,mat='trim',off=0.11)
    s.band(X(0.04),X(0.96),Y(0.10),Y(0.92),3.95,4.25,mat='accent',off=0.07)

    # stage-5 fix (judge-k largest discrepancy; regression-checked vs stage-3)
    for i in range(10): s.box(X(0.04+i*0.102)-0.22,X(0.04+i*0.102)+0.22,Y(0.905),Y(0.932),4.3,7.2,mat='accent')  # pilasters between nine windows
    s.box(X(0.40),X(0.60),Y(0.89),Y(0.95),7.6,8.9,mat='wall'); s.box(X(0.44),X(0.56),Y(0.93),Y(0.96),7.95,8.55,mat='trim')  # dated centre parapet + date plaque
    s.brackets(((X(0.04),Y(0.96)),(X(0.96),Y(0.96))),7.25,n=20)  # dentil cornice
    for f in (0.25,0.75): s.win(((X(0.04),Y(0.92)),(X(0.96),Y(0.92))),f,3.4,0.5,3.8)  # twin storefronts
def build():
    s=make(); massing(s); identity(s); finish(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.6m, total 8.5m from Section 7/photo proportions; Overture height None.',photo_credit='NRHP nomination Photos PDF / Section 7 (substitute sources noted where not digitized)')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))  # stage-5: documented wall colour as baseColorFactor over near-white texture
if __name__=="__main__":
    main()
