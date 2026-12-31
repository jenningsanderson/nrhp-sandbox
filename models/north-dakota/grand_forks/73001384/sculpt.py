#!/usr/bin/env python3
"""Oxford House (73001384), University of North Dakota campus, Grand Forks.
Evidence read/viewed 2026-12-30: Oxford House (1902) Colonial, 40x50ft, 2 stories + attic, granite/gray pressed brick, white woodwork, Roman Ionic columns extending above 2nd story, portico with balcony/wrought-iron railing; text + photos viewed.
Match: certain: point-in footprint 235.1m2 (named Gorecki Alumni Center in Overture - later name flagged). Anchor = footprint ring vertex-mean, never NRHP point.
Frame u along principal footprint edge (-0.47 deg), v across; X(f)/Y(f) map 0..1 across footprint extents in that frame.
No procedural generator; explicit massing, identity and finish below.
Rounds: stage-1 massing, stage-2 identity/openings, stage-3 materials/
finish candidate (no stage-4; separate judge follows, no self-judging)."""
import math, sys
from pathlib import Path
REF='73001384'; NAME='Oxford House'; GERS='f27ff9db-c274-43f5-aec7-46c64957f6b6'
ANG=-0.47; EAVE=7.0; TOTAL=10.2
WALL=[0.68, 0.64, 0.58, 1]; ROOF=[0.32, 0.3, 0.3, 1]; ACCENT=[0.92, 0.9, 0.86, 1]; TEXTURE='brick'
ANCHOR=(-97.0741738500,47.9219974625)
FOOTPRINTS=[{"gersId": 'f27ff9db-c274-43f5-aec7-46c64957f6b6', "version": 3, "outline": [[-97.0742583, 47.9220305], [-97.0742895, 47.9220307], [-97.0742899, 47.921994], [-97.0742484, 47.9219938], [-97.0742488, 47.9219628], [-97.0742061, 47.9219626], [-97.0742062, 47.9219522], [-97.0741907, 47.9219409], [-97.0741676, 47.9219394], [-97.0741498, 47.9219459], [-97.0741495, 47.9219718], [-97.0739996, 47.921971], [-97.0739985, 47.9220594], [-97.0740605, 47.9220597], [-97.0740604, 47.9220718], [-97.0742578, 47.9220729], [-97.0742583, 47.9220305]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000011000000387de2a5c04458c00fb56d1805f64740eb3bbf28c14458c039341b1a05f6474014bb6c2ac14458c0da8d3ee603f64740f1715c7cc04458c0b10e91e403f647401bf1097ec04458c0761085e002f647407a2af1cabf4458c04c91d7de02f64740458a5ccbbf4458c0d5bc998702f64740b68a598abf4458c0232ccf2802f647400f1b7629bf4458c06af2391c02f647405180cddebe4458c03497c05202f64740f2608bddbe4458c0c96a042c03f64740b17ad168bc4458c0226e4e2503f64740ff5c3464bc4458c015fcdb0a06f647403a5b4068bd4458c0d33a600d06f647406ffbd467bd4458c02cc8e07206f64740449ec9a3c04458c092031b7c06f64740387de2a5c04458c00fb56d1805f64740',-97.0741738500,47.9219974625)
T,_th=uv_transform(ANG)
UV=[[x*math.cos(_th)+y*math.sin(_th),-x*math.sin(_th)+y*math.cos(_th)] for x,y in PTS]
U0=min(q[0] for q in UV); U1=max(q[0] for q in UV)
V0=min(q[1] for q in UV); V1=max(q[1] for q in UV)
WD=U1-U0; DP=V1-V0
def X(f): return U0+f*WD
def Y(f): return V0+f*DP
def make(): return UVSculptor(PTS,T,_th)
def massing(s):
    s.walls(X(0.04),X(0.96),Y(0.04),Y(0.96),0,EAVE)
    s.roof_hip(X(0.04),X(0.96),Y(0.04),Y(0.96),EAVE,TOTAL,min(WD,DP)*0.26)
def identity(s):
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.1,1.1,0.90,2.70,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.3,1.1,0.90,2.70,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.7,1.1,0.90,2.70,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.9,1.1,0.90,2.70,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.1,1.1,0.90,2.70,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.3,1.1,0.90,2.70,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.5,1.1,0.90,2.70,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.7,1.1,0.90,2.70,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.9,1.1,0.90,2.70,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.25,1.1,0.90,2.70,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.75,1.1,0.90,2.70,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.25,1.1,0.90,2.70,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.75,1.1,0.90,2.70,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.1,1.1,3.80,5.60,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.3,1.1,3.80,5.60,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.5,1.1,3.80,5.60,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.7,1.1,3.80,5.60,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.9,1.1,3.80,5.60,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.1,1.1,3.80,5.60,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.3,1.1,3.80,5.60,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.5,1.1,3.80,5.60,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.7,1.1,3.80,5.60,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.9,1.1,3.80,5.60,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.25,1.1,3.80,5.60,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.75,1.1,3.80,5.60,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.25,1.1,3.80,5.60,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.75,1.1,3.80,5.60,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.5,1.7,0.12,3.20,'door')
def finish(s):
    s.band(X(0.04),X(0.96),Y(0.04),Y(0.96),0,0.8,mat='trim',off=0.06)
    s.band(X(0.04),X(0.96),Y(0.04),Y(0.96),EAVE-0.5,EAVE+0.05,mat='trim',off=0.10)
    s.box(X(0.38),X(0.62),Y(0.04-0.10),Y(0.04),EAVE*0.62,EAVE*0.68,mat='trim')
    [s.column(X(x),Y(0.04-0.07),0,EAVE*0.62,r=0.22) for x in (0.40,0.47,0.53,0.60)]
    s.dormer(X(0.35),Y(0.14),'S',EAVE-0.4,w=1.2,h=1.3)
    s.dormer(X(0.65),Y(0.14),'S',EAVE-0.4,w=1.2,h=1.3)
    s.chimney(X(0.8),Y(0.62),EAVE,TOTAL-0.3,0.7)
    s.steps(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.5,w=3.0,top=0.7,n=3)
def build():
    s=make(); massing(s); identity(s); finish(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.0m, total 10.2m from Section 7/photo proportions; Overture height 6.083902359008789.',photo_credit='NRHP nomination Section 7/photos or labelled substitute')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
