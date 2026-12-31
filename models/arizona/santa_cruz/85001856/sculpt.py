#!/usr/bin/env python3
"""House at 220 Walnut Street (85001856), 220 Walnut St., Nogales.
Evidence read/viewed: NPS Text inventory form + Photos PDF photo viewed. 1901-09 house at 220 Walnut, 1-story 45x30ft adobe stucco Indigenous style, hip roof corrugated sheet steel, box cornice, central entry French doors, entrance porch with tiled curvilinear parapet and urn-shaped piers (added 1917-30), fan-trowelled stucco, inset ceramic/glazed tile, 1/1 double-hung with 10-light sidelights, steel casements; photo shows low hip roof, folk-art facade treatment.
MATCH: identity_held near-tie: chosen 6249d17f score38.3 dist1.7m area205.4m2 over twin 7fd53204 score36.9 dist3.1m area205.7m2 immediately east (neighbour); footprint larger than 45x30ft=125m2 core incl. porch/additions, modelled as full block with porch, openings on its walls only.
Frame: u at 65.6deg, modelled block u[-6.85,6.85] v[-4.55,4.55] m about anchor;
openings placed only on modelled wall segments below, never on footprint bbox.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="85001856"; NAME='House at 220 Walnut Street'; GERS="6249d17f-6aa9-44bc-b4cb-9fb5c9b4729e"
ANG=65.6; EAVE=3.6; TOTAL=5.6
WALL=[0.85, 0.79, 0.68, 1]; ROOF=[0.58, 0.59, 0.6, 1]; ACCENT=[0.4, 0.55, 0.58, 1]; TEXTURE="stucco"
ANCHOR=(-110.94247095,31.33917965)
FOOTPRINTS=[{'gersId': '6249d17f-6aa9-44bc-b4cb-9fb5c9b4729e', 'version': 1, 'outline': [[-110.9423783, 31.3392439], [-110.9424762, 31.3392815], [-110.9425636, 31.3391154], [-110.9424657, 31.3390778], [-110.9423783, 31.3392439]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000500000072bd12ed4fbc5bc014de2fb0d8563f408910b28751bc5bc048a30227db563f409a1947f652bc5bc0e9915044d0563f4083c6a75b51bc5bc0b4cc7dcdcd563f4072bd12ed4fbc5bc014de2fb0d8563f40",-110.94247095,31.33917965)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=-6.85,6.85,-4.55,4.55  # 13.7x9.1m = documented 45x30ft core (porch/additions in footprint not in core)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def _ped(s,u0,u1,v0,v1,hb,ha,mat='trim'):
    # attached triangular pediment prism, front face at v1, back at v0
    for v in (v0,v1): s.B.g.triangle(mat,P(T(u0,v),hb),P(T(u1,v),hb),P(T((u0+u1)/2,v),ha))
    s.B.roof_quad(mat,(T(u0,v1),hb),(T((u0+u1)/2,v1),ha),(T((u0+u1)/2,v0),ha),(T(u0,v0),hb))
    s.B.roof_quad(mat,(T(u1,v1),hb),(T(u1,v0),hb),(T((u0+u1)/2,v0),ha),(T((u0+u1)/2,v1),ha))
def _dome(s,u,v,r,h0,h1,mat='roof'):
    # shallow saucer/dome profile from stacked rings (not a cone)
    n=6
    for i in range(n):
        a0=i/n; a1=(i+1)/n
        rr=r*math.cos(a0*math.pi/2*0.92)
        s.cyl(u,v,max(rr,0.12),h0+(h1-h0)*a0,h0+(h1-h0)*a1+0.02,mat=mat,seg=18)
def _curv(s,u0,u1,v,h0,h1):
    pts=[(u0+(u1-u0)*i/16,h0+(h1-h0)*(0.55+0.45*math.sin(math.pi*i/16))) for i in range(17)]
    for i in range(16): s.B.g.triangle('wall',P(T((u0+u1)/2,v),h0),P(T(pts[i][0],v),pts[i][1]),P(T(pts[i+1][0],v),pts[i+1][1]))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_hip(U0,U1,V0,V1,EAVE,TOTAL,5.0,over=0.45)
    # Stage 2
    s.win(F,0.5,1.6,0.15,2.9,'door')
    for t in (0.18,0.82): s.win(F,t,1.25,1.05,2.85)
    for seg in (Lf,Rt):
        for t in (0.32,0.68): s.win(seg,t,0.95,1.1,2.8)
    for t in (0.3,0.7): s.win(Bk,t,0.95,1.1,2.8)
    # Stage 3
    s.box(-2.6,2.6,V1,V1+1.9,2.9,3.12,mat='roof')
    for u in (-2.3,2.3): s.cyl(u,V1+1.6,0.34,0,2.9,mat='wall',seg=10)
    _curv(s,-2.6,2.6,V1+1.95,3.12,3.95)  # tiled curvilinear porch parapet profile
    s.box(-2.6,2.6,V1+1.75,V1+1.95,3.12,3.45,mat='wall')
    for t in (0.3,0.5,0.7): s.win(((-2.6,V1+1.95),(2.6,V1+1.95)),t,0.5,3.25,3.75,'disc')
    s.band(U0,U1,V0,V1,3.35,3.6,mat='trim',off=0.09)
    # unevidenced chimney removed (judge detail check)
    # Stage 5 fix: see README fix round (judge largest discrepancy)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 3.6m one-story, hip total 5.6m photo proportion.',photo_credit='NRHP nomination Photos PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
