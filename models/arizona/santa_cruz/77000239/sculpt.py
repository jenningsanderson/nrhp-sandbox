#!/usr/bin/env python3
"""Santa Cruz County Courthouse (77000239), Court and Morley Sts., Nogales.
Evidence read/viewed: NPS Text (OCR-poor) + Photos incl. 1967 front view looking ENE and interior stair/dome viewed. 1903-04 Trost & Rust stone courthouse, 2 stories, central pedimented portico on four columns, domed cupola with finial/statue, arched upper windows, rusticated stone walls, corner urns/pinnacles, raised on terraced hill. Overture name 'Historic 1904 Courthouse'.
MATCH: Score38.4 dist15.1m area698.6m2 name-sim 0.54 'Historic 1904 Courthouse', margin 18.2 over merged 5962m2 block explicitly rejected; cross-shaped outline matches portico+wing plan.
Frame: u at -39.9deg, modelled block u[-8,4] v[-17,10] m about anchor;
openings placed only on modelled wall segments below, never on footprint bbox.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="77000239"; NAME='Santa Cruz County Courthouse'; GERS="f6bc6d64-8fda-4a96-b109-6d215ab1b788"
ANG=-39.9; EAVE=8.6; TOTAL=13.0
WALL=[0.55, 0.47, 0.4, 1]; ROOF=[0.45, 0.46, 0.48, 1]; ACCENT=[0.85, 0.82, 0.75, 1]; TEXTURE="ashlar"
ANCHOR=(-110.93774767,31.33640099)
FOOTPRINTS=[{'gersId': 'f6bc6d64-8fda-4a96-b109-6d215ab1b788', 'version': 2, 'outline': [[-110.9376228, 31.3364795], [-110.937713, 31.3365443], [-110.9377729, 31.3364834], [-110.937851, 31.3365395], [-110.9379508, 31.336438], [-110.9378818, 31.3363884], [-110.9379356, 31.3363338], [-110.937832, 31.3362594], [-110.9377711, 31.3363214], [-110.937684, 31.3362589], [-110.9375977, 31.3363466], [-110.9376222, 31.3363642], [-110.9375828, 31.3364042], [-110.9376497, 31.3364522], [-110.9376228, 31.3364795]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000f000000f97e0f0302bc5bc04146408523563f402e02637d03bc5bc0bc276ac427563f40ce24a07804bc5bc09aa5aec623563f40566133c005bc5bc0ec4fe27327563f4073d0ca6207bc5bc0b421ffcc20563f40dfa0624106bc5bc0f7c0d88c1d563f4044f0092307bc5bc0168acff819563f401b49827005bc5bc0fbf8951815563f409368137104bc5bc0e7f1c52819563f40e17ec00303bc5bc02b7d321015563f408293c89901bc5bc0ec1e8fcf1a563f403b408b0002bc5bc0928bd6f61b563f40b2d2495b01bc5bc0af3ced951e563f40ab26e37302bc5bc0d1aa3bbb21563f40f97e0f0302bc5bc04146408523563f40",-110.93774767,31.33640099)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=-8,4,-17,10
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
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_hip(U0,U1,V0,V1,EAVE,10.4,3.2,over=0.3)
    s.walls(-17,-8,-9,5,0,7.9); s.roof_hip(-17,-8,-9,5,7.9,9.5,2.6,over=0.3)
    s.walls(4,15,-8,5,0,7.9); s.roof_hip(4,15,-8,5,7.9,9.5,2.6,over=0.3)
    s.cyl(-2,-3,4.3,9.2,11.0,mat='wall',seg=18)
    _dome(s,-2,-3,4.5,11.0,12.7)  # domed cupola, not grey cone
    # Stage 2
    for seg in (((-17,5),(-8,5)),((4,5),(15,5))):
        for t in (0.25,0.55,0.85):
            s.win(seg,t,1.05,4.6,7.2,'arch'); s.win(seg,t,1.0,1.3,3.6,'arch')
    for t in (0.3,0.7): s.win(F,t,1.05,4.6,7.2,'arch')
    s.win(F,0.5,1.6,0.2,3.4,'door')
    for seg in (Lf,Rt):
        for t in (0.25,0.5,0.75): s.win(seg,t,1.0,4.6,7.1,'arch')
    for t in (0.3,0.7): s.win(Bk,t,1.0,4.6,7.1,'arch')
    # Stage 3
    s.box(-7,3,10,14.3,7.9,8.25,mat='trim')
    for u in (-6.2,-3.4,-0.6,2.2): s.column(u,13.7,0,7.9,0.34)
    _ped(s,-7,3,10,14.3,8.25,9.9)  # attached triangular pediment, back tied to main block at v=10
    s.box(-7.2,3.2,13.9,14.45,8.05,8.3,mat='trim')  # pediment cornice
    s.band(U0,U1,V0,V1,8.25,8.6,mat='trim',off=0.09)
    for u,v in ((-16.5,4.5),(-8.5,4.5),(4.5,4.5),(14.5,4.5)): s.chimney(u,v,7.9,8.9,0.5)
    s.cyl(-2,-3,0.32,12.65,13.05,mat='trim',seg=10); s.column(-2,-3,13.05,13.85,0.1,mat='trim')  # finial/statue base+figure post
    s.box(-8,4,14.3,16.2,0,0.35,mat='trim'); s.box(-8.8,4.8,16.2,17.6,0,0.18,mat='trim')  # terraced setting
    s.steps(((-7,14.3),(3,14.3)),0.5,w=3.4,top=0.45,n=3)
    # Stage 5 fix: see README fix round (judge largest discrepancy)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Total 13.0m matches Overture height 13.04m (dome); eave 8.6m two-story photo proportion.',photo_credit='NRHP nomination Photos PDF')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
