#!/usr/bin/env python3
"""Couse, Eanger Irving, House and Studio--Sharp, Joseph Henry, Studios (05001096), 146 Kit Carson Rd., Taos.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF. T-shaped single-story adobe Couse House/Studio (c.1835 chapel core, additions) with Sharp studios; flat rubber roofs, shaped Mission/Pueblo Revival parapets N/S/E, sloping 1909 studio roof rising above roofline at south tip, stucco walls, stone/concrete foundations in later sections, 6/6 sash with shutters in east wing, 6ft open porches with chamfered posts, arched gateway to Kit Carson Rd (1913). Main house c.108x141ft. Photos 1-3 viewed (north gateway, south/east elevations, stone circle).
MATCH: Top candidate score37.2 dist2.8m area885.8m2; footprint is a merged Couse+Sharp complex outline (bbox c.47x47m vs documented 33x43m main house) - identity convergent by address 146 Kit Carson Rd and proximity, but Sharp studio volumes are not separable in this footprint.
Anchor = footprint ring vertex-mean, never NRHP point. Frame: u 39.10m at -22.2deg, v 38.95m, front facade at +v.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="05001096"; NAME='Couse, Eanger Irving, House and Studio--Sharp, Joseph Henry, Studios'; GERS="2a5a1cac-87ac-4d75-a77f-aa531f328bd7"
ANG=-22.17; EAVE=3.6; TOTAL=5.4; W=39.10; D=38.95; CU=2.38; CV=2.01
U0=CU-W/2; U1=CU+W/2; V0=CV-D/2; V1=CV+D/2
WALL=[0.78, 0.68, 0.55, 1]; ROOF=[0.42, 0.36, 0.3, 1]; ACCENT=[0.22, 0.16, 0.11, 1]; TEXTURE="stucco"
ANCHOR=(-105.57199126, 36.40792207)
FOOTPRINTS=[
 {'gersId': '2a5a1cac-87ac-4d75-a77f-aa531f328bd7', 'version': 1, 'outline': [[-105.5721558, 36.407951], [-105.5722139, 36.4078909], [-105.5721024, 36.407832], [-105.5718803, 36.4077148], [-105.5716906, 36.4079945], [-105.5720201, 36.4081415], [-105.5720893, 36.4080268], [-105.571854, 36.4079287], [-105.5719149, 36.4078184], [-105.5721558, 36.407951]]},
]
PTS_UV=[(-14.86,-2.60), (-17.17,-10.72), (-5.46,-12.98), (17.85,-17.47), (21.92,17.58), (-11.55,21.49), (-12.50,7.41), (11.11,5.32), (10.66,-8.03)]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000a000000df4d5c339e645ac06caf05bd3734424043b40c279f645ac002ebddc435344240a47d62539d645ac09221c7d633344240826ed4af99645ac02f0ca2ff2f3442408f9b2b9496645ac05439ed2939344240e68931fa9b645ac0f8510dfb3d3442400f79701c9d645ac01ef2e0383a3442408e05854199645ac0c6ccf4013734424016e6f3409a645ac0805ab16433344240df4d5c339e645ac06caf05bd37344240",ANCHOR[0],ANCHOR[1])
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
    # Stage 6: merged shell demoted to low outline wall; T wings distinct
    # with parapets, courtyard legible, openings proud on wing faces.
    s.prism(PTS_UV,0,1.05,mat='wall',cap=None)  # merged outline, demoted
    wing(-11,19,9,20.2,EAVE)             # north Couse house wing
    wing(13,21,-15,8.6,4.05)             # east Sharp studio volume (placement inferred)
    wing(-16,9,-12.4,-5,3.3)             # south studio wing
    s.roof_shed_v(-8,5,-12.4,-5,5.0,3.5) # sloping 1909 studio roof
    s.box(-11,12.6,-4.6,8.6,0,0.14,mat='trim')  # courtyard in T notch
    portal(-7,7,8.9,6.9)                 # porch on north wing courtyard face
    for u in (-8,0,8): idoor(u,9.0)
    for u in (-4,4): iwin(u,9.0)
    for v in (-11,-6,-1,4): iwin_u(v,13.0)      # Sharp studio courtyard face
    for v in (-11,-6,-1,4):                     # 6/6 east wing + shutters
        iwin_u(v,21.0)
        s.box(20.94,21.06,v-0.95,v-0.62,1.0,2.6,mat='accent')
        s.box(20.94,21.06,v+0.62,v+0.95,1.0,2.6,mat='accent')
    for u in (-12,-4,4): iwin(u,-5.0)           # south wing courtyard face
    s.seg((-0.8,20.2),(-7.6,21.0),0,3.3,'wall') # gateway wall on north edge
    s.win(((-0.8,20.2),(-7.6,21.0)),0.5,2.0,0.05,3.05,'arch')
    for u,hh in ((-8,4.55),(-1,4.95),(6,4.55),(13,4.3)):  # shaped parapet humps
        s.box(u-2.6,u+2.6,19.8,20.25,EAVE+0.3,hh,mat='wall')
    for v,hh in ((-12,4.7),(-4,5.0),(3,4.7)):
        s.box(20.6,21.05,v-2.2,v+2.2,4.35,hh,mat='wall')
    s.brackets(((-11,20.2),(19,20.2)),EAVE-0.18,n=11)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.6m/total 5.4m from nomination form + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=6,wall_color_from_stage=6))
if __name__=="__main__":
    main()
