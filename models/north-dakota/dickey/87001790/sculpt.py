#!/usr/bin/env python3
"""Oakes National Bank Block (87001790), 501 Main Ave., Oakes.
Evidence read/viewed 2026-12-30: 1908 two-story flat-roof bank block, reddish Menomonie brick, Kasota stone trim, series of elliptical limestone arches over fifteen second-floor and ten street-level windows/corner entry, transomed Chicago windows, Doric pilasters, modillion/dentil cornice, Craftsman parapet stone coping stepped on west, canted corner entry with marble post. Photo viewed (right background).
Match: certain: score 52.7, name-sim 0.86 National Bank Block, dist 8.9m. Anchor = footprint ring vertex-mean, never NRHP point.
Frame u at ANG degrees from east, v 90deg CCW from u; X(f)/Y(f) map 0..1
across footprint UV extents. No procedural generator; explicit massing,
identity and finish below from the evidence above. Rounds: stage-1 massing,
stage-2 identity/openings, stage-3 materials/finish candidate (no stage-4;
judge gate), stage-5 fix of judge largest discrepancy; re-judge pending, no self-judging."""
import math, sys
from pathlib import Path
REF='87001790'; NAME='Oakes National Bank Block'; GERS='e5f22c77-e1a5-4c32-afda-21136b731fcd'
ANG=0; EAVE=8.8; TOTAL=9.8
WALL=[0.5, 0.28, 0.22, 1]; ROOF=[0.38, 0.36, 0.34, 1]; ACCENT=[0.85, 0.8, 0.7, 1]; TEXTURE='brick'
ANCHOR=(-98.09317333333334,46.13911251111111)
FOOTPRINTS=[
 {"gersId": 'e5f22c77-e1a5-4c32-afda-21136b731fcd', "version": 1, "outline": [[-98.0932438, 46.1392317], [-98.0933382, 46.1392324], [-98.0933417, 46.1389878], [-98.0932472, 46.1389871], [-98.0931498, 46.1389865], [-98.0930329, 46.1389857], [-98.0930307, 46.13914], [-98.0930294, 46.1392303], [-98.0931463, 46.1392311], [-98.0932438, 46.1392317]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000a00000081e3d7b4f78558c083082758d2114740ec1dc940f98558c09445065ed21147409836774ff98558c081c52b5aca114740639c1ac3f78558c06f884c54ca1147404128942af68558c0f20a444fca114740eebc4340f48558c04b0e8e48ca11474089810937f48558c060c8ea56cf11474042a49531f48558c05f8e684cd2114740940fe61bf68558c0068b1e53d211474081e3d7b4f78558c083082758d2114740',-98.09317333333334,46.13911251111111)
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
    s.walls(X(0.04),X(0.96),Y(0.04),Y(0.96),0,EAVE)
    s.box(X(0.04),X(0.96),Y(0.04),Y(0.96),EAVE,EAVE+0.45,mat='roof')

def identity(s):
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.071,1.7,4.9,7.7,"arch",mat='roof')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.214,1.7,4.9,7.7,"arch",mat='roof')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.357,1.7,4.9,7.7,"arch",mat='roof')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.500,1.7,4.9,7.7,"arch",mat='roof')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.643,1.7,4.9,7.7,"arch",mat='roof')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.786,1.7,4.9,7.7,"arch",mat='roof')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.929,1.7,4.9,7.7,"arch",mat='roof')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.062,1.7,4.9,7.7,"arch",mat='roof')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.188,1.7,4.9,7.7,"arch",mat='roof')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.312,1.7,4.9,7.7,"arch",mat='roof')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.438,1.7,4.9,7.7,"arch",mat='roof')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.562,1.7,4.9,7.7,"arch",mat='roof')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.688,1.7,4.9,7.7,"arch",mat='roof')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.812,1.7,4.9,7.7,"arch",mat='roof')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.938,1.7,4.9,7.7,"arch",mat='roof')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.062,1.7,0.6,3.8,"arch",mat='roof')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.188,1.7,0.6,3.8,"arch",mat='roof')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.312,1.7,0.6,3.8,"arch",mat='roof')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.438,1.7,0.6,3.8,"arch",mat='roof')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.562,1.7,0.6,3.8,"arch",mat='roof')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.688,1.7,0.6,3.8,"arch",mat='roof')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.812,1.7,0.6,3.8,"arch",mat='roof')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.938,1.7,0.6,3.8,"arch",mat='roof')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.100,2.2,0.5,3.8,"arch",mat='roof')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.300,2.2,0.5,3.8,"arch",mat='roof')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.500,2.2,0.5,3.8,"arch",mat='roof')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.700,2.2,0.5,3.8,"arch",mat='roof')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.900,2.2,0.5,3.8,"arch",mat='roof')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.06,1.5,0.15,3.6,"door")

