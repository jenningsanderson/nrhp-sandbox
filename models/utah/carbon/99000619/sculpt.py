#!/usr/bin/env python3
"""Clerico Commercial Building (4985 N. Spring Glen Rd., Spring Glen).
Evidence: c.1914 single-story one-part commercial block, stone masonry, flat rectangular east front with 5-bay fenestration window-door-door-window-window under ~1 ft concrete lintel spanning openings, large stone wall above with projecting cap, parapet stepping down north/south in 3 segments, flat-pitched built-up roof, brick chimneys in side parapets, south entry+3 windows, shed-roof basement stair structure south. Photos pp.1-4 viewed.
MATCH: Top candidate point-in score 90, 152.5 m2 angled trace. Confident.
Frame u at -16 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above. Unseen elevations follow documented bay rhythm."""
import math, sys
from pathlib import Path
REF="99000619"; NAME='Clerico Commercial Building'; GERS="48290f54-9217-4c4e-aad4-238940f650eb"
ANG=-16; EAVE=5.2; TOTAL=5.6
WALL=[0.58, 0.5, 0.42, 1]; ROOF=[0.4, 0.38, 0.35, 1]; ACCENT=[0.14, 0.18, 0.22, 1]; TEXTURE="stone"
ANCHOR=(-110.85980565, 39.673497749999996)
FOOTPRINTS=[
 {'gersId': '48290f54-9217-4c4e-aad4-238940f650eb', 'version': 1, 'outline': [[-110.8597554, 39.673429], [-110.8597144, 39.673534], [-110.8598564, 39.673566], [-110.8598964, 39.673462], [-110.8597554, 39.673429]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000cd63833b06b75bc0c896e5eb32d643409ef98b8f05b75bc03d5fb35c36d64340675023e307b75bc049d9226937d64340aefce88a08b75bc0a48cb80034d64340cd63833b06b75bc0c896e5eb32d64340",-110.85980565,39.673497749999996)
T,_th=uv_transform(ANG)
# footprint bbox in local frame (metres, anchor origin)
_loc=[(x*math.cos(math.radians(ANG))+y*math.sin(math.radians(ANG)),-x*math.sin(math.radians(ANG))+y*math.cos(math.radians(ANG))) for x,y in PTS]
U0=min(p[0] for p in _loc); U1=max(p[0] for p in _loc); V0=min(p[1] for p in _loc); V1=max(p[1] for p in _loc)
CU=(U0+U1)/2; CV=(V0+V1)/2; Wd=U1-U0; Dp=V1-V0
def build():
    s=UVSculptor(PTS,T,_th)
    def W(p,q,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win((p,q),t,w,h0,h1,kind)
    s.walls(U0,U1,V0,V1,0,5.2)
    s.box(U0,U1,V0,V1,5.2,5.45,mat='roof')
    for t,k in ((0.14,'rect'),(0.34,'door'),(0.52,'door'),(0.72,'rect'),(0.9,'rect')):
     W((U1,V0),(U1,V1),[t],1.05,0.25,3.1,k)  # east 5-bay front
    for t in (0.25,0.5,0.75):
     W((U0,V0),(U1,V0),[t],1.0,1.2,3.2); W((U0,V1),(U1,V1),[t],1.0,1.2,3.2)
    W((U0,V0),(U0,V1),[0.5],1.15,0.25,2.9,'door')
    s.box(CU-1,CU+1,V0-1.6,V0,0,2.5)  # south basement-stair shed structure
    s.roof_shed_v(CU-1.1,CU+1.1,V0-1.7,V0,2.4,2.9)
    s.box(U1-0.12,U1+0.18,V0+0.6,V1-0.6,3.15,3.5,mat='trim')  # concrete lintel spanning front openings
    s.band(U0,U1,V0,V1,4.85,5.2,mat='trim',off=0.1)  # stone cap/parapet
    s.chimney(CU,V1-0.5,4.6,6.1,0.8,mat='wall'); s.chimney(CU,V0+0.5,4.6,5.5,0.8,mat='wall')  # south capped lower
    # stage-5 fix: 5-bay front, lintel, stepped parapet, side openings
    for t,k in ((0.13,'rect'),(0.33,'door'),(0.52,'door'),(0.71,'rect'),(0.9,'rect')):
     W((U1+0.06,V0),(U1+0.06,V1),[t],1.25,0.2,3.25,k)
    s.box(U1-0.1,U1+0.3,V0+0.4,V1-0.4,3.3,3.7,mat='trim')
    s.box(U1-0.15,U1+0.25,CV-2.2,CV+2.2,5.2,6.15,mat='wall')
    for i,hh in enumerate((5.85,5.55,5.3)):
     s.box(U1-0.15,U1+0.25,CV+2.2+i*1.55,CV+3.75+i*1.55,5.2,hh,mat='wall')
     s.box(U1-0.15,U1+0.25,CV-3.75-i*1.55,CV-2.2-i*1.55,5.2,hh,mat='wall')
    s.band(U0,U1,V0,V1,4.8,5.25,mat='trim',off=0.13)
    for h in (1.1,2.2,3.3,4.4): s.band(U0,U1,V0,V1,h,h+0.09,mat='trim',off=0.04)
    for t in (0.22,0.5,0.78):
     W((U0,V0-0.05),(U1,V0-0.05),[t],1.15,1.1,3.35); W((U0,V1+0.05),(U1,V1+0.05),[t],1.15,1.1,3.35)
    W((CU-1,V0-1.65),(CU+1,V0-1.65),[0.5],1.1,0.15,2.3,'door')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Parapet 5.2/total 5.6 m tall single story from photos; no Overture height.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
