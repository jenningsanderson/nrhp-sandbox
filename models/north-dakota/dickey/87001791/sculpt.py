#!/usr/bin/env python3
"""Noonan, Walter T., House (87001791), 215 S. Seventh St., Oakes.
Evidence read/viewed 2026-12-30: 1924 Mediterranean 2.5-story stucco house facing east, broad overhanging eaves, clay tile hipped roof, four hipped dormers, two tall stucco chimneys with paired tile pots, terra-cotta panels/course, brick surrounds, single-story solarium south, raised brick piazza east/south with piers/iron railing, 9/1 windows. Garage excluded. Photo viewed.
Match: reassigned: named 'Noonan House Bed & Breakfast' GERS at 215 S Seventh; GIS point erroneous; held. Anchor = footprint ring vertex-mean, never NRHP point.
Frame u at ANG degrees from east, v 90deg CCW from u; X(f)/Y(f) map 0..1
across footprint UV extents. No procedural generator; explicit massing,
identity and finish below from the evidence above. Rounds: stage-1 massing,
stage-2 identity/openings, stage-3 materials/finish candidate (no stage-4;
separate judge follows, no self-judging)."""
import math, sys
from pathlib import Path
REF='87001791'; NAME='Noonan, Walter T., House'; GERS='7cd924e8-282c-45d2-bfbf-d2707cf722eb'
ANG=0; EAVE=6.6; TOTAL=10.4
WALL=[0.88, 0.82, 0.72, 1]; ROOF=[0.62, 0.36, 0.24, 1]; ACCENT=[0.55, 0.32, 0.24, 1]; TEXTURE='stucco'
ANCHOR=(-98.091026975,46.13611805)
FOOTPRINTS=[
 {"gersId": '7cd924e8-282c-45d2-bfbf-d2707cf722eb', "version": 2, "outline": [[-98.0909363, 46.1360374], [-98.0909352, 46.1361981], [-98.0911176, 46.1361987], [-98.0911188, 46.136038], [-98.0909363, 46.1360374]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('010300000001000000050000003ba17ce6d18558c035046cac691147408983dfe1d18558c080a378f06e114740c305eaded48558c0fd2081f56e1147404083f2e3d48558c0b28174b1691147403ba17ce6d18558c035046cac69114740',-98.091026975,46.13611805)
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
    s.walls(X(0.10),X(0.86),Y(0.10),Y(0.92),0,EAVE)
    s.roof_hip(X(0.10),X(0.86),Y(0.10),Y(0.92),EAVE,9.4,3.4)
    s.walls(X(0.28),X(0.62),Y(0.0),Y(0.12),0,3.4)
    s.roof_hip(X(0.28),X(0.62),Y(0.0),Y(0.12),3.4,4.3,0.8)
    s.box(X(0.86),X(1.0),Y(0.08),Y(0.94),0,1.0,mat='accent')

def identity(s):
    s.win(((X(0.86),Y(0.1)),(X(0.86),Y(0.92))),0.125,1.1,3.9,5.9,"rect")
    s.win(((X(0.86),Y(0.1)),(X(0.86),Y(0.92))),0.375,1.1,3.9,5.9,"rect")
    s.win(((X(0.86),Y(0.1)),(X(0.86),Y(0.92))),0.625,1.1,3.9,5.9,"rect")
    s.win(((X(0.86),Y(0.1)),(X(0.86),Y(0.92))),0.875,1.1,3.9,5.9,"rect")
    s.win(((X(0.86),Y(0.1)),(X(0.86),Y(0.92))),0.167,1.3,1.1,3.0,"rect")
    s.win(((X(0.86),Y(0.1)),(X(0.86),Y(0.92))),0.500,1.3,1.1,3.0,"rect")
    s.win(((X(0.86),Y(0.1)),(X(0.86),Y(0.92))),0.833,1.3,1.1,3.0,"rect")
    s.win(((X(0.1),Y(0.1)),(X(0.86),Y(0.1))),0.125,1.1,3.9,5.9,"rect")
    s.win(((X(0.1),Y(0.1)),(X(0.86),Y(0.1))),0.375,1.1,3.9,5.9,"rect")
    s.win(((X(0.1),Y(0.1)),(X(0.86),Y(0.1))),0.625,1.1,3.9,5.9,"rect")
    s.win(((X(0.1),Y(0.1)),(X(0.86),Y(0.1))),0.875,1.1,3.9,5.9,"rect")
    s.win(((X(0.86),Y(0.92)),(X(0.1),Y(0.92))),0.125,1.1,3.9,5.9,"rect")
    s.win(((X(0.86),Y(0.92)),(X(0.1),Y(0.92))),0.375,1.1,3.9,5.9,"rect")
    s.win(((X(0.86),Y(0.92)),(X(0.1),Y(0.92))),0.625,1.1,3.9,5.9,"rect")
    s.win(((X(0.86),Y(0.92)),(X(0.1),Y(0.92))),0.875,1.1,3.9,5.9,"rect")
    s.win(((X(0.86),Y(0.1)),(X(0.86),Y(0.92))),0.62,1.4,1.0,3.2,"door")

def finish(s):
    s.band(X(0.10),X(0.86),Y(0.10),Y(0.92),3.35,3.7,mat='trim',off=0.07)
    s.chimney(X(0.30),Y(0.55),8.2,TOTAL,0.85)
    s.chimney(X(0.72),Y(0.55),8.2,TOTAL,0.85)
    s.dormer(X(0.92),Y(0.35),'E',6.9,w=1.4,h=1.5,depth=1.4)
    s.dormer(X(0.92),Y(0.68),'E',6.9,w=1.4,h=1.5,depth=1.4)
    s.rail(((X(1.0),Y(0.08)),(X(1.0),Y(0.94))),1.0,1.9,n=10)
    s.steps(((X(1.0),Y(0.08)),(X(1.0),Y(0.94))),0.62,w=2.2,top=1.0,n=4)

def build():
    s=make(); massing(s); identity(s); finish(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.6m, total 10.4m from Section 7/photo proportions; Overture height 6.25m.',photo_credit='NRHP nomination Photos PDF / Section 7')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
