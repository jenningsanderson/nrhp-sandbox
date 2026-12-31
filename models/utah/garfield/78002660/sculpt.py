#!/usr/bin/env python3
"""Bryce Canyon Airport (SE of Panguitch off UT 12, Panguitch).
Evidence: Bryce Canyon Airport Hangar (1936-37 WPA): sawed-log barn-shaped hangar, main portion approx. 65x45 ft excluding sheds, south shed offices/waiting room, north shed overhang, gabled corrugated-tin roof, half-timbered front gable, continuous rows of 6-pane double-sash windows, large sliding front doors with multi-pane tops, white-painted wood (Section 7; Photos pp.1-4 viewed, front elevation p.2).
MATCH: Nearest 97bdf819 778 m2 at 32.8 m rejected as full plan (trace = hangar+sheds+apron extent, far larger than documented 65x45 ft main + sheds); documented plan centred in trace, identity held, anchor unverified. Next candidates 336/119 m2 are adjacent airport buildings.
Frame u at 39 deg from east (footprint long axis), v 90 deg CCW; anchor =
footprint ring vertex-mean, never the NRHP point. No procedural generator;
explicit dimensions from evidence above. Unseen elevations follow the
documented bay rhythm; facade orientation in local frame is approximate."""
import math, sys
from pathlib import Path
REF="78002660"; NAME='Bryce Canyon Airport'; GERS="97bdf819-87f2-4bd3-9470-115d9cfaaa6d"
ANG=39; EAVE=5.4; TOTAL=9.2
WALL=[0.92, 0.9, 0.84, 1]; ROOF=[0.62, 0.62, 0.6, 1]; ACCENT=[0.35, 0.28, 0.2, 1]; TEXTURE="clapboard"
ANCHOR=(-112.15529394, 37.70127782)
FOOTPRINTS=[
 {'gersId': '97bdf819-87f2-4bd3-9470-115d9cfaaa6d', 'version': 1, 'outline': [[-112.1555206, 37.7012726], [-112.1553602, 37.7011291], [-112.1553328, 37.7011481], [-112.1550478, 37.7013479], [-112.1552083, 37.7014914], [-112.1555206, 37.7012726]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000006000000adb6ac0cf4095cc05b4af14cc3d942406786e86bf1095cc010632d99bed94240c0fffbf8f0095cc086938f38bfd9424046949b4dec095cc024cf9ac4c5d942405624cbeeee095cc06fb65e78cad94240adb6ac0cf4095cc05b4af14cc3d94240",-112.15529394,37.70127782)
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

    # documented 65x45 ft (19.8x13.7 m) main hangar centred in oversized trace
    a,b,c0,d0=CU-9.9,CU+9.9,CV-6.85,CV+6.85
    s.box(a-0.15,b+0.15,c0-0.15,d0+0.15,0,0.4,mat='trim')
    s.walls(a,b,c0,d0,0.4,EAVE)
    s.roof_gable(a,b,c0,d0,EAVE,TOTAL,axis='u',over=0.45)  # corrugated gable roof
    # south shed (offices/waiting) + north shed overhang
    s.walls(a+1,b-3,c0-2.6,c0,0.4,3.0,sides='SEW')
    s.roof_shed_v(a+1,b-3,c0-2.6,c0,2.7,3.4,over=0.3)
    W(((a+1,c0-2.6),(b-3,c0-2.6)),[0.2,0.5,0.8],0.95,1.1,2.4,'rect')
    s.roof_shed_v(a+2,b-2,d0,d0+2.4,3.4,2.8,over=0.3)
    for t in (0.1,0.5,0.9): s.column(a+2+(b-a-4)*t,d0+2.2,0,2.8,0.1)
    # continuous rows of 6-pane windows both long sides, regular spacing
    ts=[0.06+0.098*i for i in range(10)]
    W(((a,c0),(b,c0)),ts,1.35,3.7,4.9,'rect')
    W(((a,d0),(b,d0)),ts,1.35,3.7,4.9,'rect')
    W(((a,c0),(a,d0)),[0.3,0.7],1.1,1.6,3.0,'rect')
    # large sliding front doors with multi-pane tops on front gable end
    W(((b,c0),(b,d0)),[0.27,0.73],3.4,0.2,4.7,'door')
    W(((b,c0),(b,d0)),[0.27,0.73],3.0,3.7,4.6,'rect')
    s.seg((b,c0+0.4),(b,d0-0.4),4.85,5.0,mat='accent',off=0.1)  # sliding-door rail
    # half-timbered front gable: horizontal + vertical trim over gable triangle
    s.seg((b,c0+1.2),(b,d0-1.2),6.4,6.58,mat='accent',off=0.08)
    s.seg((b,c0+3.2),(b,d0-3.2),7.8,7.98,mat='accent',off=0.08)
    for vv in (CV-3.4,CV,CV+3.4):
        s.box(b-0.05,b+0.12,vv-0.09,vv+0.09,EAVE,8.2-abs(vv-CV)*0.45,mat='accent')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.4 m, total 9.2 m from Section 7/photo proportion and footprint scale; Overture height None noted, not adopted where it conflicts with documented stories.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
