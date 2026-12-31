#!/usr/bin/env python3
"""Chapel of Santa Cruz (75001174), S side of Plaza off U.S. 285, Ojo Caliente.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF. Chapel of Santa Cruz, Ojo Caliente (licensed 1811): adobe colonial chapel-fortress, facade with great sloping buttress right of door, corner protuberances hinting side towers, centre carried into low gable with square bell turret + wooden cross, later tin gable roof and cut windows, reduced to barn use. Photos viewed: facade with bell turret/cross and side elevation under tin roof.
MATCH: Top candidate score29.9 dist10.1m area388.2m2 (nearest <=25m, S side of plaza address) - provisional: footprint bbox c.27x41m is oversize/merged for a chapel and may include adjoining barn/plaza structures; no named church footprint nearby. Identity by proximity only.
Anchor = footprint ring vertex-mean, never NRHP point. Frame: u 18.44m at 339.5deg, v 40.07m, front facade at +v.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="75001174"; NAME='Chapel of Santa Cruz'; GERS="53bd32d5-ee76-4b58-adb7-40161a7ea761"
ANG=339.50; EAVE=5.2; TOTAL=8.6; W=18.44; D=40.07; CU=2.16; CV=-3.94
U0=CU-W/2; U1=CU+W/2; V0=CV-D/2; V1=CV+D/2
WALL=[0.74, 0.62, 0.48, 1]; ROOF=[0.62, 0.63, 0.62, 1]; ACCENT=[0.22, 0.16, 0.11, 1]; TEXTURE="stucco"
ANCHOR=(-106.0465601, 36.30311423)
FOOTPRINTS=[
 {'gersId': '53bd32d5-ee76-4b58-adb7-40161a7ea761', 'version': 4, 'outline': [[-106.0465573, 36.3032688], [-106.0465963, 36.303218], [-106.0465109, 36.3031755], [-106.0466926, 36.3029384], [-106.0466121, 36.3028984], [-106.0463914, 36.3031863], [-106.0465573, 36.3032688]]},
]
PTS_UV=[(-5.75,16.09), (-7.06,9.61), (1.76,7.89), (-4.33,-22.37), (3.99,-23.98), (11.39,12.76)]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000f73878cbfa825ac0d6f21483d126424056270c6ffb825ac07ec7f0d8cf264240159ada08fa825ac067b96c74ce264240c67df502fd825ac0ee597cafc6264240444651b1fb825ac05f01f15fc52642403474a213f8825ac0318c05cfce264240f73878cbfa825ac0d6f21483d1264240",ANCHOR[0],ANCHOR[1])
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
    # Stage 6: chapel dominant, merged addition demoted low/set back.
    s.prism(PTS_UV,0,0.7,mat='wall',cap=None)    # merged outline, demoted
    s.box(-4.5,4.5,3,14.5,0,EAVE,mat='wall')     # compact chapel nave
    s.roof_gable(-4.5,4.5,3,14.5,EAVE,7.7,axis='v',over=0.35)  # tin gable
    wing(-0.5,6.5,-19,2.6,2.15,par=0.15)         # south addition, demoted
    s.roof_shed_v(-0.5,6.5,-19,2.6,2.3,3.0)
    for u in (-4.5,4.5):                          # corner protuberances, tapered
        s.cyl(u,14.3,1.15,0,3.2,mat='wall',seg=12)
        s.cyl(u,14.3,0.85,3.2,6.0,mat='wall',seg=12)
    for k in range(4):  # sloping facade buttress, stepped
        s.box(2.0,4.5,14.4,16.1-0.42*k,0,1.7+1.2*k,mat='wall')
    s.win(((-4.5,14.5),(4.5,14.5)),0.4,1.6,0.05,3.2,'arch')  # facade door
    for v in (5.5,9,12):
        iwin_u(v,-4.5,0.9,2.3,4.1); iwin_u(v,4.5,0.9,2.3,4.1)  # cut windows
    s.box(-1.1,1.1,13.3,15.1,6.5,8.35,mat='wall')  # square bell turret
    s.win(((-1.1,15.1),(1.1,15.1)),0.5,1.05,6.95,8.05,'arch')
    s.pyramid(0,14.2,1.5,1.5,8.35,9.25,mat='roof')
    s.box(-0.07,0.07,14.12,14.28,9.25,10.25,mat='accent')
    s.box(-0.42,0.42,14.12,14.28,9.78,9.94,mat='accent')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.2m/total 8.6m from nomination form + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=6,wall_color_from_stage=6))
if __name__=="__main__":
    main()
