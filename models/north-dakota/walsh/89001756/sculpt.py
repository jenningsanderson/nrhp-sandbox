#!/usr/bin/env python3
"""US Post Office--Grafton (89001756), 506 S. Griggs Ave., Grafton.
Evidence read/viewed 2026-12-30: Grafton Post Office 1932 Colonial Revival, 54ft deep x 56ft front, raised deck roof, functionally 2 stories appearing 1-1.5, brick walls slate roof, front projecting portico west, mailing vestibule/loading dock rear east, 12/12 double-hung windows (later aluminum infill), flagpole/lawn corner lot. Section 7 read; Photos PDF fetched.
Match: reassigned: 287m2 19x18m footprint matches 54x56ft post office; top 101m2 outline rejected; held. Anchor = footprint ring vertex-mean, never NRHP point.
Frame u at ANG degrees from east, v 90deg CCW from u; X(f)/Y(f) map 0..1
across footprint UV extents; front facade at Y(vol y0). No procedural
generator; explicit massing, identity and finish below from the evidence
above. Rounds: stage-1 massing, stage-2 identity/openings, stage-3
materials/finish candidate (no stage-4; separate judge follows, no
self-judging)."""
import math, sys
from pathlib import Path
REF='89001756'; NAME='US Post Office--Grafton'; GERS='4ee21633-6450-47d5-ba8f-df2787ac2216'
ANG=-100.8; EAVE=6.2; TOTAL=8.6
WALL=[0.56, 0.3, 0.22, 1]; ROOF=[0.36, 0.4, 0.44, 1]; ACCENT=[0.88, 0.84, 0.74, 1]; TEXTURE='brick'
ANCHOR=(-97.4123756,48.419352525)
FOOTPRINTS=[
 {"gersId": '4ee21633-6450-47d5-ba8f-df2787ac2216', "version": 2, "outline": [[-97.4122603, 48.4194288], [-97.4124898, 48.4194296], [-97.4124909, 48.4192762], [-97.4122614, 48.4192755], [-97.4122603, 48.4194288]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('010300000001000000050000001b7c0679625a58c01180c9d7af354840c03b9e3b665a58c0b87c7fdeaf35484072593b40665a58c0de7eafd7aa354840ce99a37d625a58c0cc41d0d1aa3548401b7c0679625a58c01180c9d7af354840',-97.4123756,48.419352525)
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
    s.walls(X(0.08),X(0.92),Y(0.08),Y(0.92),0,6.2)
    s.roof_hip(X(0.08),X(0.92),Y(0.08),Y(0.92),6.2,7.8999999999999995,3.6)
    s.box(X(0.22000000000000003),X(0.78),Y(0.22000000000000003),Y(0.78),7.8999999999999995,8.6,mat="roof")
    s.box(X(0.32999999999999996),X(0.67),Y(0.0),Y(0.08),0,0.7,mat="accent")
    s.box(X(0.32999999999999996),X(0.67),Y(0.0),Y(0.1),5.6,6.1499999999999995,mat="trim")

def identity(s):
    s.win(((X(0.08),Y(0.08)),(X(0.92),Y(0.08))),0.100,1.2,1.6,4.2,"rect")
    s.win(((X(0.08),Y(0.08)),(X(0.92),Y(0.08))),0.300,1.2,1.6,4.2,"rect")
    s.win(((X(0.08),Y(0.08)),(X(0.92),Y(0.08))),0.500,1.2,1.6,4.2,"rect")
    s.win(((X(0.08),Y(0.08)),(X(0.92),Y(0.08))),0.700,1.2,1.6,4.2,"rect")
    s.win(((X(0.08),Y(0.08)),(X(0.92),Y(0.08))),0.900,1.2,1.6,4.2,"rect")
    s.win(((X(0.92),Y(0.08)),(X(0.92),Y(0.92))),0.125,1.2,1.6,4.2,"rect")
    s.win(((X(0.08),Y(0.92)),(X(0.08),Y(0.08))),0.125,1.2,1.6,4.2,"rect")
    s.win(((X(0.92),Y(0.08)),(X(0.92),Y(0.92))),0.375,1.2,1.6,4.2,"rect")
    s.win(((X(0.08),Y(0.92)),(X(0.08),Y(0.08))),0.375,1.2,1.6,4.2,"rect")
    s.win(((X(0.92),Y(0.08)),(X(0.92),Y(0.92))),0.625,1.2,1.6,4.2,"rect")
    s.win(((X(0.08),Y(0.92)),(X(0.08),Y(0.08))),0.625,1.2,1.6,4.2,"rect")
    s.win(((X(0.92),Y(0.08)),(X(0.92),Y(0.92))),0.875,1.2,1.6,4.2,"rect")
    s.win(((X(0.08),Y(0.92)),(X(0.08),Y(0.08))),0.875,1.2,1.6,4.2,"rect")

def finish(s):
    s.column(X(0.372),Y(0.02),0.7,5.6,0.2)
    s.column(X(0.457),Y(0.02),0.7,5.6,0.2)
    s.column(X(0.542),Y(0.02),0.7,5.6,0.2)
    s.column(X(0.627),Y(0.02),0.7,5.6,0.2)
    s.roof_gable(X(0.32999999999999996),X(0.67),Y(0.0),Y(0.1),6.1499999999999995,7.3,axis="v",over=0.18)
    s.steps(((X(0.08),Y(0.08)),(X(0.92),Y(0.08))),0.5,w=2.8,top=0.75,n=3)
    s.chimney(X(0.8),Y(0.8),6.8,9.0,0.85)

def stage5(s):
# clean raised-deck parapet, regular 12/12 sash emphasis, portico entablature
    s.band(X(0.22),X(0.78),Y(0.22),Y(0.78),7.9,8.62,mat="trim",off=0.05)
    s.band(X(0.08),X(0.92),Y(0.08),Y(0.92),6.02,6.28,mat="trim",off=0.08)
    for t in (0.2,0.4,0.6,0.8):
        s.win(((X(0.08),Y(0.08)),(X(0.92),Y(0.08))),t,1.15,1.6,4.2,"rect")
        s.win(((X(0.92),Y(0.08)),(X(0.92),Y(0.92))),t,1.15,1.6,4.2,"rect")
        s.win(((X(0.08),Y(0.92)),(X(0.08),Y(0.08))),t,1.15,1.6,4.2,"rect")
    s.box(X(0.33),X(0.67),Y(0.0)-0.18,Y(0.10),5.45,5.75,mat="trim")

def build():
    s=make(); massing(s); identity(s); finish(s); stage5(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.2m, total 8.6m from Section 7/photo proportions; Overture height 4.417475700378418.',photo_credit='NRHP nomination Photos PDF / Section 7')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))  # stage-5: documented wall colour as baseColorFactor over near-white texture, so renders show it (not renderer tan)
if __name__=="__main__":
    main()
