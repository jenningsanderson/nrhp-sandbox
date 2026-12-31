#!/usr/bin/env python3
"""Gaspard, Leon, House (79001559), Raton Rd., Taos.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF. Leon Gaspard House: stepped two-story adobe, flat roofs, extending vigas, front portal with carved/painted posts and Moorish arches, ogee-arch gallery window, round-arch second-story windows, semi-circular extending front bay with pointed-arch windows, rear Pueblo Revival low massing/portal/rectangular windows, exterior stairs to second story. Photos viewed: NW/SW facades, north front facade with semicircular bay.
MATCH: Top candidate score37.0 dist3.0m area221.6m2, margin 29.1 over next; size consistent with house + low attached section.
Anchor = footprint ring vertex-mean, never NRHP point. Frame: u 28.55m at 67.5deg, v 10.72m, front facade at +v.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="79001559"; NAME='Gaspard, Leon, House'; GERS="369991bf-d08c-4308-b0c5-4a05eec850f5"
ANG=67.50; EAVE=3.4; TOTAL=6.6; W=28.55; D=10.72; CU=-2.42; CV=-1.00
U0=CU-W/2; U1=CU+W/2; V0=CV-D/2; V1=CV+D/2
WALL=[0.76, 0.63, 0.49, 1]; ROOF=[0.43, 0.37, 0.31, 1]; ACCENT=[0.22, 0.16, 0.11, 1]; TEXTURE="stucco"
ANCHOR=(-105.56461376, 36.39635506)
FOOTPRINTS=[
 {'gersId': '369991bf-d08c-4308-b0c5-4a05eec850f5', 'version': 4, 'outline': [[-105.5647155, 36.3962317], [-105.5646391, 36.3962001], [-105.564524, 36.3963804], [-105.56458, 36.3964035], [-105.5645523, 36.396447], [-105.5645968, 36.3964654], [-105.5646633, 36.3963612], [-105.5646391, 36.3963512], [-105.5647155, 36.3962317]]},
]
PTS_UV=[(-16.09,3.21), (-16.69,-4.46), (5.67,-6.36), (6.10,-0.75), (11.50,-1.20), (11.85,3.26), (-1.07,4.36), (-1.26,1.93)]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000d6027b4c24645ac0ba9168b8b7324240be22090c23645ac0021654afb6324240a873452921645ac04063cb97bc32424072fe261422645ac08d429259bd3242406c58f89f21645ac075cc79c6be32424048db9d5a22645ac06e7fd360bf32424018b0897123645ac0a0b3bbf6bb324240be22090c23645ac07cddd8a2bb324240d6027b4c24645ac0ba9168b8b7324240",ANCHOR[0],ANCHOR[1])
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
    # Stage 6: smoother semicircular bay with gothic pointed windows on
    # tangent chords, ogee/Moorish arches enlarged, low section demoted.
    s.prism(PTS_UV,0,0.9,mat='wall',cap=None)    # outline, demoted
    wing(-16,5,-6,3.5,EAVE)              # lower adobe mass
    upper(-10,4,-5,2.5,EAVE,6.4)         # stepped second story
    wing(5.4,11.5,-1,3.4,2.55,par=0.18)  # low attached section, demoted
    s.cyl(8.2,3.4,2.65,0,3.25,mat='wall',seg=24)  # semicircular front bay
    s.cyl(8.2,3.4,2.92,3.25,3.52,mat='roof',seg=24)
    s.win(((6.8,5.8),(9.6,5.8)),0.5,0.95,0.95,2.85,'gothic')   # pointed bay windows
    s.win(((5.85,4.35),(7.1,5.75)),0.5,0.85,0.95,2.8,'gothic')
    s.win(((10.55,4.35),(9.3,5.75)),0.5,0.85,0.95,2.8,'gothic')
    portal(-14,2,3.4,5.2,h=2.9)          # front portal attached to lower wing
    for u in (-12.5,-7,-1.5): s.box(u-0.2,u+0.2,4.95,5.35,2.35,2.72,mat='accent')  # carved capitals
    for t in (0.18,0.5,0.82):
        s.win(((-14,3.5),(2,3.5)),t,1.35,0.5,3.0,'arch')  # Moorish arches, back wall
    s.win(((-10,2.5),(4,2.5)),0.5,1.7,3.95,6.15,'gothic')   # ogee gallery window approx
    for t in (0.16,0.84):
        s.win(((-10,2.5),(4,2.5)),t,1.1,4.15,6.0,'arch')    # round-arch upper windows
    for k in range(7):                   # exterior stair, west side
        s.box(-16.7,-15.1,-4.2+0.6*k,-3.58+0.6*k,0,0.52*(k+1),mat='wall')
    for u in (-13,-6,1): iwin(u,-6.0)           # rear face
    s.brackets(((-16,3.5),(5,3.5)),EAVE-0.15,n=9)  # extending vigas
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.4m/total 6.6m from nomination form + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=6,wall_color_from_stage=6))
if __name__=="__main__":
    main()
