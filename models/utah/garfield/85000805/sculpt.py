#!/usr/bin/env python3
"""Boulder Elementary School (Off UT 51, Boulder).
Evidence: Boulder Elementary School (1935-36 PWA): one-story frame, hipped roof over rectangular plan, projecting gabled front porch with recessed entrance/flanking windows, long hipped rear extension, narrow 4-inch clapboards, plain cornice/frieze, cornice returns, pedimented doorway head, zig-zag belt course (Section 7; Photos pp.1-4 viewed).
MATCH: Nearest f51c4b68 403 m2 at 12.6 m (<=25 m convergence; trace includes rear extension/porch); named 'Boulder Elementary' 888 m2 at 258.8 m rejected as modern school. Identity held, anchor unverified.
Frame u at 24 deg from east (footprint long axis), v 90 deg CCW; anchor =
footprint ring vertex-mean, never the NRHP point. No procedural generator;
explicit dimensions from evidence above. Unseen elevations follow the
documented bay rhythm; facade orientation in local frame is approximate."""
import math, sys
from pathlib import Path
REF="85000805"; NAME='Boulder Elementary School'; GERS="f51c4b68-8fb0-4e1f-b7e6-11793db84b41"
ANG=24; EAVE=3.6; TOTAL=5.8
WALL=[0.85, 0.8, 0.7, 1]; ROOF=[0.4, 0.35, 0.3, 1]; ACCENT=[0.45, 0.38, 0.3, 1]; TEXTURE="clapboard"
ANCHOR=(-111.42370340833332, 37.90888983333333)
FOOTPRINTS=[
 {'gersId': 'f51c4b68-8fb0-4e1f-b7e6-11793db84b41', 'version': 3, 'outline': [[-111.4235527, 37.9089787], [-111.4236687, 37.9089803], [-111.4236698, 37.9089313], [-111.4237277, 37.908932], [-111.4237274, 37.9089478], [-111.4238672, 37.9089497], [-111.4238699, 37.9088278], [-111.4237369, 37.908826], [-111.4237366, 37.9088413], [-111.4236635, 37.9088403], [-111.4236641, 37.9088121], [-111.4235564, 37.9088107], [-111.4235527, 37.9089787]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d0000007ba8c87c1bdb5bc05ba1fe6959f44240afb552631ddb5bc0a99a6a7759f4424062d3ef671ddb5bc0c7e75fdc57f44240327ac95a1edb5bc0d9243fe257f44240d35a87591edb5bc0b562c96658f442403776e4a320db5bc0c19ab97658f44240909037af20db5bc00a59277854f44240f0e65f811edb5bc093e00d6954f4424091c71d801edb5bc0876066e954f442409240834d1ddb5bc0b7e402e154f44240507f07501ddb5bc0c3da73f453f44240bc804d8c1bdb5bc09f60b5e853f442407ba8c87c1bdb5bc05ba1fe6959f44240",-111.42370340833332,37.90888983333333)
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

    # subdivide 403 m2 trace: school block front + long rear extension
    a,b=CU-Wd*0.30,CU+Wd*0.30
    c0,d0=CV-Dp*0.34,CV+Dp*0.02
    s.box(a-0.15,b+0.15,c0-0.15,d0+0.15,0,0.4,mat='trim')
    s.walls(a,b,c0,d0,0.4,EAVE)
    s.roof_hip(a,b,c0,d0,EAVE,TOTAL,2.6,over=0.55)
    ea,eb,ed=CU-Wd*0.13,CU+Wd*0.13,CV+Dp*0.40
    s.box(ea-0.15,eb+0.15,d0,ed+0.15,0,0.4,mat='trim')
    s.walls(ea,eb,d0,ed,0.4,EAVE-0.4)
    s.roof_hip(ea,eb,d0,ed,EAVE-0.4,TOTAL-0.9,2.0,over=0.45)
    W(((ea,ed),(eb,ed)),[0.3,0.7],0.95,1.1,2.6,'rect')
    W(((eb,d0),(eb,ed)),[0.3,0.65],0.95,1.1,2.6,'rect')
    W(((ea,d0),(ea,ed)),[0.3,0.65],0.95,1.1,2.6,'rect')
    # tall classroom windows, regular, flanking porch
    W(((a,c0),(b,c0)),[0.1,0.24,0.76,0.9],1.1,1.0,2.9,'rect')
    for seg in (((b,c0),(b,d0)),((a,c0),(a,d0))):
        W(seg,[0.28,0.55,0.82],1.1,1.0,2.9,'rect')
    # projecting gabled front porch, recessed entry, flanking windows
    pa,pb=CU-1.9,CU+1.9
    s.walls(pa,pb,c0-2.0,c0,0.4,3.1,sides='EW')
    s.roof_gable(pa,pb,c0-2.0,c0+0.4,3.1,4.35,axis='v',over=0.35)
    for pu in (pa+0.15,pb-0.15): s.column(pu,c0-1.85,0.4,3.1,0.12)
    s.box(pa,pb,c0-2.0,c0,0.2,0.4,mat='trim')
    W(((a,c0),(b,c0)),[0.5],1.4,0.4,2.7,'door')
    W(((a,c0),(b,c0)),[0.4,0.6],0.8,1.1,2.7,'rect')
    s.steps(((pa,c0-2.0),(pb,c0-2.0)),0.5,w=2.2,top=0.4,n=3)
    tri((CU-1.0,c0-0.06,2.85),(CU+1.0,c0-0.06,2.85),(CU,c0-0.06,3.35),mat='trim')  # pedimented door head
    for pu in (a+0.3,b-0.3):  # cornice returns
        s.box(pu-0.5,pu+0.5,c0-0.15,c0+0.3,EAVE-0.32,EAVE-0.08,mat='trim')
    s.band(a,b,c0,d0,EAVE-0.32,EAVE-0.08,mat='trim',off=0.07)
    for i in range(18):  # zig-zag belt course along front
        u=a+(b-a)*(i+0.5)/18; hh=0.78 if i%2 else 0.95
        s.box(u-0.22,u+0.22,c0-0.1,c0,hh,hh+0.16,mat='accent')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.6 m, total 5.8 m from Section 7/photo proportion and footprint scale; Overture height 3.021667957305908 noted, not adopted where it conflicts with documented stories.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
