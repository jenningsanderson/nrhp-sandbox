#!/usr/bin/env python3
"""Melson-Oldham Cabin (84003057), SE of Red River, Red River.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF. Melson-Oldham Cabin: one-story square single log pen c.17x19ft, square-hewn beams half-dovetail notched, gabled plank roof tar paper, centered vertical board-and-batten east door, small square 4-light fixed window south of door, double-hung window in north gable, plank/log-slab shed room at rear, 1952 vertical log-slab extension to south gable, porch overhang north end. Photo viewed: half-dovetail notching NE corner (exterior photo pages slow to render; form from Section 7).
MATCH: Top candidate score33.1 dist6.9m area118.2m2 (nearest <=25m) - pen 5.2x5.8m + shed/extension consistent with footprint; margin 23 over next.
Anchor = footprint ring vertex-mean, never NRHP point. Frame: u 15.53m at 228.7deg, v 12.41m, front facade at +v.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="84003057"; NAME='Melson-Oldham Cabin'; GERS="bcd418ee-b320-4ab3-a041-5e10cbde27a8"
ANG=228.75; EAVE=2.7; TOTAL=4.8; W=15.53; D=12.41; CU=-0.47; CV=1.03
U0=CU-W/2; U1=CU+W/2; V0=CV-D/2; V1=CV+D/2
WALL=[0.48, 0.35, 0.23, 1]; ROOF=[0.37, 0.33, 0.29, 1]; ACCENT=[0.22, 0.16, 0.11, 1]; TEXTURE="clapboard"
ANCHOR=(-105.38741347, 36.68861165)
FOOTPRINTS=[
 {'gersId': 'bcd418ee-b320-4ab3-a041-5e10cbde27a8', 'version': 4, 'outline': [[-105.3873135, 36.6886045], [-105.3873764, 36.6886845], [-105.3874542, 36.6886452], [-105.3874258, 36.688609], [-105.3874727, 36.6885853], [-105.3874382, 36.6885414], [-105.3873135, 36.6886045]]},
]
PTS_UV=[(-5.29,7.23), (-8.24,-2.82), (-0.39,-5.18), (0.95,-0.63), (5.68,-2.05), (7.29,3.46)]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000700000028f38fbec9585ac070b0373124584240804f62c6ca585ac08d614ed026584240a96cb30ccc585ac01146a286255842401b289595cb585ac09a5df75624584240f1a54b5acc585ac0d000289023584240278e97c9cb585ac09578e51f2258424028f38fbec9585ac070b0373124584240",ANCHOR[0],ANCHOR[1])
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
    # Stage 6: regression fixed -- 1952 extension moved to south gable
    # and shed to rear, so centered east door/4-light face is exposed.
    s.box(-6.5,-1,-2,3.8,0,EAVE,mat='wall')         # square single pen c.17x19ft
    s.roof_gable(-6.5,-1,-2,3.8,EAVE,TOTAL,axis='v',over=0.35)
    logcourses(-6.5,-1,-2,3.8,EAVE)
    s.box(-8.2,-6.6,-1,3,0,1.95,mat='wall')         # rear shed room, demoted
    s.roof_shed_v(-8.2,-6.6,-1,3,1.75,2.25)
    s.box(-6,-1.5,-5.2,-2.3,0,2.25,mat='wall')      # 1952 extension, south gable
    s.roof_gable(-6,-1.5,-5.2,-2.3,2.25,3.55,axis='v',over=0.3)
    logcourses(-6,-1.5,-5.2,-2.3,2.25)
    idoor_u(1.35,-1.0,1.1,2.35)                     # centered east door, exposed
    iwin_u(-0.75,-1.0,0.7,1.2,2.0)                  # small square 4-light window
    iwin(-3.75,3.8,0.85,3.1,4.0)                    # north gable window
    iwin_u(1.0,-6.5,0.8,1.1,2.15)
    s.box(-6.5,-1,3.8,5.1,2.5,2.67,mat='roof')      # porch overhang, north end
    for u in (-6.2,-3.75,-1.3): s.column(u,4.9,0,2.5,0.11)
    s.chimney(-3.75,0.9,3.9,5.55,0.65,mat='accent')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 2.7m/total 4.8m from nomination form + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=6,wall_color_from_stage=6))
if __name__=="__main__":
    main()
