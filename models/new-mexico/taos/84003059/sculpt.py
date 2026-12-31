#!/usr/bin/env python3
"""Red River Schoolhouse (84003059), High St., Red River.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF. Red River Schoolhouse: rectangular one-story frame building on raised concrete basement (c.5ft), hipped wood-shingle roof, projecting entrance vestibule (11ft square) surmounted by frame belfry with square louvered openings + hipped roof, pressed-metal rusticated-stone siding, paired front windows either side of vestibule, three windows each east/west, none north, double paneled door, classroom 30x24ft. Photo viewed: looking NW, hipped roof/belfry, coal-wood shed at rear. NOTE building moved in 1999 to present site behind library (secondary source) - footprint may be moved building.
MATCH: REASSIGNED / duplicate-point split: NRHP point and UTM are identical to Young House 84003063 (copy error). Top candidate score36.6 area652.5m2 south/Main St merged block assigned to Young House; chosen candidate 1 score17.8 dist22.2m area186.1m2 north/High St side, rectangular, consistent with schoolhouse+vestibule on raised basement. Provisional - verify against current moved site.
Anchor = footprint ring vertex-mean, never NRHP point. Frame: u 18.87m at 139.5deg, v 9.61m, front facade at +v.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="84003059"; NAME='Red River Schoolhouse'; GERS="e68cb485-dcf1-4e7d-bba8-1e84423d11d0"
ANG=139.49; EAVE=4.6; TOTAL=7.4; W=18.87; D=9.61; CU=0.00; CV=0.00
U0=CU-W/2; U1=CU+W/2; V0=CV-D/2; V1=CV+D/2
WALL=[0.63, 0.56, 0.49, 1]; ROOF=[0.4, 0.37, 0.34, 1]; ACCENT=[0.22, 0.16, 0.11, 1]; TEXTURE="stone"
ANCHOR=(-105.40060655, 36.7065997)
FOOTPRINTS=[
 {'gersId': 'e68cb485-dcf1-4e7d-bba8-1e84423d11d0', 'version': 2, 'outline': [[-105.4007216, 36.7066224], [-105.4005619, 36.7065117], [-105.4004915, 36.706577], [-105.4006512, 36.7066877], [-105.4007216, 36.7066224]]},
]
PTS_UV=[(9.44,4.76), (-9.35,4.81), (-9.44,-4.76), (9.35,-4.81)]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000040b3356ca5595ac07e4f519a725a4240832161cea2595ac0e5deb2f96e5a4240ddb419a7a1595ac08b8d791d715a42409a46ee44a4595ac024fe17be745a424040b3356ca5595ac07e4f519a725a4240",ANCHOR[0],ANCHOR[1])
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
    # Stage 6: grey pressed-metal stone siding, basement band thinned,
    # windows/belfry louvers enlarged proud, yard remainder demoted.
    s.prism(PTS_UV,0,0.1,mat='trim',cap='trim')     # oversize footprint as yard
    s.box(-8.5,2.5,-4.6,4.6,0.75,EAVE,mat='wall')   # schoolhouse block c.11x9m
    s.box(-8.65,2.65,-4.75,4.75,0,0.8,mat='trim')   # raised concrete basement band
    s.roof_hip(-8.5,2.5,-4.6,4.6,EAVE,TOTAL,inset=3.0,over=0.35)
    s.box(-4.9,-1.1,4.6,7.0,0.75,4.35,mat='wall')   # projecting entrance vestibule
    s.pyramid(-3,5.8,2.3,1.6,4.35,5.3,mat='roof')
    idoor(-3,7.0,1.6,3.35)
    for k in range(3): s.box(-4.3,-1.7,7.0+0.34*k,7.34+0.34*k,0,0.78-0.26*k,mat='trim')
    s.box(-3.9,-2.1,4.9,6.7,5.0,6.75,mat='wall')    # belfry
    iwin(-3,6.7,1.0,5.4,6.4); iwin(-3,4.9,1.0,5.4,6.4)
    iwin_u(5.8,-3.9,1.0,5.4,6.4); iwin_u(5.8,-2.1,1.0,5.4,6.4)  # louvered openings
    s.pyramid(-3,5.8,1.35,1.35,6.75,7.8,mat='roof')
    for u in (-7.4,-6.1,0.1,1.4): iwin(u,4.6,0.95,1.95,4.0)  # paired front windows
    for v in (-3,0,3):
        iwin_u(v,-8.5,0.95,1.95,4.0); iwin_u(v,2.5,0.95,1.95,4.0)  # three each side, none rear
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.6m/total 7.4m from nomination form + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=6,wall_color_from_stage=6))
if __name__=="__main__":
    main()
