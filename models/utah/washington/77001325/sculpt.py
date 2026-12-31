#!/usr/bin/env python3
"""St. George Temple (Bounded by 200 East, 300 East, 400 South, and 500 South, St. George).
Evidence: Whitened red sandstone temple 142x96 ft incl. buttresses, 80 ft to parapet, flat roof, two stories + basement, cylindrical stair towers at east corners, central east tower 31 ft square with vane 175 ft; photo p.1 viewed (east elevation): castellated corner towers, stepped central tower with cupola, tall arched windows two levels, round windows, central arched entrance.
MATCH: Candidate bc26b2cb named 'St. George Utah Temple', score 57.9, 3.7 m, 1174 m2; larger 3038 m2 'St. George Temple Annex' rejected by name/size. Documented 43.3x29.3 m modelled within trace.
Frame: u at 0 deg from east, v 90 deg CCW from u; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above. Unseen elevations follow the documented
bay rhythm."""
import math, sys
from pathlib import Path
REF="77001325"; NAME='St. George Temple'; GERS="bc26b2cb-d37d-4a04-b429-9d88987421b0"
ANG=0; EAVE=22.0; TOTAL=48.0
WALL=[0.95, 0.94, 0.91, 1]; ROOF=[0.66, 0.64, 0.60, 1]; ACCENT=[0.10, 0.14, 0.18, 1]; TEXTURE="stucco"
ANCHOR=(-113.57806466250001, 37.10052759166667)
FOOTPRINTS=[
 {'gersId': 'bc26b2cb-d37d-4a04-b429-9d88987421b0', 'version': 1, 'outline': [[-113.5783289, 37.1005925], [-113.5783625, 37.1005925], [-113.5783622, 37.1004573], [-113.5783248, 37.1004574], [-113.5783247, 37.1004293], [-113.5782857, 37.1004298], [-113.5782864, 37.1004052], [-113.577929, 37.1004032], [-113.5779066, 37.1003887], [-113.5778821, 37.1003892], [-113.5778622, 37.1004086], [-113.5778613, 37.1004385], [-113.577862, 37.1004854], [-113.5778325, 37.1004867], [-113.5778328, 37.1005708], [-113.5778568, 37.1005708], [-113.577857, 37.1006456], [-113.5778784, 37.1006634], [-113.5779119, 37.1006645], [-113.5779425, 37.1006452], [-113.5779577, 37.1006454], [-113.5782875, 37.1006449], [-113.5782875, 37.1006237], [-113.5783289, 37.1006236], [-113.5783289, 37.1005925]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, Builder, install_panelization, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000190000003af5375703655cc087dc0c37e08c4240e6ae25e403655cc087dc0c37e08c4240878fe3e203655cc07e12e9c8db8c4240cf9d054603655cc013d2bfc9db8c4240043e9a4503655cc0b48707deda8c4240a54f06a202655cc09c4539e2da8c42402eeef5a402655cc0962cdd13da8c42403d9aeac9fc645cc0f6341603da8c424020c9f66bfc645cc0a9b17389d98c4240671c3405fc645cc0916fa58dd98c42400ea6bcb1fb645cc05b9e6230da8c4240f047f6adfb645cc03161342bdb8c424079e6e5b0fb645cc0dc5ca1b4dc8c424038842a35fb645cc06b1789bfdc8c424097a36c36fb645cc05e770481df8c42405c71169bfb645cc05e770481df8c4240f030ed9bfb645cc03f3e7cf4e18c42402644aff5fb645cc0bc73cd89e28c4240089e3182fc645cc021af0793e28c4240fc1d8a02fd645cc0ec3f21f1e18c42402bfe4a42fd645cc015bfcef2e18c4240e10b93a902655cc02d019deee18c4240e10b93a902655cc0ec59c63ce18c42403af5375703655cc0579aef3be18c42403af5375703655cc087dc0c37e08c4240",-113.57806466250001,37.10052759166667)
T,_th=uv_transform(ANG)
_loc=[(x*math.cos(math.radians(ANG))+y*math.sin(math.radians(ANG)),-x*math.sin(math.radians(ANG))+y*math.cos(math.radians(ANG))) for x,y in PTS]
U0=min(p[0] for p in _loc); U1=max(p[0] for p in _loc); V0=min(p[1] for p in _loc); V1=max(p[1] for p in _loc)
CU=(U0+U1)/2; CV=(V0+V1)/2; Wd=U1-U0; Dp=V1-V0
def build():
    if not getattr(Builder,'_wa1_panelized',False):
        install_panelization(Builder,[True,2.2]); Builder._wa1_panelized=True
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.0)
    def W(p,q,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win((p,q),t,w,h0,h1,kind)
    def FLAT(u0,u1,v0,v1,h,par=0.45):
        # flat roof kept flat: thin panelized slab + parapet + trim coping
        n=max(1,int((u1-u0)/2.2))
        for i in range(n):
            a=u0+(u1-u0)*i/n; b=u0+(u1-u0)*(i+1)/n
            s.box(a-0.02,b+0.02,v0-0.12,v1+0.12,h,h+0.18,mat='roof')
        s.band(u0,u1,v0,v1,h+0.18,h+0.18+par,mat='wall',off=0.02)
        s.band(u0,u1,v0,v1,h+0.06+par,h+0.18+par,mat='trim',off=0.09)
    # main block west, east front with corner cylinders + central tower
    s.box(U0+2.0,CU+17.5,V0+1.2,V1-1.2,0,2.4,mat='trim')
    s.walls(U0+2.0,CU+17.5,V0+1.6,V1-1.6,2.4,22.0)
    FLAT(U0+2.0,CU+17.5,V0+1.6,V1-1.6,22.0,par=1.1)
    # castellated parapet merlons
    for i in range(16):
        u=U0+2.6+i*2.55
        s.box(u-0.55,u+0.55,V0+1.35,V0+1.95,23.3,24.3,mat='wall')
        s.box(u-0.55,u+0.55,V1-1.95,V1-1.35,23.3,24.3,mat='wall')
    # east corner cylindrical stair towers with caps
    for vv in (V0+3.4,V1-3.4):
        # white castellated corner towers: flat cap + merlons, no dark cones
        s.cyl(CU+17.5,vv,2.5,0,24.6,mat='wall',seg=14)
        s.cyl(CU+17.5,vv,2.62,24.6,24.95,mat='trim',seg=14)
        for i in range(10):
            ang=i*3.14159/5
            s.box(CU+17.5+2.35*math.cos(ang)-0.42,CU+17.5+2.35*math.cos(ang)+0.42,
                  vv+2.35*math.sin(ang)-0.42,vv+2.35*math.sin(ang)+0.42,24.95,26.0,mat='wall')
    # central east tower, stepped stages to cupola
    s.walls(CU+15.5,U1-0.4,CV-4.8,CV+4.8,0,27.0)
    s.band(CU+15.5,U1-0.4,CV-4.8,CV+4.8,26.2,27.0,mat='trim',off=0.14)
    s.walls(CU+16.3,U1-1.2,CV-3.9,CV+3.9,27.0,34.0)
    s.band(CU+16.3,U1-1.2,CV-3.9,CV+3.9,33.2,34.0,mat='trim',off=0.14)
    s.walls(CU+17.0,U1-1.9,CV-3.1,CV+3.1,34.0,39.5)
    W((U1-1.9,CV-3.1),(U1-1.9,CV+3.1),[0.5],1.6,35.2,38.6,'arch')
    W((CU+17.0,CV-3.1),(U1-1.9,CV-3.1),[0.5],1.6,35.2,38.6,'arch')
    W((CU+17.0,CV+3.1),(U1-1.9,CV+3.1),[0.5],1.6,35.2,38.6,'arch')
    # slender white cupola (trim) with arched openings
    s.cyl(CU+19.6,CV,2.35,39.5,42.3,mat='trim',seg=14)
    s.cone(CU+19.6,CV,2.45,42.3,46.6,mat='trim',seg=14)
    s.cyl(CU+19.6,CV,0.16,46.0,48.0,mat='trim',seg=6)
    # east facade: central arched entrance, tall windows, round windows
    W((U1-0.4,CV-4.8),(U1-0.4,CV+4.8),[0.5],2.6,0,6.4,'arch')
    W((U1-0.4,CV-4.8),(U1-0.4,CV+4.8),[0.5],1.8,9.0,17.5,'arch')
    W((U1-0.4,CV-4.8),(U1-0.4,CV+4.8),[0.5],1.5,19.5,24.5,'arch')
    for vv in (CV-9.5,CV+9.5):
        W((CU+17.5,vv-3.0),(CU+17.5,vv+3.0),[0.5],1.7,4.2,11.5,'arch')
        W((CU+17.5,vv-3.0),(CU+17.5,vv+3.0),[0.5],1.7,13.5,20.5,'arch')
        W((CU+17.5,vv-3.0),(CU+17.5,vv+3.0),[0.5],1.7,11.7,13.4,'disc')
    # long side elevations: two levels tall arched + round windows, dense bays
    W((U0+3.2,V0+1.6),(CU+16.4,V0+1.6),[0.06,0.17,0.28,0.39,0.50,0.61,0.72,0.83,0.94],1.7,4.2,11.5,'arch')
    W((U0+3.2,V0+1.6),(CU+16.4,V0+1.6),[0.06,0.17,0.28,0.39,0.50,0.61,0.72,0.83,0.94],1.7,13.5,20.5,'arch')
    W((U0+3.2,V1-1.6),(CU+16.4,V1-1.6),[0.06,0.17,0.28,0.39,0.50,0.61,0.72,0.83,0.94],1.7,4.2,11.5,'arch')
    W((U0+3.2,V1-1.6),(CU+16.4,V1-1.6),[0.06,0.17,0.28,0.39,0.50,0.61,0.72,0.83,0.94],1.7,13.5,20.5,'arch')
    W((U0+2.0,V0+2.2),(U0+2.0,V1-2.2),[0.2,0.5,0.8],1.7,4.2,11.5,'arch')
    W((U0+2.0,V0+2.2),(U0+2.0,V1-2.2),[0.2,0.5,0.8],1.7,13.5,20.5,'arch')
    # buttress piers along sides
    for i in range(10):
        u=U0+2.8+i*4.05
        s.box(u-0.6,u+0.6,V0+0.9,V0+1.8,0,21.6,mat='wall')
        s.box(u-0.6,u+0.6,V1-1.8,V1-0.9,0,21.6,mat='wall')
    s.steps(((U1-0.3,CV-2.6),(U1-0.3,CV+2.6)),0.5,w=4.2,top=1.4,n=5)
    s.band(U0+2.0,CU+17.5,V0+1.6,V1-1.6,21.2,22.0,mat='trim',off=0.12)
    s.band(U0+2.0,CU+17.5,V0+1.6,V1-1.6,12.2,12.9,mat='trim',off=0.08)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Parapet 22 m (80 ft spec less basement below grade), tower vane 48 m scaled from 175 ft spec/photo ratio.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,wall_color_from_stage=3))
if __name__=="__main__":
    main()
