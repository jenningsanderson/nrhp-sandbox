#!/usr/bin/env python3
"""Hewlett, Lester F. and Margaret Stewart, Ranch House (Off UT 35, Woodland).
Evidence: 1929-30 Lester F. and Margaret Stewart Hewlett Ranch House: one-story log cabin, pyramidal hip roof, concrete foundation, squared logs lap-notched without chinking, north doorway off-center flanked by single double-hung window and horizontal band of five windows wrapping corner to seven windows on west facade, L-shaped enclosed porch north/west, central cobblestone fireplace. Photos p.1 viewed (northwest corner). Section 7 read.
MATCH: REASSIGNED: top 1c70c16c (480.3 m2 diagonal merged outline, score 22.2) rejected as merged ranch/tree trace far larger than one-story log cabin; chosen e49f099c (102.0 m2, 12x11 m, 41.0 m, score 0) cabin size/shape convergence. Identity held (distance/reassignment).
Frame u at -20 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above. Unseen elevations follow documented bay rhythm."""
import math, sys
from pathlib import Path
REF="85001134"; NAME='Hewlett, Lester F. and Margaret Stewart, Ranch House'; GERS="e49f099c-cd90-4ac0-908f-c1176753eb59"
ANG=-20; EAVE=3.1; TOTAL=5.6
WALL=[0.45, 0.34, 0.24, 1]; ROOF=[0.4, 0.36, 0.32, 1]; ACCENT=[0.85, 0.82, 0.74, 1]; TEXTURE="stucco"
ANCHOR=(-111.1264757, 40.579038525)
FOOTPRINTS=[
 {'gersId': 'e49f099c-cd90-4ac0-908f-c1176753eb59', 'version': 2, 'outline': [[-111.1265483, 40.5790721], [-111.1265276, 40.5789874], [-111.1264031, 40.5790049], [-111.1264238, 40.5790897], [-111.1265483, 40.5790721]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000052770a5e19c85bc055c3d9081f4a4440a602380719c85bc0e6e555421c4a44403c2707fd16c85bc0a4dc22d51c4a4440e89bd95317c85bc0a8797d9c1f4a444052770a5e19c85bc055c3d9081f4a4440",-111.1264757,40.579038525)
T,_th=uv_transform(ANG)
_loc=[(x*math.cos(math.radians(ANG))+y*math.sin(math.radians(ANG)),-x*math.sin(math.radians(ANG))+y*math.cos(math.radians(ANG))) for x,y in PTS]
U0=min(q[0] for q in _loc); U1=max(q[0] for q in _loc); V0=min(q[1] for q in _loc); V1=max(q[1] for q in _loc)
CU=(U0+U1)/2; CV=(V0+V1)/2; Wd=U1-U0; Dp=V1-V0
def build():
    s=UVSculptor(PTS,T,_th)
    def W(p,q,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win((p,q),t,w,h0,h1,kind)
    s.box(U0,U1,V0,V1,0,0.45,mat='trim')
    s.walls(U0,U1,V0,V1,0.45,3.1)
    s.pyramid(CU,CV,Wd/2+0.45,Dp/2+0.45,3.1,5.6)
    W((U0,V1),(U1,V1),[0.62],1.05,0.45,2.55,'door')
    W((U0,V1),(U1,V1),[0.82],0.95,1.0,2.4)
    W((U0,V1),(U1,V1),[0.08,0.18,0.28,0.38,0.48],0.85,1.15,2.45)
    W((U0,V0),(U0,V1),[0.12,0.25,0.38,0.51,0.64,0.77,0.9],0.8,1.15,2.45)
    W((U0,V0),(U1,V0),[0.3,0.7],0.95,1.0,2.4); W((U1,V0),(U1,V1),[0.4,0.75],0.95,1.0,2.4)
    for i in range(6): s.band(U0,U1,V0,V1,0.62+i*0.42,0.82+i*0.42,mat='accent',off=0.045)
    s.chimney(CU,CV,4.2,6.35,1.15,mat='trim')
    s.steps(((U0,V1),(U1,V1)),0.62,w=1.8,top=0.45,n=3)

    # stage-5: L enclosed porch north + west
    s.box(U0-1.8,U1,V1,V1+1.8,0.2,0.48,mat='trim')
    s.walls(U0-1.8,U1,V1,V1+1.8,0.48,1.05,mat='trim',sides='NEW')
    s.walls(U0-1.8,U1,V1,V1+1.8,1.05,2.62,mat='accent',sides='NEW')
    s.roof_shed_v(U0-1.8,U1,V1-0.1,V1+1.8,3.15,2.72,over=0.22)
    s.box(U0-1.8,U0,V0,V1,0.2,0.48,mat='trim')
    s.walls(U0-1.8,U0,V0,V1,0.48,1.05,mat='trim',sides='NWS')
    s.walls(U0-1.8,U0,V0,V1,1.05,2.62,mat='accent',sides='NWS')
    s.roof_shed_u(U0-1.8,U0+0.1,V0,V1,2.72,3.15,over=0.22)
    for t in (0.08,0.3,0.52,0.74,0.96):
        s.box(U0-1.8+(Wd+1.8)*t-0.11,U0-1.8+(Wd+1.8)*t+0.11,V1+1.62,V1+1.86,0.48,2.72,mat='trim')
        s.box(U0-1.92,U0-1.68,V0+Dp*t-0.11,V0+Dp*t+0.11,0.48,2.72,mat='trim')
    for h in (4.9,5.55): s.box(CU-0.68,CU+0.68,CV-0.68,CV+0.68,h,h+0.22,mat='accent')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 3.1/pyramid top 5.6 m one-story log cabin; Overture height 5.62 m corroborates total.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
