#!/usr/bin/env python3
"""Price Tavern/Braffet Block (E. 100 South and Carbon Ave., Price).
Evidence: 1911 concrete/stucco Price Tavern/Braffet Block, red tile roof, full basement + first floor + partial U-shaped second floor (hotel rooms west/south/east), tin columns/cornice with Craftsman brackets and dentils west+south, leaded-glass band below cornice, casement windows, angled SW corner ~120 deg for Carbon Ave/railroad geometry. Photos pp.1-4 viewed: hipped tile roof, storefront ground floor, regular upper windows.
MATCH: Top candidate score 34.3, 5.7 m, 547.7 m2 34.9x16.3 m; margin large. Identity held only for angled-corner trace simplification.
Frame u at 0 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above. Unseen elevations follow documented bay rhythm."""
import math, sys
from pathlib import Path
REF="78002653"; NAME='Price Tavern/Braffet Block'; GERS="9c55e6e2-0832-4cd7-ab34-3ddcdefb70fa"
ANG=0; EAVE=7.0; TOTAL=8.4
WALL=[0.84, 0.78, 0.68, 1]; ROOF=[0.62, 0.3, 0.22, 1]; ACCENT=[0.14, 0.18, 0.22, 1]; TEXTURE="stucco"
ANCHOR=(-110.81071969999999, 39.597828675)
FOOTPRINTS=[
 {'gersId': '9c55e6e2-0832-4cd7-ab34-3ddcdefb70fa', 'version': 1, 'outline': [[-110.8105197, 39.5978989], [-110.8109197, 39.5979016], [-110.8109232, 39.5977598], [-110.8105162, 39.5977544], [-110.8105197, 39.5978989]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000e110058edfb35bc03de87ef387cc4340a8cbbd1be6b35bc0f01c250a88cc434055e46b2ae6b35bc087eea36483cc434034f8567fdfb35bc02285573783cc4340e110058edfb35bc03de87ef387cc4340",-110.81071969999999,39.597828675)
T,_th=uv_transform(ANG)
# footprint bbox in local frame (metres, anchor origin)
_loc=[(x*math.cos(math.radians(ANG))+y*math.sin(math.radians(ANG)),-x*math.sin(math.radians(ANG))+y*math.cos(math.radians(ANG))) for x,y in PTS]
U0=min(p[0] for p in _loc); U1=max(p[0] for p in _loc); V0=min(p[1] for p in _loc); V1=max(p[1] for p in _loc)
CU=(U0+U1)/2; CV=(V0+V1)/2; Wd=U1-U0; Dp=V1-V0
def build():
    s=UVSculptor(PTS,T,_th)
    def W(p,q,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win((p,q),t,w,h0,h1,kind)
    s.box(U0,U1,V0,V1,0,0.7,mat='trim')
    s.walls(U0,U1,V0,V1,0.7,4.0)  # ground floor
    s.walls(U0,U1,V0,V1,4.0,7.0)  # partial second floor (modelled full for U-plan readability)
    s.roof_hip(U0,U1,V0,V1,7.0,8.4,5.0,over=0.7)  # red tile hip
    for t in (0.12,0.3,0.5,0.7,0.88):
     W((U0,V0),(U1,V0),[t],2.4,0.8,3.6); W((U0,V0),(U1,V0),[t],1.2,4.6,6.5)
     W((U0,V1),(U1,V1),[t],1.2,4.6,6.5); W((U0,V1),(U1,V1),[t],1.4,0.9,3.4)
    for t in (0.25,0.5,0.75):
     W((U0,V0),(U0,V1),[t],1.8,0.8,3.6); W((U0,V0),(U0,V1),[t],1.2,4.6,6.5)
     W((U1,V0),(U1,V1),[t],1.2,4.6,6.5)
    W((U0,V0),(U1,V0),[0.5],1.6,0.7,3.4,'door')
    s.band(U0,U1,V0,V1,6.55,7.0,mat='trim',off=0.14)  # tin cornice
    s.band(U0,U1,V0,V1,3.85,4.15,mat='trim',off=0.1)  # leaded-glass band level
    s.brackets(((U0,V0),(U1,V0)),6.55,n=14); s.brackets(((U0,V0),(U0,V1)),6.55,n=8)
    for t in (0.05,0.22,0.4,0.6,0.78,0.95): s.column(U0+Wd*t,V0-0.15,0.7,3.9,0.11)  # tin columns south
    # stage-5 fix: angled SW corner, stepped partial-U 2nd floor, columns/cornice
    s.seg((U0+3.2,V0),(U0,V0+3.2),0.7,4.0)
    W((U0+3.2,V0),(U0,V0+3.2),[0.5],2.0,0.85,3.6)
    s.box(U0+2,U1-2,V0,V0+2.2,6.9,7.25,mat='trim')
    s.band(U0+2,U1-2,V0+2.2,V1-2,6.6,7.0,mat='trim',off=0.12)
    for t in (0.08,0.24,0.4,0.56,0.72,0.88):
     s.column(U0+Wd*t,V0-0.18,0.7,3.9,0.13); s.column(U0-0.18,V0+Dp*t,0.7,3.9,0.13)
    s.brackets(((U0,V0),(U1,V0)),6.5,n=18); s.brackets(((U0,V0),(U0,V1)),6.5,n=10)
    s.band(U0,U1,V0,V1,3.55,3.85,mat='roof',off=0.1)
    for t in (0.12,0.3,0.7,0.88): W((U0,V0),(U1,V0),[t],2.7,0.8,3.65)
    for t in (0.18,0.38,0.62,0.82): W((U0,V0),(U1,V0),[t],1.3,4.55,6.55)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.0/hip top 8.4 m (2 stories + tile hip) from photos; no Overture height.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
