#!/usr/bin/env python3
"""US Post Office--Helper Main (45 S. Main, Helper).
Evidence: One-story red-brick Helper Main Post Office on raised basement, flat symmetrical west facade, 5 flat-arched bays (2 window bays flanking centered entry), cast-concrete coping/sills/lintels, fluted pilasters + entablature framing double doors with 7-light transom, bronze lanterns, 9 concrete steps, flat tar roof. Photos pp.1-4 viewed.
MATCH: Top candidate point-in score 90, 339.7 m2. Confident.
Frame u at 0 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above. Unseen elevations follow documented bay rhythm."""
import math, sys
from pathlib import Path
REF="89001995"; NAME='US Post Office--Helper Main'; GERS="ab3a228e-416b-43df-84b2-7e2fbcd6a89e"
ANG=0; EAVE=5.4; TOTAL=5.8
WALL=[0.58, 0.3, 0.24, 1]; ROOF=[0.38, 0.36, 0.33, 1]; ACCENT=[0.14, 0.18, 0.22, 1]; TEXTURE="brick"
ANCHOR=(-110.854240275, 39.6865589375)
FOOTPRINTS=[
 {'gersId': 'ab3a228e-416b-43df-84b2-7e2fbcd6a89e', 'version': 2, 'outline': [[-110.8542085, 39.6866413], [-110.8544067, 39.6866453], [-110.8544123, 39.6864814], [-110.8542141, 39.6864774], [-110.8542121, 39.686537], [-110.8541296, 39.6865353], [-110.8541282, 39.6865761], [-110.8542107, 39.6865777], [-110.8542085, 39.6866413]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000c6dd205aabb65bc09dcab3dce3d74340ee7e7099aeb65bc0dfb941fee3d743403673edb0aeb65bc0f9275d9fded743400dd29d71abb65bc0b838cf7dded743403d563a69abb65bc03a3fc571e0d74340eaa2320faab65bc058868263e0d74340d9655309aab65bc08ddbc3b9e1d743402b195b63abb65bc0dad42fc7e1d74340c6dd205aabb65bc09dcab3dce3d74340",-110.854240275,39.6865589375)
T,_th=uv_transform(ANG)
# footprint bbox in local frame (metres, anchor origin)
_loc=[(x*math.cos(math.radians(ANG))+y*math.sin(math.radians(ANG)),-x*math.sin(math.radians(ANG))+y*math.cos(math.radians(ANG))) for x,y in PTS]
U0=min(p[0] for p in _loc); U1=max(p[0] for p in _loc); V0=min(p[1] for p in _loc); V1=max(p[1] for p in _loc)
CU=(U0+U1)/2; CV=(V0+V1)/2; Wd=U1-U0; Dp=V1-V0
def build():
    s=UVSculptor(PTS,T,_th)
    def W(p,q,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win((p,q),t,w,h0,h1,kind)
    s.box(U0,U1,V0,V1,0,1.1,mat='trim')  # raised basement
    s.walls(U0,U1,V0,V1,1.1,5.4)
    s.box(U0,U1,V0,V1,5.4,5.65,mat='roof')
    W((U0,V0),(U0,V1),[0.5],1.7,1.2,4.1,'door')  # west entry
    for t in (0.14,0.32,0.68,0.86): W((U0,V0),(U0,V1),[t],1.25,2.0,4.5)
    for t in (0.2,0.45,0.7,0.9):
     W((U0,V0),(U1,V0),[t],1.1,2.0,4.5); W((U0,V1),(U1,V1),[t],1.1,2.0,4.5)
    for t in (0.3,0.7): W((U1,V0),(U1,V1),[t],1.1,2.0,4.5)
    W((U1,V0),(U1,V1),[0.5],1.4,1.2,3.8,'door')  # rear/loading door
    s.steps(((U0,V0),(U0,V1)),0.5,w=2.6,top=1.1,n=6)
    s.band(U0,U1,V0,V1,5.0,5.4,mat='trim',off=0.12)  # cast-concrete coping
    s.band(U0,U1,V0,V1,1.1,1.45,mat='trim',off=0.08)  # water table
    for v in (CV-1.5,CV+1.5): s.box(U0-0.18,U0+0.05,v-0.28,v+0.28,1.2,4.7,mat='trim')  # entry pilasters
    s.box(U0-0.22,U0+0.08,CV-1.9,CV+1.9,4.7,5.05,mat='trim')  # entablature
    # stage-5 fix: 5-bay west front, pilasters/entablature, lanterns, steps
    for t in (0.13,0.32,0.68,0.87): W((U0-0.06,V0),(U0-0.06,V1),[t],1.5,1.95,4.65,'arch')
    W((U0-0.06,V0),(U0-0.06,V1),[0.5],2.0,1.15,4.25,'door')
    W((U0-0.1,V0),(U0-0.1,V1),[0.5],1.9,4.3,4.75)
    for v in (CV-1.7,CV+1.7):
     s.box(U0-0.32,U0+0.02,v-0.34,v+0.34,1.1,4.85,mat='trim')
     for dv in (-0.16,0,0.16): s.box(U0-0.36,U0-0.3,v+dv-0.04,v+dv+0.04,1.4,4.6,mat='roof')
     s.box(U0-0.55,U0-0.3,v-0.16,v+0.16,3.1,3.65,mat='roof')
     W((U0-0.56,v-0.14),(U0-0.56,v+0.14),[0.5],0.24,3.2,3.55)
    s.box(U0-0.38,U0+0.05,CV-2.2,CV+2.2,4.85,5.25,mat='trim')
    s.band(U0,U1,V0,V1,5.05,5.45,mat='trim',off=0.14)
    s.steps(((U0,V0),(U0,V1)),0.5,w=3.0,top=1.1,n=9)
    for t in (0.18,0.42,0.66,0.9):
     W((U0,V0-0.05),(U1,V0-0.05),[t],1.25,1.95,4.6); W((U0,V1+0.05),(U1,V1+0.05),[t],1.25,1.95,4.6)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Parapet 5.4/total 5.8 m (raised basement + 1 story) from photos; Overture height 4.38 m approx.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
