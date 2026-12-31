#!/usr/bin/env python3
"""US Post Office--Eureka Main (Main and Wallace, Eureka).
Evidence: One-story stucco Eureka Post Office on raised concrete basement, 5 flat-arched bays north front (centered entry, 2 window bays each side), double glass-panel doors in shallow alcove with pilasters/entablature/triglyphs/shield/dentils, lanterns, 8/8 double-hung windows, flat tar roof, Spanish-tile parapet coping, split entry stairs. Photos pp.1-2 viewed.
MATCH: Top/nearest candidate score 32.5, 7.5 m, 227.2 m2 angled trace (Main/Wallace corner); margin over next. Accept nearest <=25 m.
Frame u at -24 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above. Unseen elevations follow documented bay rhythm."""
import math, sys
from pathlib import Path
REF="89001994"; NAME='US Post Office--Eureka Main'; GERS="ce1e253f-1e62-4bfb-85ae-ddec20f086e8"
ANG=-24; EAVE=5.6; TOTAL=6.0
WALL=[0.86, 0.78, 0.64, 1]; ROOF=[0.65, 0.35, 0.24, 1]; ACCENT=[0.14, 0.18, 0.22, 1]; TEXTURE="stucco"
ANCHOR=(-112.119147425, 39.954535587500004)
FOOTPRINTS=[
 {'gersId': 'ce1e253f-1e62-4bfb-85ae-ddec20f086e8', 'version': 2, 'outline': [[-112.1190942, 39.9546469], [-112.1192894, 39.9545808], [-112.1192334, 39.9544835], [-112.1191656, 39.9545065], [-112.1191537, 39.9544858], [-112.1190964, 39.9545052], [-112.1191084, 39.9545261], [-112.1190383, 39.9545499], [-112.1190942, 39.9546469]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000090000002c89473d9f075cc0285d9fde31fa43409bf00170a2075cc0dcb122b42ffa4340d1652085a1075cc02b89ec832cfa4340bab3c068a0075cc0e3a8dc442dfa4340a22cd736a0075cc08abf37972cfa434091c481469f075cc054eef4392dfa434073abd6789f075cc0d75647e92dfa43402c5ed1529e075cc03673edb02efa43402c89473d9f075cc0285d9fde31fa4340",-112.119147425,39.954535587500004)
T,_th=uv_transform(ANG)
# footprint bbox in local frame (metres, anchor origin)
_loc=[(x*math.cos(math.radians(ANG))+y*math.sin(math.radians(ANG)),-x*math.sin(math.radians(ANG))+y*math.cos(math.radians(ANG))) for x,y in PTS]
U0=min(p[0] for p in _loc); U1=max(p[0] for p in _loc); V0=min(p[1] for p in _loc); V1=max(p[1] for p in _loc)
CU=(U0+U1)/2; CV=(V0+V1)/2; Wd=U1-U0; Dp=V1-V0
def build():
    s=UVSculptor(PTS,T,_th)
    def W(p,q,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win((p,q),t,w,h0,h1,kind)
    s.box(U0,U1,V0,V1,0,1.3,mat='trim')  # raised basement
    s.walls(U0,U1,V0,V1,1.3,5.6)
    s.box(U0,U1,V0,V1,5.6,5.85,mat='accent')  # flat tar roof (tile is coping only)
    W((U0,V1),(U1,V1),[0.5],1.7,1.4,4.4,'door')  # north entry
    for t in (0.14,0.32,0.68,0.86): W((U0,V1),(U1,V1),[t],1.25,2.2,4.7)
    for t in (0.2,0.45,0.7,0.9):
     W((U0,V0),(U1,V0),[t],1.1,2.2,4.7); W((U0,V0),(U0,V1),[t],1.1,2.2,4.7); W((U1,V0),(U1,V1),[t],1.1,2.2,4.7)
    for t in (0.2,0.5,0.8): W((U0,V1),(U1,V1),[t],0.9,0.35,1.1)  # basement windows
    s.steps(((U0,V1),(U1,V1)),0.5,w=2.8,top=1.3,n=6)
    s.band(U0,U1,V0,V1,5.25,5.6,mat='roof',off=0.12)  # Spanish-tile coping band
    s.band(U0,U1,V0,V1,1.3,1.6,mat='trim',off=0.08)
    for u in (CU-1.5,CU+1.5): s.box(u-0.28,u+0.28,V1-0.05,V1+0.2,1.4,4.9,mat='trim')
    s.box(CU-1.9,CU+1.9,V1-0.05,V1+0.24,4.9,5.25,mat='trim')  # entry entablature
    s.chimney(U0+3,CV,5.6,7.4,0.8,mat='wall')
    # stage-5 fix: 5-bay north front, alcove/entablature, tile coping
    for t in (0.13,0.32,0.68,0.87): W((U0,V1+0.06),(U1,V1+0.06),[t],1.45,2.1,4.85,'arch')
    W((U0,V1+0.06),(U1,V1+0.06),[0.5],2.0,1.35,4.55,'door')
    for du in (-1.7,1.7):
     s.box(CU+du-0.34,CU+du+0.34,V1-0.02,V1+0.3,1.3,5.0,mat='trim')
     s.box(CU+du-0.2,CU+du+0.2,V1+0.3,V1+0.52,3.15,3.7,mat='roof')
    s.box(CU-2.15,CU+2.15,V1-0.02,V1+0.36,5.0,5.42,mat='trim')
    for i in range(7): s.box(CU-1.8+i*0.6-0.11,CU-1.8+i*0.6+0.11,V1+0.36,V1+0.44,5.05,5.38,mat='roof')
    W((CU-0.45,V1+0.42),(CU+0.45,V1+0.42),[0.5],0.75,5.02,5.4,'disc')
    s.brackets(((U0,V1),(U1,V1)),5.2,n=16)
    s.band(U0,U1,V0,V1,5.55,5.9,mat='roof',off=0.15)
    s.steps(((U0,V1),(U1,V1)),0.42,w=1.7,top=1.3,n=7)
    s.steps(((U0,V1),(U1,V1)),0.58,w=1.7,top=1.3,n=7)
    s.chimney(U0+3,CV,5.6,7.7,0.95,mat='wall')
    for t in (0.18,0.42,0.66,0.9):
     W((U0,V0-0.05),(U1,V0-0.05),[t],1.25,2.1,4.85,'arch')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Parapet 5.6/total 6.0 m raised basement+1 story from photo; Overture height 5.73 m corroborates.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
