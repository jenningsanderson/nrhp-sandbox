#!/usr/bin/env python3
"""Parker and Weeter Block (85 W. Main St., Price).
Evidence: Two-story brick commercial block, 3 bays wide x 6 deep, flat roof, Prairie/Classical: paired brackets+dentils at cornice, central parapet projection, light-brick banding outlining bays, geometric ornament panels, second-story double-hung windows grouped 4 between pairs on facade, two windows/bay on north side, two storefronts + central recessed stair door. Photos pp.1-4 viewed (NE/SE facades, corner block).
MATCH: Top candidate point-in score 90, 408 m2 17x24.6 m (facade north, depth south). Confident; current name Farlaino's Cafe in Overture.
Frame u at 0 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above. Unseen elevations follow documented bay rhythm."""
import math, sys
from pathlib import Path
REF="82004115"; NAME='Parker and Weeter Block'; GERS="5a8c763b-adc7-4825-8a7a-ebd42efa33b6"
ANG=0; EAVE=8.0; TOTAL=8.6
WALL=[0.52, 0.33, 0.26, 1]; ROOF=[0.38, 0.36, 0.33, 1]; ACCENT=[0.14, 0.18, 0.22, 1]; TEXTURE="brick"
ANCHOR=(-110.812897375, 39.59930645)
FOOTPRINTS=[
 {'gersId': '5a8c763b-adc7-4825-8a7a-ebd42efa33b6', 'version': 2, 'outline': [[-110.8127986, 39.5994144], [-110.8129973, 39.5994179], [-110.8129936, 39.5991958], [-110.8128, 39.5991977], [-110.8127986, 39.5994144]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000034f6be404b45bc030606e9cb9cc434020cfd32508b45bc08991cab9b9cc4340def64e1608b45bc04573ae72b2cc4340158c4aea04b45bc051ab9e82b2cc4340034f6be404b45bc030606e9cb9cc4340",-110.812897375,39.59930645)
T,_th=uv_transform(ANG)
# footprint bbox in local frame (metres, anchor origin)
_loc=[(x*math.cos(math.radians(ANG))+y*math.sin(math.radians(ANG)),-x*math.sin(math.radians(ANG))+y*math.cos(math.radians(ANG))) for x,y in PTS]
U0=min(p[0] for p in _loc); U1=max(p[0] for p in _loc); V0=min(p[1] for p in _loc); V1=max(p[1] for p in _loc)
CU=(U0+U1)/2; CV=(V0+V1)/2; Wd=U1-U0; Dp=V1-V0
def build():
    s=UVSculptor(PTS,T,_th)
    def W(p,q,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win((p,q),t,w,h0,h1,kind)
    s.walls(U0,U1,V0,V1,0,8.0)
    s.box(U0,U1,V0,V1,8.0,8.25,mat='roof')
    s.box(CU-2.2,CU+2.2,V1-0.5,V1,8.0,8.9)  # central parapet projection (north facade)
    for t in (0.14,0.26,0.42,0.5,0.58,0.74,0.86):
     W((U0,V1),(U1,V1),[t],0.95,4.7,7.1)
    W((U0,V1),(U1,V1),[0.26,0.74],3.6,0.5,3.7)  # storefronts
    W((U0,V1),(U1,V1),[0.5],1.3,0.2,3.4,'door')  # central stair door
    for i in range(6):
     v=V0+Dp*(i+0.5)/6
     W((U0,v-1.4),(U0,v+1.4),[0.35,0.7],0.9,4.7,7.1); W((U1,v-1.4),(U1,v+1.4),[0.35,0.7],0.9,4.7,7.1)
     W((U0,v-1.4),(U0,v+1.4),[0.5],1.1,1.0,3.4)
    for t in (0.25,0.5,0.75): W((U0,V0),(U1,V0),[t],1.0,4.7,7.1)
    s.band(U0,U1,V0,V1,7.45,8.0,mat='trim',off=0.14)  # cornice
    s.band(U0,U1,V0,V1,4.05,4.4,mat='trim',off=0.08)  # light-brick band
    s.brackets(((U0,V1),(U1,V1)),7.45,n=12); s.brackets(((U0,V0),(U0,V1)),7.45,n=14)
    for u in (U0+0.4,CU-3.4,CU+3.4,U1-0.4): s.box(u-0.3,u+0.3,V1-0.18,V1+0.05,4.4,7.45,mat='trim')  # bay piers
    # stage-5 fix: grouped facade windows, storefronts, banding, cornice
    for t in (0.13,0.2,0.27,0.44,0.5,0.56,0.73,0.8,0.87):
     W((U0,V1),(U1,V1),[t],1.0,4.6,7.2)
    W((U0,V1+0.05),(U1,V1+0.05),[0.26,0.74],4.2,0.45,3.8)
    W((U0,V1+0.05),(U1,V1+0.05),[0.5],1.5,0.15,3.5,'door')
    for i in range(6):
     v=V0+Dp*(i+0.5)/6
     W((U0-0.05,v-1.5),(U0-0.05,v+1.5),[0.32,0.68],0.95,4.6,7.2)
     W((U1+0.05,v-1.5),(U1+0.05,v+1.5),[0.32,0.68],0.95,4.6,7.2)
    s.band(U0,U1,V0,V1,4.0,4.45,mat='trim',off=0.1)
    s.band(U0,U1,V0,V1,7.35,7.65,mat='trim',off=0.16)
    s.brackets(((U0,V1),(U1,V1)),7.35,n=16)
    s.box(CU-2.4,CU+2.4,V1-0.6,V1+0.1,8.0,9.15,mat='wall')
    s.box(CU-2.6,CU+2.6,V1-0.7,V1+0.2,8.95,9.2,mat='trim')
    for u in (U0+0.4,CU-3.4,CU+3.4,U1-0.4): s.box(u-0.32,u+0.32,V1-0.15,V1+0.12,0,7.45,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Parapet 8.0/total 8.6 m two commercial stories from photos; no Overture height.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
