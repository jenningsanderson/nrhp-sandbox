#!/usr/bin/env python3
"""Carson, Kit, House (66000948), Kit Carson Ave., Taos.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF. Single-story U-shaped Spanish Colonial adobe, right arm facing Kit Carson Ave, c.150ft square tract, flat roof, portal along street front, small windows/doors to street, interior placita with portal on rear wing. Photos viewed: street facade with portal, placita looking north across patio.
MATCH: Top candidate score35.6 dist4.4m area354.5m2, margin only 2.1 over 322.4m2 neighbour to NW - the two footprints appear to be split arms/wings of the U; chosen footprint is the southern/street arm. Provisional: full U not in one footprint.
Anchor = footprint ring vertex-mean, never NRHP point. Frame: u 37.64m at 252.7deg, v 19.14m, front facade at +v.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="66000948"; NAME='Carson, Kit, House'; GERS="1230c3a9-af67-4c49-8a7e-6b5e2669b190"
ANG=252.73; EAVE=3.3; TOTAL=3.8; W=37.64; D=19.14; CU=-2.97; CV=-1.97
U0=CU-W/2; U1=CU+W/2; V0=CV-D/2; V1=CV+D/2
WALL=[0.8, 0.7, 0.56, 1]; ROOF=[0.46, 0.4, 0.34, 1]; ACCENT=[0.22, 0.16, 0.11, 1]; TEXTURE="stucco"
ANCHOR=(-105.57249483, 36.40709133)
FOOTPRINTS=[
 {'gersId': '1230c3a9-af67-4c49-8a7e-6b5e2669b190', 'version': 1, 'outline': [[-105.572441, 36.407], [-105.572539, 36.407046], [-105.572386, 36.407254], [-105.57246, 36.407289], [-105.572657, 36.40702], [-105.572486, 36.406939], [-105.572441, 36.407]]},
]
PTS_UV=[(8.21,7.60), (5.96,-2.29), (-20.07,3.97), (-21.79,-3.51), (11.84,-11.53), (15.85,5.75)]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000ee7893dfa2645ac06abc749318344240d02b9e7aa4645ac0dbfb54151a3442400cace3f8a1645ac0259529e6203442402a91442fa3645ac0a182c30b22344240d5b48b69a6645ac0b2683a3b19344240beda519ca3645ac0c53bc09316344240ee7893dfa2645ac06abc749318344240",ANCHOR[0],ANCHOR[1])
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
    # Stage 6: street arm full height, inferred U arms demoted/stepped,
    # placita legible, street portal + openings enlarged on street wall.
    s.prism(PTS_UV,0,1.0,mat='wall',cap=None)   # outline, demoted
    wing(6,15,-10.5,6.8,EAVE)            # street arm (footprint arm)
    wing(-19,5,-10,-4.5,2.95)            # rear wing (placement inferred)
    wing(-20,-12.5,-4.5,2.5,2.85)        # west U arm (placement inferred)
    s.box(-12.2,5.6,-4.2,2.2,0,0.14,mat='trim')  # placita
    segportal(4,1.9,h=2.85)              # street portal attached along E4
    s.win(E(4),0.5,1.35,0.05,2.55,'door')
    for t in (0.2,0.8): s.win(E(4),t,1.1,0.95,2.65,'rect')
    portal(-17,3,-4.4,-2.6,h=2.6)        # placita portal, rear wing face
    for u in (-13,-6,1): idoor(u,-4.5)
    for u in (-9.5,-2.5): iwin(u,-4.5)
    for v in (-1,1.2): iwin_u(v,-12.5)
    s.brackets(E(4),EAVE-0.15,n=9)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.3m/total 3.8m from nomination form + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=6,wall_color_from_stage=6))
if __name__=="__main__":
    main()
