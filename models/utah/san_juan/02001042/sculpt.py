#!/usr/bin/env python3
"""St. Christopher's Episcopal Mission (UT 163, Bluff).
Evidence: St. Christopher's Mission complex (1943-51), UT-163 east of Bluff: 3 contributing + 8 noncontributing buildings; coursed-rubble sandstone, vernacular Mission style, arched courtyard entryways, multi-light wood casements, shallow-pitched shed roofs (Section 7); Photos pp.1-4 clinic elevations viewed. Modelled building is the long stone block at the NRHP point; rest of complex not modelled.
MATCH: Top candidate 6aa52e4c score 34.4, 5.6 m, 178 m2, margin 34.4 over next; complex identity held — which contributing building the trace is (clinic/mission-house wing) is not proven, anchor unverified.
Frame u at 77 deg from east (footprint long axis), v 90 deg CCW; anchor =
footprint ring vertex-mean, never the NRHP point. No procedural generator;
explicit dimensions from evidence above. Unseen elevations follow the
documented bay rhythm; facade orientation in local frame is approximate."""
import math, sys
from pathlib import Path
REF="02001042"; NAME="St. Christopher's Episcopal Mission"; GERS="6aa52e4c-9a50-4e13-a658-aadd83114b82"
ANG=77; EAVE=3.2; TOTAL=4.1
WALL=[0.72, 0.58, 0.42, 1]; ROOF=[0.45, 0.33, 0.24, 1]; ACCENT=[0.35, 0.26, 0.18, 1]; TEXTURE="stone"
ANCHOR=(-109.51424285, 37.2849906)
FOOTPRINTS=[
 {'gersId': '6aa52e4c-9a50-4e13-a658-aadd83114b82', 'version': 1, 'outline': [[-109.5143085, 37.2849058], [-109.5142099, 37.2848945], [-109.5141772, 37.2850754], [-109.5142758, 37.2850867], [-109.5143085, 37.2849058]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000082e3326eea605bc069b812cb77a44240e2f1a3d0e8605bc0b727486c77a4424054967c47e8605bc072f2c7597da44240f3870be5e9605bc0258392b87da4424082e3326eea605bc069b812cb77a44240",-109.51424285,37.2849906)
T,_th=uv_transform(ANG)
_loc=[(x*math.cos(math.radians(ANG))+y*math.sin(math.radians(ANG)),-x*math.sin(math.radians(ANG))+y*math.cos(math.radians(ANG))) for x,y in PTS]
U0=min(q[0] for q in _loc); U1=max(q[0] for q in _loc); V0=min(q[1] for q in _loc); V1=max(q[1] for q in _loc)
CU=(U0+U1)/2; CV=(V0+V1)/2; Wd=U1-U0; Dp=V1-V0
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    def tri(p,q,r,mat="roof"):
        def P(z):
            x,y=s.T(z[0],z[1]); return [x,z[2],-y]
        s.B.g.triangle(mat,P(p),P(q),P(r))

    a,b,c0,d0=CU-Wd*0.500+0.25,CU+Wd*0.500-0.25,CV-Dp*0.500+0.25,CV+Dp*0.500-0.25
    s.box(a-0.15,b+0.15,c0-0.15,d0+0.15,0,0.4,mat='trim')  # foundation
    s.walls(a,b,c0,d0,0.4,EAVE)
    s.roof_shed_v(a,b,c0,d0,EAVE,TOTAL,over=0.4)
    # regular multi-light casement rhythm, 6 bays, centre bay is arched entry
    W(((a,c0),(b,c0)),[0.09,0.25,0.41,0.59,0.75,0.91],1.25,1.0,2.55,'rect')
    W(((a,d0),(b,d0)),[0.09,0.25,0.41,0.59,0.75,0.91],1.25,1.0,2.55,'rect')
    W(((b,c0),(b,d0)),[0.28,0.72],1.25,1.0,2.55,'rect')
    W(((a,c0),(a,d0)),[0.28,0.72],1.25,1.0,2.55,'rect')
    # arched courtyard entries front and back (tall arch openings + steps)
    W(((a,c0),(b,c0)),[0.5],1.5,0.4,2.95,'arch')
    W(((a,d0),(b,d0)),[0.5],1.5,0.4,2.95,'arch')
    s.steps(((a,c0),(b,c0)),0.5,w=2.0,top=0.4,n=3)
    s.steps(((a,d0),(b,d0)),0.5,w=2.0,top=0.4,n=3)
    s.band(a,b,c0,d0,EAVE-0.3,EAVE-0.08,mat='trim',off=0.06)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.2 m, total 4.1 m from Section 7/photo proportion and footprint scale; Overture height None noted, not adopted where it conflicts with documented stories.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
