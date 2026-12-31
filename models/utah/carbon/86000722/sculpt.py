#!/usr/bin/env python3
"""Loofbourow, James W. and Mary K., House (187 N. One Hundred E, Price).
Evidence: 1911 two-story frame house, hip roof with flared eaves/wide overhangs, concrete foundation, projecting front (east) bay with hip roof, two large hip-roof porches (south + east front) with short paired columns, leaded diamond glass, corbeled brick chimneys, north dining bay, 1983 rear 1.5-story addition with garage (in footprint, modelled as rear volume). Photos pp.1-4 viewed.
MATCH: Top/nearest candidate score 32.8, 7.2 m, 258.5 m2 24.6x10.5 m incl rear addition; margin over next 8.3. Accept nearest <=25 m.
Frame u at 0 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above. Unseen elevations follow documented bay rhythm."""
import math, sys
from pathlib import Path
REF="86000722"; NAME='Loofbourow, James W. and Mary K., House'; GERS="e2974bfd-8873-4831-8db0-e4a698e78783"
ANG=0; EAVE=6.2; TOTAL=8.8
WALL=[0.8, 0.74, 0.62, 1]; ROOF=[0.34, 0.3, 0.27, 1]; ACCENT=[0.14, 0.18, 0.22, 1]; TEXTURE="clapboard"
ANCHOR=(-110.80967089999999, 39.6021975)
FOOTPRINTS=[
 {'gersId': 'e2974bfd-8873-4831-8db0-e4a698e78783', 'version': 5, 'outline': [[-110.8095274, 39.602245], [-110.8098144, 39.602245], [-110.8098144, 39.60215], [-110.8095274, 39.60215], [-110.8095274, 39.602245]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000d10d034ccfb35bc0fb96395d16cd43401cf5c6ffd3b35bc0fb96395d16cd43401cf5c6ffd3b35bc0a9a44e4013cd4340d10d034ccfb35bc0a9a44e4013cd4340d10d034ccfb35bc0fb96395d16cd4340",-110.80967089999999,39.6021975)
T,_th=uv_transform(ANG)
# footprint bbox in local frame (metres, anchor origin)
_loc=[(x*math.cos(math.radians(ANG))+y*math.sin(math.radians(ANG)),-x*math.sin(math.radians(ANG))+y*math.cos(math.radians(ANG))) for x,y in PTS]
U0=min(p[0] for p in _loc); U1=max(p[0] for p in _loc); V0=min(p[1] for p in _loc); V1=max(p[1] for p in _loc)
CU=(U0+U1)/2; CV=(V0+V1)/2; Wd=U1-U0; Dp=V1-V0
def build():
    s=UVSculptor(PTS,T,_th)
    def W(p,q,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win((p,q),t,w,h0,h1,kind)
    s.box(U0,U1,V0,V1,0,0.6,mat='trim')
    s.walls(U0+6,U1,V0,V1,0.6,6.2)  # main block east
    s.roof_hip(U0+6,U1,V0,V1,6.2,8.8,4.5,over=0.9)  # flared wide eaves
    s.walls(U0,U0+7,V0+1,V1-1,0.6,4.6)  # rear addition/garage west
    s.roof_hip(U0,U0+7,V0+1,V1-1,4.6,6.4,2.2,over=0.5)
    s.cyl(U1-0.3,CV,1.8,0.6,5.6,seg=8)  # front bay
    s.cone(U1-0.3,CV,2.2,5.6,6.8,seg=8)
    s.roof_hip(U1-2.2,U1+1.8,V0-0.5,V0+4.5,3.4,4.4,1.2,over=0.35)  # east porch
    s.roof_hip(CU,CU+6,V0-1.9,V0+0.6,3.4,4.4,1.4,over=0.35)  # south porch
    W((U1,V0),(U1,V1),[0.22,0.78],1.0,1.2,3.2); W((U1,V0),(U1,V1),[0.22,0.5,0.78],1.0,4.0,5.9)
    W((U0+6,V0),(U1,V0),[0.25,0.6,0.88],1.0,1.2,3.2); W((U0+6,V0),(U1,V0),[0.25,0.6,0.88],1.0,4.0,5.9)
    W((U0+6,V1),(U1,V1),[0.3,0.7],1.0,1.2,3.2); W((U0+6,V1),(U1,V1),[0.3,0.7],1.0,4.0,5.9)
    W((U0+6,V0),(U1,V0),[0.42],1.15,0.7,3.1,'door')  # south entrance, oval glass
    W((U0,V0+1),(U0,V1-1),[0.3,0.7],2.6,0.4,2.9,'door')  # garage doors rear
    for u,v in ((U1+1.4,V0),(U1+1.4,V0+4),(CU+0.4,V0-1.5),(CU+5.6,V0-1.5)):
     s.column(u-0.22,v,0.6,3.4,0.11); s.column(u+0.22,v,0.6,3.4,0.11)  # paired porch columns
    s.band(U0+6,U1,V0,V1,5.9,6.2,mat='trim',off=0.1)
    s.chimney(CU+3,CV,7.6,9.3,0.85,mat='wall'); s.chimney(U0+9,CV-2,7.2,8.9,0.85,mat='wall')
    s.steps(((CU,CU+6) and (CU,V0-1.9),(CU+6,V0-1.9)),0.5,w=1.8,top=0.6,n=3)
    # stage-5 fix: bay, porches, leaded glass, chimneys, north bay
    s.cyl(U1-0.2,CV,2.05,0.6,5.7,seg=8)
    s.cone(U1-0.2,CV,2.45,5.7,7.0,seg=8)
    for hh in (1.15,3.95):
     W((U1+1.75,CV-1.3),(U1+1.75,CV+1.3),[0.5],1.5,hh,hh+2.0)
     W((U1+0.9,CV-2.0),(U1+1.9,CV-0.9),[0.5],0.95,hh,hh+2.0)
     W((U1+0.9,CV+2.0),(U1+1.9,CV+0.9),[0.5],0.95,hh,hh+2.0)
    W((U0+6,V0-0.05),(U1,V0-0.05),[0.42],1.3,0.65,3.2,'door')
    W((U0+6,V0-0.08),(U1,V0-0.08),[0.42],0.7,2.3,3.0,'disc')
    for u,v in ((U1+1.6,V0-0.2),(U1+1.6,V0+4.2),(CU+0.2,V0-1.7),(CU+5.8,V0-1.7)):
     s.column(u-0.26,v,0.6,3.4,0.13); s.column(u+0.26,v,0.6,3.4,0.13)
     s.box(u-0.45,u+0.45,v-0.25,v+0.25,0.6,1.25,mat='trim')
    s.rail(((CU+0.2,V0-1.7),(CU+5.8,V0-1.7)),0.6,1.55,n=12)
    s.cyl(CU+1,V1+0.2,1.7,0.6,3.6,seg=8)
    s.cone(CU+1,V1+0.2,2.0,3.6,4.5,seg=8)
    W((CU-0.2,V1+1.75),(CU+2.2,V1+1.75),[0.5],1.4,1.15,3.2)
    s.band(U0,U0+7,V0+1,V1-1,4.35,4.65,mat='trim',off=0.1)
    for t in (0.2,0.55,0.88):
     W((U0+6,V0-0.05),(U1,V0-0.05),[t],1.1,3.95,6.0); W((U0+6,V1+0.05),(U1,V1+0.05),[t],1.1,1.15,3.3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.2/hip top 8.8 m from photos; Overture height 4.77 m ML low.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
