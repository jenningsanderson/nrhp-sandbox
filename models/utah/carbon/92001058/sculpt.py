#!/usr/bin/env python3
"""Harmon, Oliver John, House (211 S. 200 East, Price).
Evidence: 1908 1.5-story frame Queen Anne cross-wing house, prominent gables, irregular plan, asymmetrical facade, large bay windows (north bay with segmental hip roof over short second-floor windows; south main-level bay), patterned shingle gable ends (diamond/half-round), decorative octagon shingle band, covered porch on pedestals, pair of brick chimneys at east-extension hip ridge. Photos pp.1-4 viewed.
MATCH: Top candidate score 37.4, 2.6 m, 163 m2; margin large. Confident.
Frame u at 0 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above. Unseen elevations follow documented bay rhythm."""
import math, sys
from pathlib import Path
REF="92001058"; NAME='Harmon, Oliver John, House'; GERS="82c1a94b-ed59-40d6-8d52-84ca27f4874a"
ANG=0; EAVE=5.6; TOTAL=8.6
WALL=[0.78, 0.68, 0.52, 1]; ROOF=[0.36, 0.3, 0.26, 1]; ACCENT=[0.14, 0.18, 0.22, 1]; TEXTURE="clapboard"
ANCHOR=(-110.80692185000001, 39.596341475)
FOOTPRINTS=[
 {'gersId': '82c1a94b-ed59-40d6-8d52-84ca27f4874a', 'version': 1, 'outline': [[-110.8068294, 39.596295], [-110.8068294, 39.5963879], [-110.8070143, 39.596388], [-110.8070143, 39.596295], [-110.8068294, 39.596295]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000e29cc717a3b35bc058e2016553cc4340e29cc717a3b35bc0751d4f7056cc4340e1794e1fa6b35bc009dd257156cc4340e1794e1fa6b35bc058e2016553cc4340e29cc717a3b35bc058e2016553cc4340",-110.80692185000001,39.596341475)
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
    s.walls(U0+2,U1-2,V0,V1,0.6,5.6)
    s.roof_gable(U0+2,U1-2,V0,V1,5.6,8.6,axis='u',over=0.5)
    s.roof_gable(U0+4,U0+10,V0-0.5,V1+0.5,5.6,8.2,axis='v',over=0.45)  # cross gable
    s.cyl(CU-2,V1-0.2,1.9,0.6,4.6,seg=8)  # north bay
    s.cone(CU-2,V1-0.2,2.2,4.6,5.7,seg=8)  # segmental hip over bay
    s.cyl(CU+3,V0+0.2,1.7,0.6,3.6,seg=8)  # south bay
    s.cone(CU+3,V0+0.2,2.0,3.6,4.5,seg=8)
    s.roof_hip(U0,U0+5,V0,V0+5,3.2,4.1,1.2,over=0.35)  # covered porch SW
    W((U0+2,V0),(U1-2,V0),[0.2,0.55,0.85],1.0,1.2,3.2); W((U0+2,V0),(U1-2,V0),[0.35,0.7],0.95,4.0,5.4)
    W((U0+2,V1),(U1-2,V1),[0.2,0.8],1.0,1.2,3.2); W((U0+2,V1),(U1-2,V1),[0.5],1.4,4.2,5.2)
    W((CU-3.6,V1+1.4),(CU-0.4,V1+1.4),[0.5],1.2,1.2,3.4)
    W((U0+2,V0),(U0+2,V1),[0.35],1.1,0.7,3.1,'door')
    W((U1-2,V0),(U1-2,V1),[0.3,0.7],1.0,1.2,3.2); W((U1-2,V0),(U1-2,V1),[0.5],0.8,4.2,5.6)
    for u,v in ((U0+0.5,V0+0.5),(U0+0.5,V0+4.5),(U0+4.5,V0+0.5)):
     s.box(u-0.3,u+0.3,v-0.3,v+0.3,0.6,1.5,mat='trim'); s.column(u,v,1.5,3.2,0.13)  # pedestal+column
    s.band(U0+2,U1-2,V0,V1,3.55,3.85,mat='trim',off=0.09)  # octagon shingle band level
    s.chimney(U1-4,CV,7.4,9.1,0.75,mat='wall'); s.chimney(U1-6.5,CV,7.4,9.1,0.75,mat='wall')
    s.brackets(((U0+2,V0),(U1-2,V0)),5.5,n=10)
    # stage-5 fix: shingle gables/band, bays, pedestals, windows
    s.band(U0+2,U1-2,V0,V1,3.5,3.95,mat='roof',off=0.1)
    for h in (4.6,5.15): s.band(U0+2,U1-2,V0,V1,h,h+0.12,mat='roof',off=0.06)
    W((CU-3.8,V1+1.55),(CU-0.2,V1+1.55),[0.5],1.6,1.1,3.55)
    W((CU+1.6,V0-1.45),(CU+4.4,V0-1.45),[0.5],1.5,1.1,3.3)
    W((U0+4,V0-0.55),(U0+10,V0-0.55),[0.5],1.1,6.2,7.7,'arch')
    W((U1-2.05,V0),(U1-2.05,V1),[0.5],1.0,6.0,7.5,'arch')
    for u,v in ((U0+0.5,V0+0.5),(U0+0.5,V0+4.5),(U0+4.5,V0+0.5)):
     s.box(u-0.42,u+0.42,v-0.42,v+0.42,0.6,1.6,mat='trim'); s.column(u,v,1.6,3.2,0.16)
    s.rail(((U0+0.5,V0+0.5),(U0+4.5,V0+0.5)),0.6,1.55,n=10)
    for t in (0.12,0.38,0.68,0.92):
     W((U0+2,V0-0.05),(U1-2,V0-0.05),[t],1.05,1.15,3.3); W((U0+2,V1+0.05),(U1-2,V1+0.05),[t],1.05,1.15,3.3)
     W((U0+2,V0-0.05),(U1-2,V0-0.05),[t],0.95,3.95,5.45)
    s.chimney(U1-4,CV,7.4,9.35,0.85,mat='wall'); s.chimney(U1-6.5,CV,7.4,9.35,0.85,mat='wall')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 5.6/ridge 8.6 m 1.5-story cross-gable from photos; no Overture height.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
