#!/usr/bin/env python3
"""Panguith Social Hall (50 E. Center St., Panguitch).
Evidence: Panguitch Social Hall (c.1908, remodelled c.1920 after fire), 50 E Center St: two-story vernacular brick, Prairie School stuccoed facade, arched Romanesque side windows, long rectangular plan, central recessed main entrance, 20-ft front extension c.1920, stage north end, SOCIAL HALL sign panel (lettering not modelled), Carnegie Library next door east (Section 7; Photos pp.1-2 viewed, south facade + north/east elevations).
MATCH: REASSIGNED: nearest a87d8d99 (238 m2 thin 6.9x36.8 m strip at NRHP point) rejected — not the two-story hall; named 'Panguitch Social Hall' 05d03d75 (723 m2, name-sim 0.98, 139 m from point) chosen by name + address order (50 E west of library 75 E) + Section 7 'library next door to the east' convergence. Identity held for point offset, anchor unverified.
Frame u at 85 deg from east (footprint long axis), v 90 deg CCW; anchor =
footprint ring vertex-mean, never the NRHP point. No procedural generator;
explicit dimensions from evidence above. Unseen elevations follow the
documented bay rhythm; facade orientation in local frame is approximate."""
import math, sys
from pathlib import Path
REF="98001376"; NAME='Panguith Social Hall'; GERS="05d03d75-1b47-4995-a557-332df28a189a"
ANG=85; EAVE=7.2; TOTAL=9.4
WALL=[0.78, 0.7, 0.6, 1]; ROOF=[0.4, 0.34, 0.3, 1]; ACCENT=[0.55, 0.32, 0.24, 1]; TEXTURE="stucco"
ANCHOR=(-112.434772675, 37.823151100000004)
FOOTPRINTS=[
 {'gersId': '05d03d75-1b47-4995-a557-332df28a189a', 'version': 3, 'outline': [[-112.4346591, 37.8232854], [-112.4348725, 37.823282], [-112.434871, 37.823221], [-112.4348775, 37.8232209], [-112.4348692, 37.8228941], [-112.4346837, 37.8228971], [-112.4346914, 37.8232039], [-112.434657, 37.8232044], [-112.4346591, 37.8232854]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000090000002ada6674d11b5cc01c237e6a61e94240815b77f3d41b5cc057b1f84d61e94240a5be2cedd41b5cc0b130444e5fe942400a117008d51b5cc01d716d4d5fe942406902a0e5d41b5cc022c9079854e94240ace694dbd11b5cc0933c32b154e942408fb6e0fbd11b5cc04738d2be5ee942408ffe976bd11b5cc02ff603c35ee942402ada6674d11b5cc01c237e6a61e94240",-112.434772675,37.823151100000004)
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

    # subdivide 723 m2 trace to hall only: long two-story plan centred in trace
    a,b=CU-Wd*0.33,CU+Wd*0.33
    c0,d0=CV-6.4,CV+6.4
    s.box(a-0.15,b+0.15,c0-0.15,d0+0.15,0,0.4,mat='trim')
    s.walls(a,b,c0,d0,0.4,EAVE)
    s.roof_gable(a,b,c0,d0,EAVE,TOTAL,axis='u',over=0.45)
    # arched Romanesque side windows full size, regular 6 bays x 2 floors
    ts=[0.1+0.16*i for i in range(6)]
    for vv in (c0,d0):
        W(((a,vv),(b,vv)),ts,1.25,0.95,3.3,'arch')
        W(((a,vv),(b,vv)),ts,1.25,4.3,6.65,'arch')
    W(((b,c0),(b,d0)),[0.3,0.7],1.1,0.95,3.3,'arch')
    W(((b,c0),(b,d0)),[0.3,0.7],1.1,4.3,6.65,'arch')
    # 20-ft (6.1 m) stuccoed front extension, recessed central entry, sign panel
    ea=a-6.1
    s.walls(ea,a,CV-5.2,CV+5.2,0.4,6.7,sides='NSW')
    s.box(ea-0.2,a+0.2,CV-5.4,CV+5.4,6.7,7.0,mat='roof')
    W(((ea,CV-5.2),(ea,CV+5.2)),[0.5],1.7,0.4,3.1,'door')
    W(((ea,CV-5.2),(ea,CV+5.2)),[0.2,0.8],1.9,1.0,3.3,'rect')  # picture windows
    W(((ea,CV-5.2),(ea,CV+5.2)),[0.24,0.5,0.76],1.1,4.3,6.2,'arch')
    s.box(ea-0.28,ea,CV-2.6,CV+2.6,5.55,6.55,mat='trim')  # SOCIAL HALL sign panel, no lettering
    s.box(ea-0.5,ea,CV-1.5,CV+1.5,3.25,3.45,mat='trim')  # entry canopy slab
    s.steps(((ea,CV-5.2),(ea,CV+5.2)),0.5,w=2.6,top=0.4,n=3)
    s.band(a,b,c0,d0,EAVE-0.35,EAVE-0.05,mat='trim',off=0.07)
    s.band(ea,a,CV-5.2,CV+5.2,3.55,3.8,mat='trim',off=0.07)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.2 m, total 9.4 m from Section 7/photo proportion and footprint scale; Overture height 7.196551322937012 noted, not adopted where it conflicts with documented stories.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
