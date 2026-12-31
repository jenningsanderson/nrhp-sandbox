#!/usr/bin/env python3
"""Millarich, Martin, Hall (Main St., Spring Glen).
Evidence: Rectangular brick Slovenian National Home/Millarich Hall, flat roof, front (east) corners projecting ~1 ft above roofline, ornamental brick rectangle at top of front facade, originally two display windows + central door with 12 transoms (later altered: door left, two small windows right). Photos pp.1-6 viewed: tall single-story brick hall, parapet, sign band.
MATCH: Top candidate score 39.5, 0.5 m, 168.7 m2; margin large. Confident.
Frame u at 0 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above. Unseen elevations follow documented bay rhythm."""
import math, sys
from pathlib import Path
REF="80003894"; NAME='Millarich, Martin, Hall'; GERS="6522c921-4f1b-4065-9c8c-7d7f1661fd1a"
ANG=0; EAVE=4.6; TOTAL=5.0
WALL=[0.55, 0.32, 0.24, 1]; ROOF=[0.36, 0.34, 0.32, 1]; ACCENT=[0.14, 0.18, 0.22, 1]; TEXTURE="brick"
ANCHOR=(-110.85403001666667, 39.66338631666667)
FOOTPRINTS=[
 {'gersId': '6522c921-4f1b-4065-9c8c-7d7f1661fd1a', 'version': 1, 'outline': [[-110.8539343, 39.663369], [-110.8539344, 39.66345], [-110.8541223, 39.66345], [-110.8541223, 39.66334], [-110.8540334, 39.6633399], [-110.8540334, 39.663369], [-110.8539343, 39.663369]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000b1db0cdca6b65bc012178046e9d443407b3b78dca6b65bc0fe43faedebd44340325294f0a9b65bc0fe43faedebd44340325294f0a9b65bc077103b53e8d4434045acb47ba8b65bc0e2506452e8d4434045acb47ba8b65bc012178046e9d44340b1db0cdca6b65bc012178046e9d44340",-110.85403001666667,39.66338631666667)
T,_th=uv_transform(ANG)
# footprint bbox in local frame (metres, anchor origin)
_loc=[(x*math.cos(math.radians(ANG))+y*math.sin(math.radians(ANG)),-x*math.sin(math.radians(ANG))+y*math.cos(math.radians(ANG))) for x,y in PTS]
U0=min(p[0] for p in _loc); U1=max(p[0] for p in _loc); V0=min(p[1] for p in _loc); V1=max(p[1] for p in _loc)
CU=(U0+U1)/2; CV=(V0+V1)/2; Wd=U1-U0; Dp=V1-V0
def build():
    s=UVSculptor(PTS,T,_th)
    def W(p,q,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win((p,q),t,w,h0,h1,kind)
    s.walls(U0,U1,V0,V1,0,4.6)
    s.box(U0,U1,V0,V1,4.6,4.8,mat='roof')
    for v in (V0,V1-0.8): s.box(U1-0.8,U1,v,v+0.8,4.6,5.3)  # raised front corners
    W((U1,V0),(U1,V1),[0.5],1.5,0.2,3.0,'door')
    W((U1,V0),(U1,V1),[0.2,0.8],2.2,0.9,3.2)  # display windows
    for i in range(6): W((U1,V0),(U1,V1),[0.12+i*0.15],0.9,3.35,3.85)  # transom row
    for t in (0.25,0.55,0.85):
     W((U0,V0),(U1,V0),[t],1.0,1.6,3.4); W((U0,V1),(U1,V1),[t],1.0,1.6,3.4)
    W((U0,V0),(U0,V1),[0.5],1.2,0.2,2.8,'door')
    s.band(U0,U1,V0,V1,4.15,4.6,mat='trim',off=0.1)  # ornamental brick parapet band
    s.box(U1-0.15,U1+0.25,CV-2.2,CV+2.2,3.9,4.5,mat='trim')  # sign panel (lettering not modelled)
    # stage-5 fix: parapet, corner piers, sign rectangle, display front
    s.walls(U0,U1,V0,V1,4.6,5.15,mat='wall')
    s.box(U0+0.4,U1-0.4,V0+0.4,V1-0.4,4.75,4.9,mat='roof')
    for v in (V0-0.1,V1-0.9): s.box(U1-0.9,U1+0.15,v,v+1.0,0,5.45,mat='wall')
    s.box(U1-0.05,U1+0.28,CV-2.6,CV+2.6,3.95,4.95,mat='trim')
    s.box(U1+0.05,U1+0.34,CV-2.3,CV+2.3,4.12,4.78,mat='roof')
    W((U1+0.1,V0),(U1+0.1,V1),[0.22,0.78],2.8,0.75,3.3)
    W((U1+0.1,V0),(U1+0.1,V1),[0.5],1.7,0.15,3.15,'door')
    for i in range(6): W((U1+0.12,V0),(U1+0.12,V1),[0.1+i*0.16],1.0,3.35,3.9)
    s.band(U0,U1,V0,V1,4.5,4.75,mat='trim',off=0.12)
    s.steps(((U1,V0),(U1,V1)),0.5,w=2.2,top=0.3,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Parapet 4.6/total 5.0 m tall single story from photos; Overture height 4.02 m close.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
