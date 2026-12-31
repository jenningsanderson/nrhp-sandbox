#!/usr/bin/env python3
"""Ellendale Opera House Block (92000354), 105--111 Main St., Ellendale.
Evidence read/viewed 2026-12-30: 1908 three-story Chicago-style opera block 100ft Main St x80ft x42ft high, variegated pale orange/brown/olive brick, ashlar sandstone foundation, recessed upper walls framed by piers with cast-iron Ionic capitals/bases, continuous sandstone sill course, terra-cotta bead-and-reel spandrels, corbeled moldings/flat parapet, storefronts first story, segmental west/rear windows. Photo viewed.
Match: certain: score 38.2 dist 1.8m, footprint 31x25.8m fits 100x80ft. Anchor = footprint ring vertex-mean, never NRHP point.
Frame u at ANG degrees from east, v 90deg CCW from u; X(f)/Y(f) map 0..1
across footprint UV extents. No procedural generator; explicit massing,
identity and finish below from the evidence above. Rounds: stage-1 massing,
stage-2 identity/openings, stage-3 materials/finish candidate (no stage-4;
judge gate), stage-5 fix of judge largest discrepancy; re-judge pending, no self-judging."""
import math, sys
from pathlib import Path
REF='92000354'; NAME='Ellendale Opera House Block'; GERS='f23385be-3090-4f5a-abf3-a1b92e7680b4'
ANG=0; EAVE=12.8; TOTAL=13.4
WALL=[0.66, 0.46, 0.34, 1]; ROOF=[0.38, 0.36, 0.34, 1]; ACCENT=[0.8, 0.7, 0.56, 1]; TEXTURE='brick'
ANCHOR=(-98.528538125,46.001760125000004)
FOOTPRINTS=[
 {"gersId": 'f23385be-3090-4f5a-abf3-a1b92e7680b4', "version": 2, "outline": [[-98.5283474, 46.0016437], [-98.5283443, 46.0018741], [-98.5287451, 46.0018766], [-98.5287157, 46.0016461], [-98.5283474, 46.0016437]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('010300000001000000050000004efb9c71d0a158c04adf5adc35004740cb619c64d0a158c0cf1a17693d004740e51ab0f5d6a158c058d00f7e3d0047406f18607ad6a158c03ed57cf0350047404efb9c71d0a158c04adf5adc35004740',-98.528538125,46.001760125000004)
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
    s.walls(X(0.03),X(0.97),Y(0.04),Y(0.96),0,EAVE)
    s.box(X(0.03),X(0.97),Y(0.04),Y(0.96),EAVE,EAVE+0.45,mat='roof')

def identity(s):
    s.win(((X(0.03),Y(0.04)),(X(0.97),Y(0.04))),0.056,1.6,5.0,8.2,"rect",mat='roof')
    s.win(((X(0.03),Y(0.04)),(X(0.97),Y(0.04))),0.167,1.6,5.0,8.2,"rect",mat='roof')
    s.win(((X(0.03),Y(0.04)),(X(0.97),Y(0.04))),0.278,1.6,5.0,8.2,"rect",mat='roof')
    s.win(((X(0.03),Y(0.04)),(X(0.97),Y(0.04))),0.389,1.6,5.0,8.2,"rect",mat='roof')
    s.win(((X(0.03),Y(0.04)),(X(0.97),Y(0.04))),0.500,1.6,5.0,8.2,"rect",mat='roof')
    s.win(((X(0.03),Y(0.04)),(X(0.97),Y(0.04))),0.611,1.6,5.0,8.2,"rect",mat='roof')
    s.win(((X(0.03),Y(0.04)),(X(0.97),Y(0.04))),0.722,1.6,5.0,8.2,"rect",mat='roof')
    s.win(((X(0.03),Y(0.04)),(X(0.97),Y(0.04))),0.833,1.6,5.0,8.2,"rect",mat='roof')
    s.win(((X(0.03),Y(0.04)),(X(0.97),Y(0.04))),0.944,1.6,5.0,8.2,"rect",mat='roof')
    s.win(((X(0.03),Y(0.04)),(X(0.97),Y(0.04))),0.056,1.6,9.0,12.0,"rect",mat='roof')
    s.win(((X(0.03),Y(0.04)),(X(0.97),Y(0.04))),0.167,1.6,9.0,12.0,"rect",mat='roof')
    s.win(((X(0.03),Y(0.04)),(X(0.97),Y(0.04))),0.278,1.6,9.0,12.0,"rect",mat='roof')
    s.win(((X(0.03),Y(0.04)),(X(0.97),Y(0.04))),0.389,1.6,9.0,12.0,"rect",mat='roof')
    s.win(((X(0.03),Y(0.04)),(X(0.97),Y(0.04))),0.500,1.6,9.0,12.0,"rect",mat='roof')
    s.win(((X(0.03),Y(0.04)),(X(0.97),Y(0.04))),0.611,1.6,9.0,12.0,"rect",mat='roof')
    s.win(((X(0.03),Y(0.04)),(X(0.97),Y(0.04))),0.722,1.6,9.0,12.0,"rect",mat='roof')
    s.win(((X(0.03),Y(0.04)),(X(0.97),Y(0.04))),0.833,1.6,9.0,12.0,"rect",mat='roof')
    s.win(((X(0.03),Y(0.04)),(X(0.97),Y(0.04))),0.944,1.6,9.0,12.0,"rect",mat='roof')
    s.win(((X(0.03),Y(0.04)),(X(0.97),Y(0.04))),0.100,3.4,0.5,4.0,"rect",mat='roof')
    s.win(((X(0.03),Y(0.04)),(X(0.97),Y(0.04))),0.300,3.4,0.5,4.0,"rect",mat='roof')
    s.win(((X(0.03),Y(0.04)),(X(0.97),Y(0.04))),0.500,3.4,0.5,4.0,"rect",mat='roof')
    s.win(((X(0.03),Y(0.04)),(X(0.97),Y(0.04))),0.700,3.4,0.5,4.0,"rect",mat='roof')
    s.win(((X(0.03),Y(0.04)),(X(0.97),Y(0.04))),0.900,3.4,0.5,4.0,"rect",mat='roof')
    s.win(((X(0.03),Y(0.96)),(X(0.03),Y(0.04))),0.167,1.4,5.0,8.2,"arch",mat='roof')
    s.win(((X(0.03),Y(0.96)),(X(0.03),Y(0.04))),0.500,1.4,5.0,8.2,"arch",mat='roof')
    s.win(((X(0.03),Y(0.96)),(X(0.03),Y(0.04))),0.833,1.4,5.0,8.2,"arch",mat='roof')
    s.win(((X(0.03),Y(0.96)),(X(0.03),Y(0.04))),0.167,1.4,9.0,12.0,"arch",mat='roof')
    s.win(((X(0.03),Y(0.96)),(X(0.03),Y(0.04))),0.500,1.4,9.0,12.0,"arch",mat='roof')
    s.win(((X(0.03),Y(0.96)),(X(0.03),Y(0.04))),0.833,1.4,9.0,12.0,"arch",mat='roof')
    s.win(((X(0.97),Y(0.96)),(X(0.03),Y(0.96))),0.071,1.4,5.0,8.2,"arch",mat='roof')
    s.win(((X(0.97),Y(0.96)),(X(0.03),Y(0.96))),0.214,1.4,5.0,8.2,"arch",mat='roof')
    s.win(((X(0.97),Y(0.96)),(X(0.03),Y(0.96))),0.357,1.4,5.0,8.2,"arch",mat='roof')
    s.win(((X(0.97),Y(0.96)),(X(0.03),Y(0.96))),0.500,1.4,5.0,8.2,"arch",mat='roof')
    s.win(((X(0.97),Y(0.96)),(X(0.03),Y(0.96))),0.643,1.4,5.0,8.2,"arch",mat='roof')
    s.win(((X(0.97),Y(0.96)),(X(0.03),Y(0.96))),0.786,1.4,5.0,8.2,"arch",mat='roof')
    s.win(((X(0.97),Y(0.96)),(X(0.03),Y(0.96))),0.929,1.4,5.0,8.2,"arch",mat='roof')

def finish(s):
    s.band(X(0.03),X(0.97),Y(0.04),Y(0.96),12.25,12.85,mat='trim',off=0.10)
    s.band(X(0.03),X(0.97),Y(0.04),Y(0.96),4.55,4.9,mat='trim',off=0.07)
    s.band(X(0.03),X(0.97),Y(0.04),Y(0.96),0,0.8,mat='trim',off=0.06)
    s.box(X(0.05)-0.30,X(0.05)+0.30,Y(0.025),Y(0.055),4.4,12.4,mat='accent')
    s.box(X(0.15)-0.30,X(0.15)+0.30,Y(0.025),Y(0.055),4.4,12.4,mat='accent')
    s.box(X(0.25)-0.30,X(0.25)+0.30,Y(0.025),Y(0.055),4.4,12.4,mat='accent')
    s.box(X(0.35)-0.30,X(0.35)+0.30,Y(0.025),Y(0.055),4.4,12.4,mat='accent')
    s.box(X(0.45)-0.30,X(0.45)+0.30,Y(0.025),Y(0.055),4.4,12.4,mat='accent')
    s.box(X(0.55)-0.30,X(0.55)+0.30,Y(0.025),Y(0.055),4.4,12.4,mat='accent')
    s.box(X(0.65)-0.30,X(0.65)+0.30,Y(0.025),Y(0.055),4.4,12.4,mat='accent')
    s.box(X(0.75)-0.30,X(0.75)+0.30,Y(0.025),Y(0.055),4.4,12.4,mat='accent')
    s.box(X(0.85)-0.30,X(0.85)+0.30,Y(0.025),Y(0.055),4.4,12.4,mat='accent')
    s.box(X(0.95)-0.30,X(0.95)+0.30,Y(0.025),Y(0.055),4.4,12.4,mat='accent')

def stage5_fix(s):
    # Stage-5 fix: dense pier-framed Chicago windows, terra-cotta spandrels, sill courses, storefronts, side fenestration (inferred E)
    for h0,h1 in ((5.0,8.2),(9.0,12.0)):
        for t in (0.056,0.167,0.278,0.389,0.5,0.611,0.722,0.833,0.944):
            s.win(((X(0.03),Y(0.04)),(X(0.97),Y(0.04))),t,2.05,h0,h1,"rect",mat='roof')
        for t in (0.14,0.38,0.62,0.86):
            s.win(((X(0.97),Y(0.04)),(X(0.97),Y(0.96))),t,1.55,h0,h1,"arch",mat='roof')
            s.win(((X(0.03),Y(0.96)),(X(0.03),Y(0.04))),t,1.55,h0,h1,"arch",mat='roof')
    for h0,h1 in ((4.0,4.6),(8.2,8.95)):
        s.box(X(0.03),X(0.97),Y(0.015),Y(0.055),h0,h1,mat='accent')
    for h in (4.85,8.85,12.15):
        s.band(X(0.03),X(0.97),Y(0.04),Y(0.96),h,h+0.28,mat='trim',off=0.09)
    for t in (0.1,0.3,0.5,0.7,0.9):
        s.win(((X(0.03),Y(0.04)),(X(0.97),Y(0.04))),t,3.9,0.45,4.0,"rect",mat='roof')
    for f in (0.05,0.15,0.25,0.35,0.45,0.55,0.65,0.75,0.85,0.95):
        s.box(X(f)-0.42,X(f)+0.42,Y(0.02),Y(0.06),11.95,12.45,mat='trim')

def build():
    s=make(); massing(s); identity(s); finish(s); stage5_fix(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 12.8m, total 13.4m from Section 7/photo proportions; Overture height 7.43m.',photo_credit='NRHP nomination Photos PDF / Section 7')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
