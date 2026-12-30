#!/usr/bin/env python3
"""Newport Apartments (88000985), 601 Seventh St., Devils Lake.
Evidence read/viewed 2026-12-30: Newport Apartments 1929 Craftsman/commercial brick, rectangular 3 floors 2.5 stories raised basement, approx 50x140ft, faces south, central front entrance double doors battered gabled limestone surround, original metal canopy chains, green/yellow stained-glass Newport transom (sign board only), diamond-pattern brick frieze below parapet, parapet raised corner piers slightly gabled raised center. Section 7 read; Photos PDF fetched.
Match: reassigned: 421m2 15x32m footprint at 601 7th St/6th Ave NE corner; GIS point ~1km east, top candidate rejected; held. Anchor = footprint ring vertex-mean, never NRHP point.
Frame u at ANG degrees from east, v 90deg CCW from u; X(f)/Y(f) map 0..1
across footprint UV extents; front facade at Y(vol y0). No procedural
generator; explicit massing, identity and finish below from the evidence
above. Rounds: stage-1 massing, stage-2 identity/openings, stage-3
materials/finish candidate (no stage-4; separate judge follows, no
self-judging)."""
import math, sys
from pathlib import Path
REF='88000985'; NAME='Newport Apartments'; GERS='d53625ac-77bc-4748-839d-8b3e6d94e79d'
ANG=-0.8; EAVE=9.8; TOTAL=10.8
WALL=[0.58, 0.34, 0.27, 1]; ROOF=[0.4, 0.38, 0.36, 1]; ACCENT=[0.84, 0.8, 0.7, 1]; TEXTURE='brick'
ANCHOR=(-98.85701725555556,48.115110344444446)
FOOTPRINTS=[
 {"gersId": 'd53625ac-77bc-4748-839d-8b3e6d94e79d', "version": 2, "outline": [[-98.8569264, 48.1151848], [-98.8569475, 48.1151849], [-98.856947, 48.1152252], [-98.857082, 48.115226], [-98.8570825, 48.1151856], [-98.8571084, 48.1151858], [-98.8571115, 48.1149341], [-98.8570205, 48.1149336], [-98.8569295, 48.1149331], [-98.8569264, 48.1151848]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000a0000000fc5d3e1d7b658c0877f2260be0e4840e5b8533ad8b658c01c3ff960be0e4840f1d93a38d8b658c068d608b3bf0e484061ff756edab658c00fd3beb9bf0e484055de8e70dab658c02d7cd866be0e48401fc830dddab658c057fb8568be0e4840a26131eadab658c0fc581c29b60e48401ae0826cd9b658c0149bea24b60e4840925ed4eed7b658c02cddb820b60e48400fc5d3e1d7b658c0877f2260be0e4840',-98.85701725555556,48.115110344444446)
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
    s.walls(X(0.06),X(0.94),Y(0.04),Y(0.96),0,9.8)
    s.box(X(0.06),X(0.94),Y(0.04),Y(0.96),9.8,10.8,mat="roof")

def identity(s):
    s.win(((X(0.06),Y(0.04)),(X(0.94),Y(0.04))),0.125,1.1,1.2,3.4,"rect")
    s.win(((X(0.06),Y(0.04)),(X(0.94),Y(0.04))),0.875,1.1,1.2,3.4,"rect")
    s.win(((X(0.94),Y(0.04)),(X(0.94),Y(0.96))),0.062,1.1,1.2,3.4,"rect")
    s.win(((X(0.06),Y(0.96)),(X(0.06),Y(0.04))),0.062,1.1,1.2,3.4,"rect")
    s.win(((X(0.94),Y(0.04)),(X(0.94),Y(0.96))),0.188,1.1,1.2,3.4,"rect")
    s.win(((X(0.06),Y(0.96)),(X(0.06),Y(0.04))),0.188,1.1,1.2,3.4,"rect")
    s.win(((X(0.94),Y(0.04)),(X(0.94),Y(0.96))),0.312,1.1,1.2,3.4,"rect")
    s.win(((X(0.06),Y(0.96)),(X(0.06),Y(0.04))),0.312,1.1,1.2,3.4,"rect")
    s.win(((X(0.94),Y(0.04)),(X(0.94),Y(0.96))),0.438,1.1,1.2,3.4,"rect")
    s.win(((X(0.06),Y(0.96)),(X(0.06),Y(0.04))),0.438,1.1,1.2,3.4,"rect")
    s.win(((X(0.94),Y(0.04)),(X(0.94),Y(0.96))),0.562,1.1,1.2,3.4,"rect")
    s.win(((X(0.06),Y(0.96)),(X(0.06),Y(0.04))),0.562,1.1,1.2,3.4,"rect")
    s.win(((X(0.94),Y(0.04)),(X(0.94),Y(0.96))),0.688,1.1,1.2,3.4,"rect")
    s.win(((X(0.06),Y(0.96)),(X(0.06),Y(0.04))),0.688,1.1,1.2,3.4,"rect")
    s.win(((X(0.94),Y(0.04)),(X(0.94),Y(0.96))),0.812,1.1,1.2,3.4,"rect")
    s.win(((X(0.06),Y(0.96)),(X(0.06),Y(0.04))),0.812,1.1,1.2,3.4,"rect")
    s.win(((X(0.94),Y(0.04)),(X(0.94),Y(0.96))),0.938,1.1,1.2,3.4,"rect")
    s.win(((X(0.06),Y(0.96)),(X(0.06),Y(0.04))),0.938,1.1,1.2,3.4,"rect")
    s.win(((X(0.06),Y(0.04)),(X(0.94),Y(0.04))),0.125,1.1,4.6,6.8,"rect")
    s.win(((X(0.06),Y(0.04)),(X(0.94),Y(0.04))),0.375,1.1,4.6,6.8,"rect")
    s.win(((X(0.06),Y(0.04)),(X(0.94),Y(0.04))),0.625,1.1,4.6,6.8,"rect")
    s.win(((X(0.06),Y(0.04)),(X(0.94),Y(0.04))),0.875,1.1,4.6,6.8,"rect")
    s.win(((X(0.94),Y(0.04)),(X(0.94),Y(0.96))),0.062,1.1,4.6,6.8,"rect")
    s.win(((X(0.06),Y(0.96)),(X(0.06),Y(0.04))),0.062,1.1,4.6,6.8,"rect")
    s.win(((X(0.94),Y(0.04)),(X(0.94),Y(0.96))),0.188,1.1,4.6,6.8,"rect")
    s.win(((X(0.06),Y(0.96)),(X(0.06),Y(0.04))),0.188,1.1,4.6,6.8,"rect")
    s.win(((X(0.94),Y(0.04)),(X(0.94),Y(0.96))),0.312,1.1,4.6,6.8,"rect")
    s.win(((X(0.06),Y(0.96)),(X(0.06),Y(0.04))),0.312,1.1,4.6,6.8,"rect")
    s.win(((X(0.94),Y(0.04)),(X(0.94),Y(0.96))),0.438,1.1,4.6,6.8,"rect")
    s.win(((X(0.06),Y(0.96)),(X(0.06),Y(0.04))),0.438,1.1,4.6,6.8,"rect")
    s.win(((X(0.94),Y(0.04)),(X(0.94),Y(0.96))),0.562,1.1,4.6,6.8,"rect")
    s.win(((X(0.06),Y(0.96)),(X(0.06),Y(0.04))),0.562,1.1,4.6,6.8,"rect")
    s.win(((X(0.94),Y(0.04)),(X(0.94),Y(0.96))),0.688,1.1,4.6,6.8,"rect")
    s.win(((X(0.06),Y(0.96)),(X(0.06),Y(0.04))),0.688,1.1,4.6,6.8,"rect")
    s.win(((X(0.94),Y(0.04)),(X(0.94),Y(0.96))),0.812,1.1,4.6,6.8,"rect")
    s.win(((X(0.06),Y(0.96)),(X(0.06),Y(0.04))),0.812,1.1,4.6,6.8,"rect")
    s.win(((X(0.94),Y(0.04)),(X(0.94),Y(0.96))),0.938,1.1,4.6,6.8,"rect")
    s.win(((X(0.06),Y(0.96)),(X(0.06),Y(0.04))),0.938,1.1,4.6,6.8,"rect")
    s.win(((X(0.06),Y(0.04)),(X(0.94),Y(0.04))),0.125,1.0,7.8,9.6,"rect")
    s.win(((X(0.06),Y(0.04)),(X(0.94),Y(0.04))),0.375,1.0,7.8,9.6,"rect")
    s.win(((X(0.06),Y(0.04)),(X(0.94),Y(0.04))),0.625,1.0,7.8,9.6,"rect")
    s.win(((X(0.06),Y(0.04)),(X(0.94),Y(0.04))),0.875,1.0,7.8,9.6,"rect")
    s.win(((X(0.94),Y(0.04)),(X(0.94),Y(0.96))),0.062,1.0,7.8,9.6,"rect")
    s.win(((X(0.06),Y(0.96)),(X(0.06),Y(0.04))),0.062,1.0,7.8,9.6,"rect")
    s.win(((X(0.94),Y(0.04)),(X(0.94),Y(0.96))),0.188,1.0,7.8,9.6,"rect")
    s.win(((X(0.06),Y(0.96)),(X(0.06),Y(0.04))),0.188,1.0,7.8,9.6,"rect")
    s.win(((X(0.94),Y(0.04)),(X(0.94),Y(0.96))),0.312,1.0,7.8,9.6,"rect")
    s.win(((X(0.06),Y(0.96)),(X(0.06),Y(0.04))),0.312,1.0,7.8,9.6,"rect")
    s.win(((X(0.94),Y(0.04)),(X(0.94),Y(0.96))),0.438,1.0,7.8,9.6,"rect")
    s.win(((X(0.06),Y(0.96)),(X(0.06),Y(0.04))),0.438,1.0,7.8,9.6,"rect")
    s.win(((X(0.94),Y(0.04)),(X(0.94),Y(0.96))),0.562,1.0,7.8,9.6,"rect")
    s.win(((X(0.06),Y(0.96)),(X(0.06),Y(0.04))),0.562,1.0,7.8,9.6,"rect")
    s.win(((X(0.94),Y(0.04)),(X(0.94),Y(0.96))),0.688,1.0,7.8,9.6,"rect")
    s.win(((X(0.06),Y(0.96)),(X(0.06),Y(0.04))),0.688,1.0,7.8,9.6,"rect")
    s.win(((X(0.94),Y(0.04)),(X(0.94),Y(0.96))),0.812,1.0,7.8,9.6,"rect")
    s.win(((X(0.06),Y(0.96)),(X(0.06),Y(0.04))),0.812,1.0,7.8,9.6,"rect")
    s.win(((X(0.94),Y(0.04)),(X(0.94),Y(0.96))),0.938,1.0,7.8,9.6,"rect")
    s.win(((X(0.06),Y(0.96)),(X(0.06),Y(0.04))),0.938,1.0,7.8,9.6,"rect")
    s.win(((X(0.06),Y(0.04)),(X(0.94),Y(0.04))),0.5,1.7,0.15,3.2,"door")

def finish(s):
    s.band(X(0.06),X(0.94),Y(0.04),Y(0.96),9.25,9.8,mat="trim",off=0.09)
    s.band(X(0.06),X(0.94),Y(0.04),Y(0.96),0,0.9,mat="accent",off=0.07)
    s.roof_gable(X(0.3),X(0.7),Y(0.04)-0.25,Y(0.04)+1.6,9.8,11.5,axis="v",over=0.15)
    s.box(X(0.33999999999999997),X(0.66),Y(0.04)-0.14,Y(0.04)+0.02,3.4499999999999997,4.1499999999999995,mat="trim")
    s.steps(((X(0.06),Y(0.04)),(X(0.94),Y(0.04))),0.5,w=2.8,top=0.75,n=3)

def stage5(s):
# raised corner piers, gabled centre parapet, diamond frieze, battered entry + canopy
    for f in (0.06,0.94):
        s.box(X(f)-0.55,X(f)+0.55,Y(0.04)-0.30,Y(0.04)+0.45,9.8,11.55,mat="wall")
        s.pyramid(X(f),Y(0.04)+0.05,0.72,0.55,11.55,12.35)
    s.box(X(0.40),X(0.60),Y(0.04)-0.28,Y(0.04)+0.40,9.8,11.15,mat="wall")
    s.roof_gable(X(0.38),X(0.62),Y(0.04)-0.35,Y(0.04)+0.55,11.15,12.15,axis="v",over=0.12)
    for i in range(11):
        f=0.11+i*0.078
        s.box(X(f)-0.30,X(f)+0.30,Y(0.04)-0.13,Y(0.04)-0.02,8.75,9.25,mat="accent")
    s.box(X(0.42),X(0.58),Y(0.04)-0.75,Y(0.04)+0.02,0,4.7,mat="trim")
    s.win(((X(0.42),Y(0.04)-0.75),(X(0.58),Y(0.04)-0.75)),0.5,1.9,0.1,3.5,"arch")
    s.box(X(0.40),X(0.60),Y(0.04)-2.1,Y(0.04)-0.55,3.75,4.02,mat="accent")
    for f in (0.42,0.58):
        s.column(X(f),Y(0.04)-1.95,0.1,3.75,0.07,mat="accent")

def build():
    s=make(); massing(s); identity(s); finish(s); stage5(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 9.8m, total 10.8m from Section 7/photo proportions; Overture height 6.503283977508545.',photo_credit='NRHP nomination Photos PDF / Section 7')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))  # stage-5: documented wall colour as baseColorFactor over near-white texture, so renders show it (not renderer tan)
if __name__=="__main__":
    main()
