#!/usr/bin/env python3
"""La Morada de Nuestra Senora de Guadalupe (76001201), E of Taos off U.S. 64, Taos.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF. La Morada de Nuestra Senora de Guadalupe: flat-roofed adobe religious structure c.88x40ft, walls over 2ft thick replastered adobe/straw, three buttresses c.6x4ft near middle of west wall, small framed wooden bell tower atop north end of roof (bell removed 1970), east rooms added + separate small building, large white wooden cross in east yard, entrance on east, vigas through walls. Photo viewed: long adobe block with bell tower, west/south elevation.
MATCH: Top candidate score24.8 dist15.2m area195.1m2, bbox c.13.5x26m - length matches documented 88ft (26.8m); narrower than 40ft because east additions/separate building are outside footprint. Nearest by far (next 268m). Provisional by proximity+length.
Anchor = footprint ring vertex-mean, never NRHP point. Frame: u 11.08m at 347.9deg, v 25.87m, front facade at +v.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="76001201"; NAME='La Morada de Nuestra Senora de Guadalupe'; GERS="3c3d5c33-6720-414c-b4a8-a4600ccf6fc9"
ANG=347.85; EAVE=4.2; TOTAL=6.4; W=11.08; D=25.87; CU=0.20; CV=2.23
U0=CU-W/2; U1=CU+W/2; V0=CV-D/2; V1=CV+D/2
WALL=[0.75, 0.63, 0.49, 1]; ROOF=[0.42, 0.36, 0.3, 1]; ACCENT=[0.22, 0.16, 0.11, 1]; TEXTURE="stucco"
ANCHOR=(-105.56352363, 36.40631626)
FOOTPRINTS=[
 {'gersId': '3c3d5c33-6720-414c-b4a8-a4600ccf6fc9', 'version': 4, 'outline': [[-105.5634784, 36.406246], [-105.5634558, 36.406325], [-105.5635093, 36.4063349], [-105.563477, 36.4064477], [-105.5635418, 36.4064597], [-105.5636069, 36.4062322], [-105.563565, 36.4062244], [-105.5635548, 36.4062602], [-105.5634784, 36.406246]]},
]
PTS_UV=[(5.60,-6.74), (5.74,2.22), (0.82,2.28), (1.03,15.08), (-4.93,15.16), (-5.34,-10.65), (-1.49,-10.71), (-1.43,-6.65)]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000090000002700b50710645ac0bf1072deff334240756feaa80f645ac00b462575023442407b9f4f8910645ac0995c31c80234424016c3d50110645ac068846d7a06344240743ba01111645ac02c5217df0634424032d3ac2212645ac083caae6aff334240e50aef7211645ac02a6b4029ff3342403fe0264811645ac04d559055003442402700b50710645ac0bf1072deff334240",ANCHOR[0],ANCHOR[1])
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
    # Stage 6: main block dominant, east additions demoted, framed
    # bell tower enlarged with bell, openings proud on wall faces.
    s.prism(PTS_UV,0,0.8,mat='wall',cap=None)    # outline, demoted
    wing(-5,1,-10,15,EAVE)               # main morada block
    wing(1.4,5.5,-6,2,2.6,par=0.18)      # east additions, demoted
    idoor_u(-2,5.5,1.25,2.55)            # east entrance
    for v in (-4.5,0.5): iwin_u(v,5.5,0.85,1.15,2.3)
    for v in (-3,2,7):                   # west buttresses, tapered steps
        s.box(-6.3,-4.7,v-1.0,v+1.0,0,2.0,mat='wall')
        s.box(-6.0,-4.7,v-0.85,v+0.85,2.0,3.5,mat='wall')
        s.box(-5.7,-4.7,v-0.7,v+0.7,3.5,4.35,mat='wall')
    for v in (-7,-0.5,5,11): iwin_u(v,-5.0,0.8,1.6,2.7)  # small shuttered openings W
    iwin( -2,15.0,0.95,1.5,2.7)
    for u in (-3.1,-0.9):
        for v in (12.9,14.8): s.column(u,v,EAVE,6.15,0.14)  # framed bell tower posts
    s.box(-3.45,-0.55,12.6,15.1,6.0,6.25,mat='accent')      # tower frame plate
    s.box(-2.35,-1.65,13.5,14.2,5.15,5.95,mat='accent')     # bell
    s.pyramid(-2,13.85,1.65,1.5,6.25,7.1,mat='roof')
    s.box(-2.07,-1.93,13.78,13.92,7.1,7.95,mat='accent')
    s.box(-2.38,-1.62,13.78,13.92,7.5,7.65,mat='accent')
    s.box(5.5,7.9,-0.28,0.28,0,1.0,mat='wall')   # yard wall tying cross
    s.box(7.4,8.5,-0.65,0.65,0,0.55,mat='wall')  # cross plinth
    s.box(7.82,8.08,-0.13,0.13,0.55,4.2,mat='trim')
    s.box(7.35,8.55,-0.13,0.13,3.1,3.38,mat='trim')
    s.brackets(((-5,-10),(-5,15)),EAVE-0.15,n=10)  # viga ends, west wall
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.2m/total 6.4m from nomination form + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=6,wall_color_from_stage=6))
if __name__=="__main__":
    main()
