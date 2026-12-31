#!/usr/bin/env python3
"""Carroll House Hotel (94000221), 19 N. Monroe St., Fullerton.
Evidence read/viewed 2026-12-30: 1889 rectangular 2.5-story wood-frame hotel, fieldstone foundation, clapboard first story, wood shakes second story and mansard roof, Second Empire banding, five shallow hipped dormers with paired windows, wraparound porch east/south with arches/columns/rails clad in shakes, hipped porch roof with gable over each entrance, 1/1 windows. Photo viewed.
Match: certain: score 55.1, name-sim 0.81 Carroll House, dist 5.2m. Anchor = footprint ring vertex-mean, never NRHP point.
Frame u at ANG degrees from east, v 90deg CCW from u; X(f)/Y(f) map 0..1
across footprint UV extents. No procedural generator; explicit massing,
identity and finish below from the evidence above. Rounds: stage-1 massing,
stage-2 identity/openings, stage-3 materials/finish candidate (no stage-4;
separate judge follows, no self-judging)."""
import math, sys
from pathlib import Path
REF='94000221'; NAME='Carroll House Hotel'; GERS='5a5886dc-fb8a-4bf9-8e33-c9bd833ed5be'
ANG=0; EAVE=6.4; TOTAL=10.6
WALL=[0.82, 0.76, 0.68, 1]; ROOF=[0.48, 0.42, 0.38, 1]; ACCENT=[0.66, 0.58, 0.5, 1]; TEXTURE='wood'
ANCHOR=(-98.42748576666666,46.162197625)
FOOTPRINTS=[
 {"gersId": '5a5886dc-fb8a-4bf9-8e33-c9bd833ed5be', "version": 1, "outline": [[-98.4275484, 46.1622305], [-98.4275879, 46.1622306], [-98.427588, 46.1621866], [-98.4275485, 46.1621865], [-98.4275486, 46.1621551], [-98.427504, 46.1621551], [-98.4275041, 46.1621377], [-98.4273434, 46.1621375], [-98.4273431, 46.1622255], [-98.4273825, 46.1622255], [-98.4273824, 46.1622503], [-98.4275483, 46.1622506], [-98.4275484, 46.1622305]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000d00000042ddf6f35c9b58c0f5f411f8c314474095aaa3995d9b58c08ab4e8f8c31447405f0a0f9a5d9b58c0ba6ccf87c21447400c3d62f45c9b58c025adf886c2144740d69ccdf45c9b58c097b0917fc114474030babc395c9b58c097b0917fc1144740fa19283a5c9b58c06e799bedc014474055ca2198599b58c044faedebc0144740f6aadf96599b58c0e38920cec31447407e18213c5a9b58c0e38920cec3144740b4b8b53b5a9b58c012222a9ec4144740777d8bf35c9b58c0d160aea0c414474042ddf6f35c9b58c0f5f411f8c3144740',-98.42748576666666,46.162197625)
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
    s.walls(X(0.28),X(0.92),Y(0.22),Y(0.92),0,EAVE)
    s.roof_hip(X(0.28),X(0.92),Y(0.22),Y(0.92),EAVE,9.8,2.6)
    s.box(X(0.28),X(1.0),Y(0.06),Y(0.24),0,0.9,mat='accent')
    s.box(X(0.90),X(1.0),Y(0.06),Y(0.94),0,0.9,mat='accent')
    s.roof_hip(X(0.26),X(1.0),Y(0.04),Y(0.26),3.9,4.7,1.2)
    s.roof_hip(X(0.88),X(1.0),Y(0.04),Y(0.96),3.9,4.7,1.0)

def identity(s):
    s.win(((X(0.28),Y(0.22)),(X(0.92),Y(0.22))),0.100,1.0,4.3,6.0,"rect")
    s.win(((X(0.28),Y(0.22)),(X(0.92),Y(0.22))),0.300,1.0,4.3,6.0,"rect")
    s.win(((X(0.28),Y(0.22)),(X(0.92),Y(0.22))),0.500,1.0,4.3,6.0,"rect")
    s.win(((X(0.28),Y(0.22)),(X(0.92),Y(0.22))),0.700,1.0,4.3,6.0,"rect")
    s.win(((X(0.28),Y(0.22)),(X(0.92),Y(0.22))),0.900,1.0,4.3,6.0,"rect")
    s.win(((X(0.92),Y(0.22)),(X(0.92),Y(0.92))),0.125,1.0,4.3,6.0,"rect")
    s.win(((X(0.92),Y(0.22)),(X(0.92),Y(0.92))),0.375,1.0,4.3,6.0,"rect")
    s.win(((X(0.92),Y(0.22)),(X(0.92),Y(0.92))),0.625,1.0,4.3,6.0,"rect")
    s.win(((X(0.92),Y(0.22)),(X(0.92),Y(0.92))),0.875,1.0,4.3,6.0,"rect")
    s.win(((X(0.28),Y(0.22)),(X(0.92),Y(0.22))),0.125,1.1,1.4,3.4,"rect")
    s.win(((X(0.28),Y(0.22)),(X(0.92),Y(0.22))),0.375,1.1,1.4,3.4,"rect")
    s.win(((X(0.28),Y(0.22)),(X(0.92),Y(0.22))),0.625,1.1,1.4,3.4,"rect")
    s.win(((X(0.28),Y(0.22)),(X(0.92),Y(0.22))),0.875,1.1,1.4,3.4,"rect")
    s.win(((X(0.92),Y(0.22)),(X(0.92),Y(0.92))),0.167,1.1,1.4,3.4,"rect")
    s.win(((X(0.92),Y(0.22)),(X(0.92),Y(0.92))),0.500,1.1,1.4,3.4,"rect")
    s.win(((X(0.92),Y(0.22)),(X(0.92),Y(0.92))),0.833,1.1,1.4,3.4,"rect")
    s.win(((X(0.28),Y(0.22)),(X(0.92),Y(0.22))),0.72,1.3,0.9,3.4,"door")

def finish(s):
    s.column(X(0.32),Y(0.08),0.9,3.9,0.16)
    s.column(X(0.43),Y(0.08),0.9,3.9,0.16)
    s.column(X(0.54),Y(0.08),0.9,3.9,0.16)
    s.column(X(0.65),Y(0.08),0.9,3.9,0.16)
    s.column(X(0.76),Y(0.08),0.9,3.9,0.16)
    s.column(X(0.87),Y(0.08),0.9,3.9,0.16)
    s.column(X(0.98),Y(0.08),0.9,3.9,0.16)
    s.column(X(0.98),Y(0.12),0.9,3.9,0.16)
    s.column(X(0.98),Y(0.28),0.9,3.9,0.16)
    s.column(X(0.98),Y(0.44),0.9,3.9,0.16)
    s.column(X(0.98),Y(0.60),0.9,3.9,0.16)
    s.column(X(0.98),Y(0.76),0.9,3.9,0.16)
    s.column(X(0.98),Y(0.92),0.9,3.9,0.16)
    s.dormer(X(0.45),Y(0.18),'S',7.0,w=1.5,h=1.6,depth=1.5)
    s.dormer(X(0.72),Y(0.18),'S',7.0,w=1.5,h=1.6,depth=1.5)
    s.dormer(X(0.96),Y(0.45),'E',7.0,w=1.5,h=1.6,depth=1.5)
    s.band(X(0.28),X(0.92),Y(0.22),Y(0.92),3.7,4.0,mat='trim',off=0.07)
    s.steps(((X(0.28),Y(0.06)),(X(1.0),Y(0.06))),0.72,w=2.4,top=0.9,n=3)

def build():
    s=make(); massing(s); identity(s); finish(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.4m, total 10.6m from Section 7/photo proportions; Overture height null.',photo_credit='NRHP nomination Photos PDF / Section 7')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
