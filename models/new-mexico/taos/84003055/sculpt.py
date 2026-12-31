#!/usr/bin/env python3
"""Mallette, Orin, Cabin (84003055), W of Red River, Red River.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF. Orin Mallette Cabin: log cabin, west pen with log-slab sided additions (saddle-notched logs in photos), building measures 85ft9 x 35ft6 at greatest length/width; digitized Text PDF contains only Item 8/10 continuation (description page not in file), so form from photos + dimensions: horizontal log walls, gabled roof, small multi-light windows. Photos viewed: interior south wall of west pen, NE corner saddle notching.
MATCH: Top candidate score90.0 point-in-footprint area216.9m2 bbox c.24x15m vs documented 26.1x10.8m - convergent, additions merged.
Anchor = footprint ring vertex-mean, never NRHP point. Frame: u 23.24m at 22.8deg, v 13.42m, front facade at +v.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="84003055"; NAME='Mallette, Orin, Cabin'; GERS="8f0d3440-5dbc-4855-b005-753ac1f53646"
ANG=22.85; EAVE=2.9; TOTAL=4.6; W=23.24; D=13.42; CU=-0.80; CV=-2.10
U0=CU-W/2; U1=CU+W/2; V0=CV-D/2; V1=CV+D/2
WALL=[0.48, 0.35, 0.23, 1]; ROOF=[0.38, 0.34, 0.3, 1]; ACCENT=[0.22, 0.16, 0.11, 1]; TEXTURE="clapboard"
ANCHOR=(-105.42663042, 36.70792001)
FOOTPRINTS=[
 {'gersId': '8f0d3440-5dbc-4855-b005-753ac1f53646', 'version': 2, 'outline': [[-105.42668, 36.7079341], [-105.426767, 36.7079161], [-105.426747, 36.7078539], [-105.4266642, 36.7078711], [-105.4266562, 36.7078463], [-105.4264948, 36.7078797], [-105.4265221, 36.7079645], [-105.4265561, 36.7079575], [-105.4265634, 36.7079803], [-105.4266225, 36.707968], [-105.4266138, 36.7079409], [-105.4266779, 36.7079277], [-105.42668, 36.7079341]]},
]
PTS_UV=[(-3.47,3.15), (-11.40,4.33), (-12.43,-2.69), (-4.88,-3.81), (-5.28,-6.62), (9.42,-8.81), (10.82,0.78), (7.72,1.24), (8.10,3.82), (2.71,4.61), (2.26,1.55), (-3.58,2.43)]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d000000de76a1b94e5b5ac0929ca7959d5a4240c5008926505b5ac0ebe7a8fe9c5a4240a22aa6d24f5b5ac04c6ce3f49a5a4240f0575c774e5b5ac04b242c859b5a4240ae68ce554e5b5ac01c8c22b59a5a4240807ad8b04b5b5ac04b8050cd9b5a42405ca159234c5b5ac0501dab949e5a424032daf4b14c5b5ac09dbaf2599e5a4240eb2a93d04c5b5ac02c5b35199f5a4240374f75c84d5b5ac0a94e07b29e5a42406dc1f7a34d5b5ac01a80b2ce9d5a4240439bd2b04e5b5ac05cb7f75f9d5a4240de76a1b94e5b5ac0929ca7959d5a4240",ANCHOR[0],ANCHOR[1])
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    E=lambda i:(PTS_UV[i],PTS_UV[(i+1)%len(PTS_UV)])
    def wing(u0,u1,v0,v1,h,mat='wall',par=0.34):
        # solid wing + inset flat roof + parapet strips (not a roof slab)
        s.box(u0,u1,v0,v1,0,h,mat=mat)
        s.box(u0+0.18,u1-0.18,v0+0.18,v1-0.18,h,h+0.14,mat='roof')
        if par:
            s.box(u0,u1,v1-0.2,v1,h,h+par,mat=mat); s.box(u0,u1,v0,v0+0.2,h,h+par,mat=mat)
            s.box(u0,u0+0.2,v0,v1,h,h+par,mat=mat); s.box(u1-0.2,u1,v0,v1,h,h+par,mat=mat)
    def upper(u0,u1,v0,v1,h0,h1,mat='wall',par=0.3):
        s.box(u0,u1,v0,v1,h0,h1,mat=mat)
        s.box(u0+0.18,u1-0.18,v0+0.18,v1-0.18,h1,h1+0.14,mat='roof')
        if par:
            s.box(u0,u1,v1-0.2,v1,h1,h1+par,mat=mat); s.box(u0,u1,v0,v0+0.2,h1,h1+par,mat=mat)
            s.box(u0,u0+0.2,v0,v1,h1,h1+par,mat=mat); s.box(u1-0.2,u1,v0,v1,h1,h1+par,mat=mat)
    def portal(u0,u1,vface,vout,h=2.7):
        s.box(u0,u1,min(vface,vout),max(vface,vout),h,h+0.16,mat='roof')
        s.box(u0,u1,vout-0.14,vout+0.14,h-0.28,h,mat='accent')  # beam
        n=max(2,int((u1-u0)/2.6))
        for i in range(n+1): s.column(u0+(u1-u0)*i/n,vout,0,h-0.2,0.16)
    def portal_u(v0,v1,uface,uout,h=2.7):
        s.box(min(uface,uout),max(uface,uout),v0,v1,h,h+0.16,mat='roof')
        s.box(uout-0.14,uout+0.14,v0,v1,h-0.28,h,mat='accent')
        n=max(2,int((v1-v0)/2.6))
        for i in range(n+1): s.column(uout,v0+(v1-v0)*i/n,0,h-0.2,0.16)
    def segportal(i,off,h=2.65):
        a,b=E(i); dx,dy=b[0]-a[0],b[1]-a[1]; L=(dx*dx+dy*dy)**0.5
        nx,ny=dy/L,-dx/L
        mx,my=(a[0]+b[0])/2,(a[1]+b[1])/2
        if (mx-CU)*nx+(my-CV)*ny<0: nx,ny=-nx,-ny
        n=max(3,int(L/2.6))
        for k in range(n+1):
            t=0.05+0.9*k/n; s.column(a[0]+dx*t+nx*off,a[1]+dy*t+ny*off,0,h-0.2,0.16)
        for k in range(n*2):
            t=0.05+0.9*(k+0.5)/(n*2); cx,cy=a[0]+dx*t+nx*off/2,a[1]+dy*t+ny*off/2
            s.box(cx-0.9,cx+0.9,cy-0.9,cy+0.9,h,h+0.15,mat='roof')
    def iwin(u,vface,w=1.0,h0=1.0,h1=2.6):
        # proud framed opening centred on the actual wing wall plane
        s.box(u-w/2-0.13,u+w/2+0.13,vface-0.06,vface+0.06,h0-0.1,h1+0.1,mat='trim')
        s.box(u-w/2,u+w/2,vface-0.09,vface+0.09,h0,h1,mat='accent')
        s.box(u-0.04,u+0.04,vface-0.11,vface+0.11,h0,h1,mat='trim')
        s.box(u-w/2,u+w/2,vface-0.11,vface+0.11,(h0+h1)/2-0.04,(h0+h1)/2+0.04,mat='trim')
    def idoor(u,vface,w=1.1,h=2.45):
        s.box(u-w/2-0.13,u+w/2+0.13,vface-0.06,vface+0.06,0,h+0.12,mat='trim')
        s.box(u-w/2,u+w/2,vface-0.09,vface+0.09,0.04,h,mat='accent')
        s.box(u-w*0.32,u+w*0.32,vface-0.11,vface+0.11,h-0.95,h-0.22,mat='trim')
    def iwin_u(v,uface,w=1.0,h0=1.0,h1=2.6):
        s.box(uface-0.06,uface+0.06,v-w/2-0.13,v+w/2+0.13,h0-0.1,h1+0.1,mat='trim')
        s.box(uface-0.09,uface+0.09,v-w/2,v+w/2,h0,h1,mat='accent')
        s.box(uface-0.11,uface+0.11,v-0.04,v+0.04,h0,h1,mat='trim')
        s.box(uface-0.11,uface+0.11,v-w/2,v+w/2,(h0+h1)/2-0.04,(h0+h1)/2+0.04,mat='trim')
    def idoor_u(v,uface,w=1.1,h=2.45):
        s.box(uface-0.06,uface+0.06,v-w/2-0.13,v+w/2+0.13,0,h+0.12,mat='trim')
        s.box(uface-0.09,uface+0.09,v-w/2,v+w/2,0.04,h,mat='accent')
        s.box(uface-0.11,uface+0.11,v-w*0.32,v+w*0.32,h-0.95,h-0.22,mat='trim')
    def logcourses(u0,u1,v0,v1,h):
        z=0.34
        while z<h-0.08:
            s.box(u0-0.05,u1+0.05,v1-0.02,v1+0.06,z,z+0.09,mat='trim')
            s.box(u0-0.05,u1+0.05,v0-0.06,v0+0.02,z,z+0.09,mat='trim')
            s.box(u0-0.06,u0+0.02,v0-0.05,v1+0.05,z,z+0.09,mat='trim')
            s.box(u1-0.02,u1+0.06,v0-0.05,v1+0.05,z,z+0.09,mat='trim')
            z+=0.36
    # Stage 6: west pen dominant, additions split/demoted, multi-light
    # windows enlarged proud on log walls, chinking courses bolder.
    s.box(-11.5,0,-3.5,4.3,0,EAVE,mat='wall')       # west log pen
    s.roof_gable(-11.5,0,-3.5,4.3,EAVE,TOTAL,axis='u',over=0.35)
    logcourses(-11.5,0,-3.5,4.3,EAVE)
    s.box(0.4,5.4,-7.6,0.6,0,2.15,mat='wall')       # log-slab addition W, demoted
    s.roof_gable(0.4,5.4,-7.6,0.6,2.15,3.35,axis='u',over=0.3)
    logcourses(0.4,5.4,-7.6,0.6,2.15)
    s.box(5.8,10,-7.2,0.2,0,1.95,mat='wall')        # log-slab addition E, demoted
    s.roof_gable(5.8,10,-7.2,0.2,1.95,3.05,axis='u',over=0.3)
    logcourses(5.8,10,-7.2,0.2,1.95)
    for u in (-9.5,-5.8,-2.2): iwin(u,4.3,0.95,1.05,2.3)  # multi-light windows
    idoor(-7.6,4.3,1.05,2.3)
    for u in (2.2,4.4): iwin(u,0.6,0.85,0.95,2.0)
    iwin(7.9,0.2,0.85,0.9,1.85); iwin_u(0.4,-11.5,0.95,1.05,2.3)
    for u in (-9,-4): iwin(u,-3.5,0.9,1.05,2.25)
    s.chimney(-1.6,0.4,3.1,5.55,0.85,mat='accent')  # kiln-brick chimney
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 2.9m/total 4.6m from nomination form + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=6,wall_color_from_stage=6))
if __name__=="__main__":
    main()