def finish(s):
    s.band(X(0.04),X(0.96),Y(0.04),Y(0.96),8.15,8.85,mat='trim',off=0.10)
    s.band(X(0.04),X(0.96),Y(0.04),Y(0.96),4.15,4.5,mat='trim',off=0.07)

def stage5_fix(s):
    # Stage-5 fix: documented 15 upper / 10 street elliptical arches in dark glass, Doric pilasters, modillion cornice, canted corner entry
    for seg,ts in ((((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),(0.071,0.214,0.357,0.5,0.643,0.786,0.929)),
                   (((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),(0.062,0.188,0.312,0.438,0.562,0.688,0.812,0.938))):
        for t in ts: s.win(seg,t,1.9,4.85,7.85,"arch",mat='roof')
    for t in (0.1,0.3,0.5,0.7,0.9):
        s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),t,2.45,0.5,3.9,"arch",mat='roof')
        s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),t,2.45,0.5,3.9,"arch",mat='roof')
    for f in (0.04,0.175,0.32,0.465,0.61,0.755,0.90,0.96):
        s.box(X(f)-0.3,X(f)+0.3,Y(0.015),Y(0.055),0,8.15,mat='trim')
        s.box(X(f)-0.42,X(f)+0.42,Y(0.015),Y(0.055),7.85,8.2,mat='trim')
    for f in (0.04,0.16,0.28,0.40,0.52,0.64,0.76,0.88,0.96):
        s.box(X(0.015),X(0.055),Y(f)-0.3,Y(f)+0.3,0,8.15,mat='trim')
    s.box(X(0.02),X(0.98),Y(0.01),Y(0.07),8.35,8.9,mat='trim')
    s.box(X(0.01),X(0.07),Y(0.02),Y(0.98),8.35,8.9,mat='trim')
    for i in range(15):
        f=0.06+i*0.063
        s.box(X(f)-0.16,X(f)+0.16,Y(0.005),Y(0.05),8.05,8.35,mat='trim')
        s.box(X(0.005),X(0.05),Y(f)-0.16,Y(f)+0.16,8.05,8.35,mat='trim')
    s.prism([(X(0.04),Y(0.16)),(X(0.16),Y(0.04)),(X(0.04),Y(0.04))],0,4.3,mat='wall',cap='trim')
    s.win(((X(0.04),Y(0.16)),(X(0.16),Y(0.04))),0.5,1.6,0.15,3.7,"door")
    s.column(X(0.085),Y(0.085),0,4.3,0.22)
    for i,h in enumerate((9.25,9.55,9.8)):
        s.box(X(0.02),X(0.10),Y(0.10+i*0.24),Y(0.32+i*0.24),8.9,h,mat='trim')

def build():
    s=make(); massing(s); identity(s); finish(s); stage5_fix(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 8.8m, total 9.8m from Section 7/photo proportions; Overture height null.',photo_credit='NRHP nomination Photos PDF / Section 7')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
