#!/usr/bin/env python3
"""Martinez, Severino, House (73001153), 2 mi. from Taos Plaza, on the Lower Ranchitos Rd., Taos.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF. Severino Martinez hacienda (early 19th c.): adobe hacienda 90x101ft around placita, high parapet fire walls notched with troneras, wooden portal across facade and later portales on all four placita walls, 11ft zaguan entrance wide enough for ox cart. Photos viewed: exterior adobe wall with small openings, rear/north side.
MATCH: REASSIGNED: listed candidates (score32.2/27.9, c.199m2 bars W/E of NRHP point) are neighbouring buildings; named Overture footprint 'Hacienda de los Martinez Museum' 6cbf5d52 v2 (OSM) lies c.148m NE of NRHP point, rectangular outline c.27x31m matching documented 90x101ft hacienda. NRHP point appears offset SW. Explicit rejection of listed candidates.
Anchor = footprint ring vertex-mean, never NRHP point. Frame: u 51.49m at 131.4deg, v 27.02m, front facade at +v.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="73001153"; NAME='Martinez, Severino, House'; GERS="6cbf5d52-78de-448e-a7ab-f6ddc7b1626e"
ANG=131.43; EAVE=3.6; TOTAL=4.1; W=51.49; D=27.02; CU=-0.18; CV=-0.11
U0=CU-W/2; U1=CU+W/2; V0=CV-D/2; V1=CV+D/2
WALL=[0.78, 0.66, 0.52, 1]; ROOF=[0.44, 0.38, 0.32, 1]; ACCENT=[0.22, 0.16, 0.11, 1]; TEXTURE="stucco"
ANCHOR=(-105.60819767, 36.40117468)
FOOTPRINTS=[
 {'gersId': '6cbf5d52-78de-448e-a7ab-f6ddc7b1626e', 'version': 2, 'outline': [[-105.6082797, 36.4014245], [-105.6084923, 36.4012621], [-105.6081149, 36.4009211], [-105.6079038, 36.401091], [-105.6082797, 36.4014245]]},
]
PTS_UV=[(25.57,-12.76), (24.71,13.40), (-25.92,12.99), (-24.36,-13.62)]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000008694fa0dee665ac015a8c5e0613342408a17b089f1665ac0e84f768e5c33424076edc15aeb665ac05f63f261513342404e0757e5e7665ac027dc2bf3563342408694fa0dee665ac015a8c5e061334240",ANCHOR[0],ANCHOR[1])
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
    # Stage 6: hacienda at documented c.31x27m inside oversize footprint;
    # remainder demoted to low yard wall; placita/portales/zaguan legible.
    s.prism(PTS_UV,0,0.95,mat='wall',cap=None)   # oversize outline as yard wall
    s.box(-20,11,-13,13,0,0.1,mat='trim')        # yard/hacienda ground
    wing(-20,11,8.6,13,EAVE); wing(-20,11,-13,-8.6,EAVE)      # N/S placita wings
    wing(-20,-15.6,-8.6,8.6,EAVE); wing(6.6,11,-8.6,8.6,EAVE) # W/E wings
    s.box(-15.6,6.6,-8.6,8.6,0,0.16,mat='trim')  # placita floor
    portal(-14,5,8.5,6.6); portal(-14,5,-8.5,-6.6)
    portal_u(-7,7,-15.5,-13.6); portal_u(-7,7,6.5,4.6)
    for u in (-12,-4.5,3): idoor(u,8.6); idoor(u,-8.6)
    for v in (-4,0,4): idoor_u(v,-15.6); idoor_u(v,6.6)
    s.win(((-20,13),(11,13)),0.5,3.4,0.05,3.2,'arch')   # 11ft zaguan, north facade
    for u in (-17,-12,-7,2,7): iwin(u,13.0,0.95,1.05,2.5)   # exterior rhythm N
    for u in (-16,-9,-2,5): iwin(u,-13.0,0.95,1.05,2.5)     # exterior rhythm S
    for u in (-18,-14,-10,-6,0,4,8):                        # tronera slits N/S
        s.box(u-0.16,u+0.16,12.9,13.1,2.9,3.45,mat='accent')
        s.box(u-0.16,u+0.16,-13.1,-12.9,2.9,3.45,mat='accent')
    for i in range(8):  # notched parapet fire wall, north
        u=-18.5+i*3.9; s.box(u,u+2.4,12.65,13.05,EAVE+0.3,EAVE+0.75,mat='wall')
    s.brackets(((-20,13),(11,13)),EAVE-0.15,n=12)  # canales
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.6m/total 4.1m from nomination form + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=6,wall_color_from_stage=6))
if __name__=="__main__":
    main()
