#!/usr/bin/env python3
"""San Jose de Gracia Church (70000415), N side of the Plaza, Las Trampas.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF. San Jose de Gracia, Las Trampas (1760-76): single-nave cruciform adobe church 100x52ft outside, walls 4-6ft thick rising c.34ft, transepts + projecting apse, south facade no towers, projecting buttresses enclosing recess with outdoor choir balcony, paneled main door, two windows in east nave wall, flat roof raised over transept with transverse clerestory, forecourt graveyard with low adobe wall/gate. Photos viewed: south/front and north/rear elevations with twin small crosses on facade buttresses.
MATCH: REASSIGNED: candidate list omitted the church (nearest listed 127m+). Overture footprint 4f95a41f v2 (OSM+ML, subtype religious/class church) sits c.10m east of NRHP point on north side of plaza; cruciform outline c.20x31m matches documented 52x100ft plan. Explicit rejection of listed candidates as neighbouring houses.
Anchor = footprint ring vertex-mean, never NRHP point. Frame: u 20.43m at 178.1deg, v 31.15m, front facade at +v.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="70000415"; NAME='San Jose de Gracia Church'; GERS="4f95a41f-32a1-4348-8420-59b4faab77af"
ANG=178.15; EAVE=9.5; TOTAL=11.0; W=20.43; D=31.15; CU=0.98; CV=3.22
U0=CU-W/2; U1=CU+W/2; V0=CV-D/2; V1=CV+D/2
WALL=[0.9, 0.83, 0.71, 1]; ROOF=[0.5, 0.44, 0.38, 1]; ACCENT=[0.22, 0.16, 0.11, 1]; TEXTURE="stucco"
ANCHOR=(-105.7581423, 36.13130816)
FOOTPRINTS=[
 {'gersId': '4f95a41f-32a1-4348-8420-59b4faab77af', 'version': 2, 'outline': [[-105.758239, 36.1314225], [-105.7582641, 36.1313796], [-105.7581723, 36.1313446], [-105.7582645, 36.1311867], [-105.7581364, 36.1311379], [-105.7581152, 36.1311742], [-105.7581622, 36.1311922], [-105.7581003, 36.1312981], [-105.7580707, 36.1312868], [-105.7580382, 36.1313423], [-105.7580837, 36.1313596], [-105.7580667, 36.1313887], [-105.7581318, 36.1314136], [-105.7581471, 36.1313875], [-105.758239, 36.1314225]]},
]
PTS_UV=[(9.10,-12.35), (11.20,-7.54), (2.83,-3.94), (10.55,13.77), (-1.14,18.79), (-2.91,14.72), (1.37,12.87), (-3.81,0.99), (-6.51,2.15), (-9.23,-4.07), (-5.08,-5.85), (-6.51,-9.12), (-0.57,-11.68), (0.71,-8.75)]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000f00000050e3defc86705ac0b2bad573d2104240c7ce256687705ac048aef60bd1104240eb4e1ce585705ac0cbc05ce6cf104240f04dd36787705ac0c815cdb9ca1042400ffa884e85705ac010e26f20c91042406fa69df584705ac01b8af150ca1042400f84bfba85705ac0c23ef0e7ca1042409ee51eb784705ac073c34a60ce1042409323f83a84705ac0c0328001ce1042409987a7b283705ac06c8a11d3cf1042405dc87e7184705ac001023164d0104240f22b312a84705ac030c84c58d1104240b0c33d3b85705ac0f41f2d29d2104240aa036a7b85705ac036cd3b4ed110424050e3defc86705ac0b2bad573d2104240",ANCHOR[0],ANCHOR[1])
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
    # Stage 6: parapets not slabs, tapered facade buttresses, deeper
    # balcony recess with paneled door; sparse documented openings only.
    s.prism(PTS_UV,0,8.7,mat='wall',cap=None)   # cruciform shell
    wing(-3.5,7,-9,12.5,9.15)            # nave
    wing(-7.5,9.5,-11.5,-4.5,10.0)       # transept, raised
    upper(-5,7,-9.5,-5.5,10.0,10.95)     # transverse clerestory
    for u in (-3.5,0,3.5,6): iwin(u,-9.5,0.75,10.25,10.8)
    for t in (0.32,0.68): s.win(E(2),t,1.05,4.2,6.9,'rect')  # two east nave windows only
    for sgn in (-1,1):                    # tapered facade buttresses, stepped
        uc=CU+sgn*3.55
        s.box(uc-1.15,uc+1.15,15.2,18.6,0,4.2,mat='wall')
        s.box(uc-0.95,uc+0.95,15.6,18.45,4.2,7.6,mat='wall')
        s.box(uc-0.75,uc+0.75,16.0,18.3,7.6,10.55,mat='wall')
        s.box(uc-0.08,uc+0.08,17.0,17.18,10.55,11.85,mat='accent')  # cross
        s.box(uc-0.48,uc+0.48,17.0,17.18,11.35,11.52,mat='accent')
    s.box(CU-1.9,CU+1.9,16.7,18.35,5.55,5.85,mat='accent')  # balcony deck in recess
    for u in (CU-1.5,CU,CU+1.5): s.column(u,18.25,0,5.55,0.13)  # balcony posts
    s.rail(((CU-1.8,18.28),(CU+1.8,18.28)),5.85,6.85,n=11)
    idoor(CU,17.0,1.5,3.6)               # paneled main door, recess back wall
    s.box(CU-0.55,CU+0.55,16.9,17.12,3.75,4.5,mat='trim')   # door transom panel
    s.box(CU-0.8,CU+0.8,16.92,17.08,5.8,8.42,mat='trim')   # choir door frame
    s.box(CU-0.65,CU+0.65,16.88,17.12,5.9,8.3,mat='accent')  # choir door
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 9.5m/total 11.0m from nomination form + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=6,wall_color_from_stage=6))
if __name__=="__main__":
    main()
