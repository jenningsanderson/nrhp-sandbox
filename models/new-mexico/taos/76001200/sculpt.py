#!/usr/bin/env python3
"""Harwood Foundation (76001200), LeDoux St., Taos.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF. Harwood Foundation, Ledoux St: large adobe complex, unusual second story for Taos, Pueblo/Spanish Colonial combination; 1916 south facade one-story flat-roof adobe plastered brown, later second story, east one-story addition, Casa de Alcalde with second story, library/auditorium, canales through firewall, courtyard with high adobe wall. Photos viewed: Casa de Alcalde foreground + library/auditorium, east end of main building with balcony.
MATCH: Top candidate score104.1 point-in-footprint, name 'Harwood Museum of Art' - name convergence; area1605.5m2 merged museum complex incl. additions/courtyard, larger than historic core.
Anchor = footprint ring vertex-mean, never NRHP point. Frame: u 65.90m at 191.2deg, v 37.43m, front facade at +v.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="76001200"; NAME='Harwood Foundation'; GERS="ced50e1c-808c-46b4-8413-cb9364aea367"
ANG=191.20; EAVE=3.6; TOTAL=7.4; W=65.90; D=37.43; CU=3.87; CV=4.06
U0=CU-W/2; U1=CU+W/2; V0=CV-D/2; V1=CV+D/2
WALL=[0.77, 0.65, 0.51, 1]; ROOF=[0.43, 0.37, 0.31, 1]; ACCENT=[0.22, 0.16, 0.11, 1]; TEXTURE="stucco"
ANCHOR=(-105.57730697, 36.40568129)
FOOTPRINTS=[
 {'gersId': 'ced50e1c-808c-46b4-8413-cb9364aea367', 'version': 2, 'outline': [[-105.5775513, 36.4057047], [-105.5777221, 36.4056944], [-105.5776709, 36.4054558], [-105.5773052, 36.4054715], [-105.577303, 36.4055442], [-105.5773557, 36.4055448], [-105.5773639, 36.4056211], [-105.577312, 36.4056266], [-105.5773098, 36.4056145], [-105.5772721, 36.4056163], [-105.5772706, 36.405629], [-105.577224, 36.4056314], [-105.5772255, 36.4056647], [-105.5770765, 36.4056744], [-105.577072, 36.4055951], [-105.5769855, 36.4056011], [-105.5770163, 36.4058458], [-105.577081, 36.4058415], [-105.5770795, 36.4057901], [-105.5771924, 36.4057804], [-105.5771924, 36.4057683], [-105.5772443, 36.4057646], [-105.5772511, 36.4058064], [-105.5774821, 36.4057883], [-105.5774836, 36.4057671], [-105.5775009, 36.4057665], [-105.5775009, 36.405735], [-105.5775505, 36.4057325], [-105.5775513, 36.4057047]]},
]
PTS_UV=[(20.97,-6.79), (36.20,-8.64), (36.83,18.12), (4.35,22.78), (2.59,14.93), (7.21,13.95), (6.30,5.54), (1.62,5.84), (1.68,7.19), (-1.67,7.65), (-2.07,6.30), (-6.22,6.85), (-6.80,3.22), (-20.11,4.76), (-18.80,13.43), (-26.53,14.29), (-29.08,-12.78), (-23.30,-13.44), (-22.33,-7.84), (-12.20,-8.75), (-11.94,-7.44), (-7.30,-7.94), (-7.60,-12.59), (13.09,-14.65), (13.68,-12.38), (15.22,-12.61), (15.89,-9.20), (20.30,-9.79)]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000001d000000c950ba99f6645ac0b02ab121ee3342404b6b1d66f9645ac0ce154acbed33424075d65d8ff8645ac09c7cc4f9e5334240e3738291f2645ac0e3fa777de63342407e384888f2645ac08f0a52dfe8334240306a5265f3645ac00c885ae4e83342400619b787f3645ac0a5886764eb334240a8e507aef2645ac09fb18a92eb33424042aacda4f2645ac046240a2deb3342402b99ad06f2645ac0bd9c233ceb3342404ffc6200f2645ac093a7aca6eb334240d89dee3cf1645ac0879dcebaeb334240b43a3943f1645ac022d225d2ec33424092b245d2ee645ac087698423ed334240fddb65bfee645ac07cf54c8aea3342400a319754ed645ac05edca1bcea3342409270c6d5ed645ac0071c53c1f2334240278925e5ee645ac007ee409df23342404aecdadeee645ac0314514eef0334240fc5f64b8f0645ac0ccadb59cf0334240fc5f64b8f0645ac073203537f03342405b931392f1645ac0f06f2b18f03342401f0599aef1645ac0f640d076f1334240a0617b77f5645ac0baccfadef03342407cfec57df5645ac07925242df033424047ba55c6f5645ac0fca71b28f033424047ba55c6f5645ac0d9ebdd1fef33424076525f96f6645ac05036e50aef334240c950ba99f6645ac0b02ab121ee334240",ANCHOR[0],ANCHOR[1])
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
    # Stage 6: shell demoted, volumes separated by gaps/courtyard,
    # second story + balcony legible, openings on volume faces.
    s.prism(PTS_UV,0,1.0,mat='wall',cap=None)    # merged outline, demoted
    wing(10,34,-11,18,EAVE)              # east museum block (split inferred)
    upper(15,31,-5,13,EAVE,7.0)          # unusual second story
    wing(-27,-15,-11,11,3.4)             # Casa de Alcalde (split inferred)
    upper(-25,-17,-5,5,3.4,6.5)
    wing(-12,6,-11,4,4.35)               # library/auditorium (split inferred)
    s.box(-13,9,4.6,13.5,0,0.14,mat='trim')  # courtyard
    for u in (17.5,21,24.5,28): iwin(u,-5.0,1.05,4.6,6.4)   # second-story S face
    for u in (-23.5,-21,-18.5): iwin(u,-5.0,1.0,4.4,6.1)
    for u in (14,20,26,32): iwin(u,-11.0)                   # museum ground S
    for u in (-24,-20): iwin(u,-11.0); idoor(-3,-11.0,1.3,2.6)
    for u in (-9,0,4): iwin(u,-11.0)
    s.box(16,30,-13.0,-11.0,3.4,3.62,mat='roof')  # balcony attached, east block
    s.box(16,30,-13.15,-12.85,3.1,3.4,mat='accent')
    s.rail(((16,-12.95),(30,-12.95)),3.62,4.55,n=15)
    for u in (16.5,23,29.5): s.column(u,-12.85,0,3.4,0.15)
    for i,u in enumerate(range(12,32,5)):  # firewall parapet steps, east block
        s.box(u,u+3.4,17.55,18.0,EAVE+0.3,EAVE+0.65+0.3*(i%2),mat='wall')
    s.brackets(((10,-11),(34,-11)),EAVE-0.15,n=11)  # canales
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.6m/total 7.4m from nomination form + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=6,wall_color_from_stage=6))
if __name__=="__main__":
    main()
