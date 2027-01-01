#!/usr/bin/env python3
"""Murdoch, John, House (261 N. 400 West, Heber City).
Evidence: 1880 John Murdoch House: 1.5-story frame/adobe asymmetrical cross-plan, steep cross gables, symmetrical main facade, hipped-roof front porch with turned supports, fieldstone foundation, pine siding scored vertically to imitate stone, wide moulded cornice with gable returns, pedimental headers over 2/2 windows, oval-light front door, rear hipped porch wrapping back. Photos p.1 viewed (front looking east to west, picket fence). Section 7 read.
MATCH: Point-in-footprint top candidate score 90.0, 263 m2, margin 65.6. Confident (trace includes porches/additions).
Frame u at 0 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above. Unseen elevations follow documented bay rhythm."""
import math, sys
from pathlib import Path
REF="80003985"; NAME='Murdoch, John, House'; GERS="5340bf3b-4850-4e8b-a1c5-88fbd0287c34"
ANG=0; EAVE=5.2; TOTAL=8.8
WALL=[0.84, 0.78, 0.66, 1]; ROOF=[0.42, 0.36, 0.32, 1]; ACCENT=[0.3, 0.34, 0.3, 1]; TEXTURE="clapboard"
ANCHOR=(-111.420749625, 40.511207275000004)
FOOTPRINTS=[
 {'gersId': '5340bf3b-4850-4e8b-a1c5-88fbd0287c34', 'version': 1, 'outline': [[-111.4207327, 40.5112105], [-111.4207352, 40.5112909], [-111.4208906, 40.511288], [-111.4208886, 40.5112228], [-111.4207707, 40.511225], [-111.4207668, 40.5111027], [-111.4206045, 40.5111056], [-111.4206079, 40.5112127], [-111.4207327, 40.5112105]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000e6b6d848edda5bc0976f7d586f414440aa115553edda5bc0071feffa71414440688c20dfefda5bc02b6b9be2714144409710bdd6efda5bc01a7cabbf6f4144405de73ae8edda5bc0e5f21fd26f414440864fdfd7edda5bc0dbb232d06b4144403a03232febda5bc0b76686e86b4144401cbc653debda5bc062e6f16a6f414440e6b6d848edda5bc0976f7d586f414440",-111.420749625,40.511207275000004)
T,_th=uv_transform(ANG)
_loc=[(x*math.cos(math.radians(ANG))+y*math.sin(math.radians(ANG)),-x*math.sin(math.radians(ANG))+y*math.cos(math.radians(ANG))) for x,y in PTS]
U0=min(q[0] for q in _loc); U1=max(q[0] for q in _loc); V0=min(q[1] for q in _loc); V1=max(q[1] for q in _loc)
CU=(U0+U1)/2; CV=(V0+V1)/2; Wd=U1-U0; Dp=V1-V0
def build():
    s=UVSculptor(PTS,T,_th)
    def W(p,q,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win((p,q),t,w,h0,h1,kind)
    s.box(U0+0.8,U1-0.8,V0+0.8,V1-0.8,0,0.6,mat='trim')
    s.walls(U0+2,U1-2,V0+2,V1-2,0.6,5.2)
    s.roof_gable(U0+2,U1-2,V0+2,V1-2,5.2,8.8,axis='u',over=0.55)
    s.roof_gable(U1-6.6,U1-0.8,V0+0.8,V1-0.8,5.2,8.6,axis='v',over=0.5)
    W((U1-0.8,V0+0.8),(U1-0.8,V1-0.8),[0.5],1.15,0.6,2.95,'door')
    W((U1-0.8,V0+0.8),(U1-0.8,V1-0.8),[0.2,0.8],1.0,1.15,3.05); W((U1-0.8,V0+0.8),(U1-0.8,V1-0.8),[0.2,0.5,0.8],0.95,3.8,5.0)
    W((U0+0.8,V0+0.8),(U1-0.8,V0+0.8),[0.22,0.55,0.85],1.0,1.15,3.05); W((U0+0.8,V1-0.8),(U1-0.8,V1-0.8),[0.22,0.55,0.85],1.0,1.15,3.05)
    W((U0+0.8,V0+0.8),(U0+0.8,V1-0.8),[0.35,0.7],1.0,1.15,3.05)
    s.roof_hip(U1-0.8,U1+0.5,CV-4.2,CV+4.2,3.25,4.1,1.0,over=0.3)
    for t in (0.06,0.28,0.5,0.72,0.94): s.column(U1+0.25,CV-4.2+8.4*t,0.6,3.3,0.12)
    s.box(U1-0.8,U1+0.5,CV-4.2,CV+4.2,0.3,0.62,mat='trim')
    s.roof_hip(U0-0.5,U0+0.8,CV-3.6,CV+3.6,3.1,3.9,0.9,over=0.25)
    for t in (0.08,0.5,0.92): s.column(U0-0.25,CV-3.6+7.2*t,0.6,3.15,0.11)
    s.band(U0+0.8,U1-0.8,V0+0.8,V1-0.8,4.92,5.25,mat='trim',off=0.1)
    s.chimney(CU,CV,7.4,9.4,0.75,mat='wall')
    s.rail(((U1+1.6,V0+1),(U1+1.6,V1-1)),0,1.05,n=16)

    # stage-5: turned supports, oval-light door, headers, returns
    for t in (0.06,0.28,0.5,0.72,0.94):
        v=CV-4.2+8.4*t
        s.cyl(U1+0.25,v,0.19,0.6,1.05,mat='trim',seg=10)
        s.cyl(U1+0.25,v,0.15,2.55,3.3,mat='trim',seg=10)
        s.box(U1+0.05,U1+0.45,v-0.2,v+0.2,3.05,3.3,mat='trim')
    W((U1-0.8,V0+0.8),(U1-0.8,V1-0.8),[0.5],0.55,1.85,2.55,'disc')
    for t in (0.2,0.8):
        v=V0+0.8+(Dp-1.6)*t
        s.box(U1-0.95,U1-0.6,v-0.68,v+0.68,3.07,3.32,mat='trim')
        s.pyramid(U1-0.78,v,0.18,0.68,3.32,3.56)
    for v in (V0+0.8,V1-0.8): s.box(U1-2.6,U1-0.55,v-0.16,v+0.16,4.92,5.25,mat='trim')
    s.rail(((U1+0.25,CV-4.0),(U1+0.25,CV+4.0)),0.62,1.45,n=14)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 5.2/ridge 8.8 m steep cross-gable 1.5 story; no Overture height.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
