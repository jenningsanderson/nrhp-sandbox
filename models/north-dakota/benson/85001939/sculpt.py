#!/usr/bin/env python3
"""Pierson Farm (85001939), 3.5 mi. S of York off US 2, York.
Evidence read/viewed 2026-12-30: 1923 catalog house, two-story frame Arts and Crafts, faces east, horizontal lap siding ground floor painted white/aluminum, wood shingles upper/gables dark green, large front porch under sweeping extension of main roof, porch enclosed c.1943-44 with six double-hung windows, four square porch posts originally, central entry/stairs originally, door later south side, dormer, picture window south dining room, full basement. Photos: steep gable roof, east enclosed porch/sunroom, south picture window, white lower/dark upper. Farmhouse only modelled.
Match: certain: point-in-footprint farmhouse, 188.7m2; other farm structures non-significant/not modelled, complex flagged. Anchor = footprint ring vertex-mean, never NRHP point.
Frame u at ANG degrees from east, v 90deg CCW from u; U0/U1/V0/V1 are the
footprint extents in that frame. No procedural generator; explicit massing,
identity and finish below from the evidence above. Rounds: stage-1 massing,
stage-2 identity/openings, stage-3 materials/finish candidate (no stage-4;
separate judge follows, no self-judging). Stage-5 fix round 2026-12-30 addressing the independent judge's largest discrepancy (see README stage-5 note); regression-checked, regular openings kept."""
import math, sys
from pathlib import Path
REF='85001939'; NAME='Pierson Farm'; GERS='742aa54e-876b-4fe5-9630-7c20935d42b6'
ANG=0; EAVE=6.1; TOTAL=9.3
WALL=[0.92, 0.9, 0.86, 1]; ROOF=[0.4, 0.36, 0.32, 1]; ACCENT=[0.15, 0.32, 0.24, 1]; TEXTURE='clapboard'
ANCHOR=(-99.5688265,48.2616905)
FOOTPRINTS=[
 {"gersId": '742aa54e-876b-4fe5-9630-7c20935d42b6', "version": 4, "outline": [[-99.568711, 48.261641], [-99.568711, 48.26174], [-99.568942, 48.26174], [-99.568942, 48.261641], [-99.568711, 48.261641]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('010300000001000000050000000778d2c265e458c07825c9737d2148400778d2c265e458c00c0742b28021484089d4b48b69e458c00c0742b28021484089d4b48b69e458c07825c9737d2148400778d2c265e458c07825c9737d214840',-99.5688265,48.2616905)
T,_th=uv_transform(ANG)
_c,_s=math.cos(math.radians(ANG)),math.sin(math.radians(ANG))
UV=[(x*_c+y*_s,-x*_s+y*_c) for x,y in PTS]
U0=min(p[0] for p in UV); U1=max(p[0] for p in UV)
V0=min(p[1] for p in UV); V1=max(p[1] for p in UV)
WD=U1-U0; DP=V1-V0; CU=(U0+U1)/2; CV=(V0+V1)/2
SEG_S=((U0,V0),(U1,V0)); SEG_N=((U1,V1),(U0,V1))
SEG_E=((U1,V0),(U1,V1)); SEG_W=((U0,V1),(U0,V0))
def make():
    return UVSculptor(PTS,T,_th)
def massing(s):
    s.walls(U0,U1-2.7,V0,V1,0,3.15)  # white lap-siding ground floor
    s.walls(U0,U1-2.7,V0,V1,3.15,EAVE,mat="accent")  # dark-green shingled upper story
    s.roof_gable(U0,U1-2.7,V0,V1,EAVE,TOTAL,axis="u",over=0.4,gable="accent")
    s.walls(U1-2.7,U1,V0+0.5,V1-0.5,0,3.05)  # enclosed east porch/sunroom
    s.roof_shed_u(U1-2.7,U1,V0+0.5,V1-0.5,4.15,3.15)  # sweeping main-roof extension approx

def identity(s):
    for t in (0.14,0.3,0.46,0.62,0.78,0.92):
        s.win(((U1,V0+0.5),(U1,V1-0.5)),t,0.95,0.85,2.65)  # six enclosed-porch windows
    s.win(((U1-2.7,V0+0.5),(U1-2.7,V1-0.5)),0.5,1.15,0.25,2.75,"door")
    for t in (0.2,0.45,0.7):
        s.win(SEG_N,t,0.95,0.95,2.7); s.win(SEG_N,t,0.95,3.75,5.5)
    s.win(SEG_S,0.62,2.3,0.95,2.75)  # south picture window
    s.win(SEG_S,0.25,0.95,3.75,5.5); s.win(SEG_S,0.8,0.95,3.75,5.5)
    s.win(SEG_W,0.5,0.95,3.75,5.5)
    s.dormer(CU-1.0,V0+1.05,"S",5.9,w=1.85,h=1.85)
    s.dormer(CU-1.0,V1-1.05,"N",5.9,w=1.6,h=1.7)

def finish(s):
    s.band(U0,U1-2.7,V0,V1,3.02,3.28,mat="trim",off=0.07)
    s.band(U0,U1,V0,V1,0.0,0.5,mat="trim",off=0.05)
    for v in (V0+0.75,CV-1.4,CV+1.4,V1-0.75):
        s.box(U1-0.3,U1+0.06,v-0.19,v+0.19,0.3,3.1,mat="trim")  # square porch posts
    s.band(U0,U1-2.7,V0,V1,5.92,6.18,mat="trim",off=0.1)  # white eave trim
    s.roof_shed_u(U1-3.6,U1+0.25,V0+0.35,V1-0.35,4.85,3.2,over=0.15)  # sweeping porch roof
    s.chimney(U0+2.4,CV,8.2,10.0,0.75,mat="roof")
    s.steps(SEG_E,0.5,w=2.0,top=0.4,n=2)

def build():
    s=make(); massing(s); identity(s); finish(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.1m two-story, ridge 9.3m from photos; Overture height 5.008m mean.',photo_credit='NRHP nomination Photos PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
