#!/usr/bin/env python3
"""Taos Inn (82003341), Pueblo del Norte, Taos.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF. Taos Inn: seven adobe structures combined, three forming west/Pueblo del Norte front facade, all stuccoed, mostly one story flat roof; Tarleton House U-plan with second story + pyramid roof/cupola over patio, Martin House north third with undulating parapet, ornate window molding, extending vigas, Puebloid corner doorway, oriel window above; south one-story section with porch door. Photos viewed: front facade looking north, right side of facade.
MATCH: Top candidate score90.0 point-in-footprint area1449.1m2 - merged inn complex incl. rear structures; identity by point/address, individual historic houses not separable.
Anchor = footprint ring vertex-mean, never NRHP point. Frame: u 71.71m at 49.3deg, v 28.52m, front facade at +v.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="82003341"; NAME='Taos Inn'; GERS="87cfc51b-889e-4a11-af2d-142496a0c941"
ANG=49.27; EAVE=3.6; TOTAL=7.2; W=71.71; D=28.52; CU=2.68; CV=3.20
U0=CU-W/2; U1=CU+W/2; V0=CV-D/2; V1=CV+D/2
WALL=[0.79, 0.67, 0.53, 1]; ROOF=[0.44, 0.38, 0.32, 1]; ACCENT=[0.22, 0.16, 0.11, 1]; TEXTURE="stucco"
ANCHOR=(-105.57290607, 36.40751278)
FOOTPRINTS=[
 {'gersId': '87cfc51b-889e-4a11-af2d-142496a0c941', 'version': 3, 'outline': [[-105.5725656, 36.4077352], [-105.5727917, 36.4078625], [-105.5731481, 36.4074261], [-105.5731219, 36.4074107], [-105.5731899, 36.4073148], [-105.5730302, 36.4072426], [-105.5729519, 36.4073424], [-105.5726965, 36.4076515], [-105.5726588, 36.4076292], [-105.5725656, 36.4077352]]},
]
PTS_UV=[(38.53,-7.07), (35.98,17.46), (-21.41,10.18), (-21.17,7.29), (-33.18,4.99), (-29.89,-11.06), (-16.95,-9.18), (23.87,-4.22), (24.21,-8.39)]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000a00000023b42feaa4645ac0c9b6c2aa30344240e5ba849ea8645ac0e561a1d634344240ee505e75ae645ac0b784d78926344240c5477a07ae645ac02e45a8082634424071b9b024af645ac0a19630e422344240b427dc86ac645ac0dd44888620344240972b723eab645ac01723b7cb233442402882380fa7645ac02a55a2ec2d34424010711871a6645ac0847291312d34424023b42feaa4645ac0c9b6c2aa30344240",ANCHOR[0],ANCHOR[1])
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
    # Stage 6: seven structures separated, Tarleton U patio carved,
    # facade rhythm proud on each front face, parapets not slabs.
    s.prism(PTS_UV,0,0.95,mat='wall',cap=None)   # merged outline, demoted
    wing(-32,-19,-7,7.5,EAVE)            # Martin House, north third
    wing(-17,12,5.5,11.5,EAVE)           # Tarleton front wing (split inferred)
    wing(-17,-11,-7,5.5,3.35)            # Tarleton west patio arm
    wing(6,12,-7,5.5,3.35)               # Tarleton east patio arm
    s.box(-10.6,5.6,-6.6,5.2,0,0.14,mat='trim')  # U patio floor
    upper(-10,8,0,9,EAVE,6.35)           # Tarleton second story over patio rear
    wing(14,25,-6.5,12.5,3.35)           # south section west part
    wing(26,35.5,-6,13.5,3.15,par=0.25)  # south section east part, demoted
    s.pyramid(-1,2.2,5.8,4.6,6.55,7.85,mat='roof')  # pyramid over patio
    s.box(-1.9,0.1,1.4,3.0,7.85,8.6,mat='wall')     # cupola
    s.pyramid(-0.9,2.2,1.4,1.2,8.6,9.3,mat='roof')
    for i,u in enumerate(range(-31,-20,3)):  # undulating parapet, Martin front
        s.box(u,u+2.3,7.05,7.55,EAVE+0.3,EAVE+0.62+0.38*(i%2),mat='wall')
    s.box(-2.4,0.6,8.9,10.0,4.35,6.15,mat='wall')   # oriel window volume
    s.pyramid(-0.9,9.45,1.8,0.85,6.15,6.8,mat='roof')
    iwin(-0.9,10.0,1.5,4.65,5.95)
    for u in (-7.5,-4,3,6.5): iwin(u,9.0,1.0,4.55,6.05)
    for u in (-29,-25.5,-22): iwin(u,7.5)           # Martin facade rhythm
    idoor(-13,11.5,1.35,2.6)
    for u in (-8,-3,2,7): iwin(u,11.5)              # Tarleton facade rhythm
    s.win(((-17,11.5),(12,11.5)),0.5,1.45,0.05,2.65,'arch')  # Puebloid corner doorway approx
    for u in (17,21,29,33): iwin(u,12.5 if u<25 else 13.5)
    s.box(-17,12,11.35,11.62,3.08,3.34,mat='trim')  # ornate molding band, front
    s.brackets(((-17,11.5),(12,11.5)),EAVE-0.15,n=12)  # extending vigas
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.6m/total 7.2m from nomination form + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=6,wall_color_from_stage=6))
if __name__=="__main__":
    main()
