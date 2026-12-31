#!/usr/bin/env python3
"""State Bank of Edinburg (01000588), 300 Main Ave., Edinburg.
Evidence read/viewed 2026-12-30: Romanesque 1-story red-brick (front/NW) and beige-brick (SE) bank c.1900, 48x24ft, stone foundation, decorative cornice and parapet with recessed panels, raised center parapet with stone cap, brick pilasters with stone caps, semicircular-arched door/window openings, stepped SE parapet, rear chimney in parapet. Section 7 read; Photos PDF fetched.
Match: certain: point-in footprint score 90; 48x24ft plan matches 110m2 outline. Anchor = footprint ring vertex-mean, never NRHP point.
Frame u at ANG degrees from east, v 90deg CCW from u; X(f)/Y(f) map 0..1
across footprint UV extents; front facade at Y(vol y0). No procedural
generator; explicit massing, identity and finish below from the evidence
above. Rounds: stage-1 massing, stage-2 identity/openings, stage-3
materials/finish candidate (no stage-4; separate judge follows, no
self-judging)."""
import math, sys
from pathlib import Path
REF='01000588'; NAME='State Bank of Edinburg'; GERS='25829689-a474-49ad-9b06-009b97e981fd'
ANG=-25.7; EAVE=4.6; TOTAL=5.4
WALL=[0.58, 0.28, 0.2, 1]; ROOF=[0.35, 0.32, 0.3, 1]; ACCENT=[0.85, 0.8, 0.68, 1]; TEXTURE='brick'
ANCHOR=(-97.86432400000001,48.4959633)
FOOTPRINTS=[
 {"gersId": '25829689-a474-49ad-9b06-009b97e981fd', "version": 4, "outline": [[-97.8643284, 48.4960366], [-97.8644125, 48.4959193], [-97.8643196, 48.49589], [-97.8642355, 48.4960073], [-97.8643284, 48.4960366]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000500000042c01028517758c03c4f97207e3f48403b70ce88527758c0447a9b487a3f4840add22703517758c0ec34d252793f4840b4226aa24f7758c0e409ce2a7d3f484042c01028517758c03c4f97207e3f4840',-97.86432400000001,48.4959633)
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
    s.walls(X(0.03),X(0.97),Y(0.03),Y(0.97),0,4.6)
    s.box(X(0.03),X(0.97),Y(0.03),Y(0.97),4.6,5.4,mat="roof")

def identity(s):
    s.win(((X(0.03),Y(0.03)),(X(0.97),Y(0.03))),0.167,1.2,1.0,3.4,"arch")
    s.win(((X(0.03),Y(0.03)),(X(0.97),Y(0.03))),0.833,1.2,1.0,3.4,"arch")
    s.win(((X(0.97),Y(0.03)),(X(0.97),Y(0.97))),0.125,1.2,1.0,3.4,"arch")
    s.win(((X(0.03),Y(0.97)),(X(0.03),Y(0.03))),0.125,1.2,1.0,3.4,"arch")
    s.win(((X(0.97),Y(0.03)),(X(0.97),Y(0.97))),0.375,1.2,1.0,3.4,"arch")
    s.win(((X(0.03),Y(0.97)),(X(0.03),Y(0.03))),0.375,1.2,1.0,3.4,"arch")
    s.win(((X(0.97),Y(0.03)),(X(0.97),Y(0.97))),0.625,1.2,1.0,3.4,"arch")
    s.win(((X(0.03),Y(0.97)),(X(0.03),Y(0.03))),0.625,1.2,1.0,3.4,"arch")
    s.win(((X(0.97),Y(0.03)),(X(0.97),Y(0.97))),0.875,1.2,1.0,3.4,"arch")
    s.win(((X(0.03),Y(0.97)),(X(0.03),Y(0.03))),0.875,1.2,1.0,3.4,"arch")
    s.win(((X(0.03),Y(0.03)),(X(0.97),Y(0.03))),0.5,1.4,0.15,3.2,"door")

def finish(s):
    s.band(X(0.03),X(0.97),Y(0.03),Y(0.97),4.05,4.6,mat="trim",off=0.09)
    s.band(X(0.03),X(0.97),Y(0.03),Y(0.97),0,0.9,mat="accent",off=0.07)
    s.box(X(0.33999999999999997),X(0.66),Y(0.03)-0.14,Y(0.03)+0.02,3.65,4.35,mat="trim")
    s.chimney(X(0.85),Y(0.85),3.5999999999999996,5.8,0.85)
    s.steps(((X(0.03),Y(0.03)),(X(0.97),Y(0.03))),0.5,w=2.8,top=0.75,n=3)

def stage5(s):
# raised centre parapet + stone cap, recessed panels, pilasters w/ caps
    s.box(X(0.34),X(0.66),Y(0.03)-0.18,Y(0.03)+0.10,5.4,6.15,mat="wall")
    s.box(X(0.32),X(0.68),Y(0.03)-0.26,Y(0.03)+0.14,6.15,6.38,mat="trim")
    for f in (0.10,0.26,0.74,0.90):
        s.box(X(f)-0.34,X(f)+0.34,Y(0.03)-0.10,Y(0.03)+0.02,4.62,5.28,mat="trim")
    for f in (0.05,0.335,0.665,0.95):
        s.box(X(f)-0.22,X(f)+0.22,Y(0.03)-0.20,Y(0.03)+0.02,0.4,4.55,mat="wall")
        s.box(X(f)-0.32,X(f)+0.32,Y(0.03)-0.26,Y(0.03)+0.04,4.55,4.85,mat="trim")
    s.brackets(((X(0.05),Y(0.02)),(X(0.95),Y(0.02))),4.62,n=14)
    s.win(((X(0.03),Y(0.03)),(X(0.97),Y(0.03))),0.5,1.7,3.25,4.35,"arch")

def build():
    s=make(); massing(s); identity(s); finish(s); stage5(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 4.6m, total 5.4m from Section 7/photo proportions; Overture height 4.162058353424072.',photo_credit='NRHP nomination Photos PDF / Section 7')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))  # stage-5: documented wall colour as baseColorFactor over near-white texture, so renders show it (not renderer tan)
if __name__=="__main__":
    main()
