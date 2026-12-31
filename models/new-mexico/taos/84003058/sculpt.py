#!/usr/bin/env python3
"""Pierce-Fuller House (84003058), High St., Red River.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF. Pierce-Fuller House: 1.5-story squared-log house half-notched/chinked concrete, square plan c.32x32ft four 16ft rooms, gabled metal terne roof pitch extending unbroken over facade porch wrapping SE corner, two central facade entrances, log-slab gables, large clapboard rear dormer c.1950, 1939 shed additions SW, exterior rock chimney south gable, brick walkway. Photo viewed: front looking NW, porch + chimney.
MATCH: Top candidate score90.0 point-in-footprint area197.4m2 vs 95m2 house - porch/additions/garage merged into footprint; identity by point.
Anchor = footprint ring vertex-mean, never NRHP point. Frame: u 19.51m at -25.5deg, v 14.63m, front facade at +v.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="84003058"; NAME='Pierce-Fuller House'; GERS="a7a8034c-3533-4683-8064-c96a3d189578"
ANG=-25.55; EAVE=3.1; TOTAL=6.2; W=19.51; D=14.63; CU=2.50; CV=-0.86
U0=CU-W/2; U1=CU+W/2; V0=CV-D/2; V1=CV+D/2
WALL=[0.49, 0.36, 0.24, 1]; ROOF=[0.44, 0.46, 0.48, 1]; ACCENT=[0.22, 0.16, 0.11, 1]; TEXTURE="clapboard"
ANCHOR=(-105.41077714, 36.71173434)
FOOTPRINTS=[
 {'gersId': 'a7a8034c-3533-4683-8064-c96a3d189578', 'version': 2, 'outline': [[-105.4108754, 36.7117205], [-105.4107155, 36.7116286], [-105.4106329, 36.7117208], [-105.4107528, 36.7117897], [-105.4107828, 36.7117561], [-105.4107961, 36.7117637], [-105.4108174, 36.7117399], [-105.4108442, 36.7117554], [-105.4108754, 36.7117205]]},
]
PTS_UV=[(-7.25,-5.16), (10.00,-8.17), (12.26,4.20), (-0.68,6.46), (-1.49,1.95), (-2.93,2.20), (-3.51,-0.99), (-6.40,-0.48)]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000c76e55c84b5a5ac046b247a8195b4240751daa29495a5ac0faf25da5165b4240580a37cf475a5ac005f1cbaa195b424063af1cc6495a5ac09890c5ec1b5b424099f0f0434a5a5ac0401dead21a5b4240c2b4b97b4a5a5ac06ffdaa121b5b42402d6810d54a5a5ac010e1044b1a5b424015b078454b5a5ac02ee00acd1a5b4240c76e55c84b5a5ac046b247a8195b4240",ANCHOR[0],ANCHOR[1])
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
    # Stage 6: square house dominant, additions split/demoted, wrap
    # porch columns/entrances enlarged on actual faces.
    s.box(-6,3.8,-5,4.8,0,EAVE,mat='wall')          # square c.32ft log house
    s.roof_gable(-6,3.8,-5,4.8,EAVE,TOTAL,axis='u',over=0.4)  # metal roof
    logcourses(-6,3.8,-5,4.8,EAVE)
    s.box(4.2,8.2,-6.8,2.6,0,2.3,mat='wall')        # shed addition W, demoted
    s.roof_gable(4.2,8.2,-6.8,2.6,2.3,3.55,axis='u',over=0.3)
    logcourses(4.2,8.2,-6.8,2.6,2.3)
    s.box(8.6,11.5,-6.2,2.2,0,2.05,mat='wall')      # shed addition E, demoted
    s.roof_gable(8.6,11.5,-6.2,2.2,2.05,3.15,axis='u',over=0.3)
    s.box(-6,6.3,4.8,6.8,2.5,2.7,mat='roof')        # porch roof under main pitch
    s.box(3.8,6.3,-5,4.8,2.5,2.7,mat='roof')        # SE wrap porch
    for u in (-5.5,-2.5,0.5,3.5,6.0): s.column(u,6.55,0,2.5,0.14)
    for v in (-4,-1,2): s.column(6.05,v,0,2.5,0.14)
    for u in (-2.2,0.6): idoor(u,4.8,1.15,2.5)      # two central entrances
    for u in (-4.8,2.8): iwin(u,4.8,1.0,1.0,2.55)
    iwin_u(0,3.8,0.95,1.05,2.45)
    s.box(-7.25,-6.0,-0.75,1.05,0,3.4,mat='accent') # exterior rock chimney, stepped
    s.box(-7.05,-6.0,-0.55,0.85,3.4,6.65,mat='accent')
    s.dormer(-1,-3.6,'S',3.7,w=2.7,h=1.55,depth=1.6)  # rear clapboard dormer
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.1m/total 6.2m from nomination form + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=6,wall_color_from_stage=6))
if __name__=="__main__":
    main()
