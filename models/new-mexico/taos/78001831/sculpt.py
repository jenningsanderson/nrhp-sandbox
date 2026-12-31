#!/usr/bin/env python3
"""Bent, Gov. Charles, House (78001831), Bent St., Taos.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF. Governor Charles Bent House: one-story U-shaped 150x80ft adobe, Bent St front with narrow portal over sidewalk, gallery west/office east, apartments around placita, adobe-coloured plaster, 30in walls, flat roof with sheet-metal canales, two doors + two windows to Bent St with carved diagonal wood framing, heavy adobe buttress at placita north side. Photos viewed: Bent St front looking NE, placita interior looking SE.
MATCH: Top candidate score38.4 dist1.6m area1329.7m2 - proximity convergence but footprint bbox c.52x56m merged with adjoining plaza-block buildings vs documented 46x24m U; identity provisional/merged.
Anchor = footprint ring vertex-mean, never NRHP point. Frame: u 55.42m at 153.8deg, v 46.88m, front facade at +v.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="78001831"; NAME='Bent, Gov. Charles, House'; GERS="3c24825a-1d63-4fcd-89ad-e7a62d962fe1"
ANG=153.80; EAVE=3.5; TOTAL=4.0; W=55.42; D=46.88; CU=1.67; CV=-1.10
U0=CU-W/2; U1=CU+W/2; V0=CV-D/2; V1=CV+D/2
WALL=[0.79, 0.67, 0.53, 1]; ROOF=[0.45, 0.39, 0.33, 1]; ACCENT=[0.22, 0.16, 0.11, 1]; TEXTURE="stucco"
ANCHOR=(-105.57340927, 36.40867618)
FOOTPRINTS=[
 {'gersId': '3c24825a-1d63-4fcd-89ad-e7a62d962fe1', 'version': 3, 'outline': [[-105.573188, 36.408775], [-105.573274, 36.408791], [-105.573356, 36.408504], [-105.5734, 36.408512], [-105.573323, 36.408778], [-105.573522, 36.408815], [-105.57354, 36.408751], [-105.573584, 36.408759], [-105.573534, 36.408932], [-105.573611, 36.408946], [-105.573689, 36.4086547], [-105.5736261, 36.4086405], [-105.5736154, 36.4086818], [-105.5735357, 36.4086645], [-105.5735479, 36.4086228], [-105.5734959, 36.4086114], [-105.5735009, 36.4085947], [-105.5734758, 36.4085889], [-105.5735061, 36.4084895], [-105.5732283, 36.4084408], [-105.573183, 36.408586], [-105.573233, 36.408595], [-105.573226, 36.40862], [-105.573163, 36.408608], [-105.573107, 36.408803], [-105.573176, 36.408816], [-105.573188, 36.408775]]},
]
PTS_UV=[(-12.96,-18.55), (-5.27,-16.74), (-12.69,14.97), (-8.76,15.92), (-1.97,-13.51), (15.84,-9.31), (14.16,-2.25), (18.09,-1.30), (22.51,-20.44), (29.38,-18.78), (21.44,13.19), (15.69,12.12), (16.84,7.60), (9.59,6.16), (8.54,10.78), (3.80,9.85), (3.39,11.71), (1.09,11.29), (-1.33,22.35), (-26.04,16.19), (-22.59,-0.01), (-18.13,1.08), (-17.47,-1.68), (-23.12,-2.98), (-18.11,-24.54), (-11.93,-23.10)]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000001b0000006b9db81caf645ac011363cbd523442406a696e85b0645ac017f3734353344240c93d5dddb1645ac08124ecdb49344240b1e1e995b2645ac00403081f4a344240dbc2f352b1645ac082a966d65234424056629e95b4645ac09f8ec70c54344240a9bc1de1b4645ac0899ae8f3513442409160aa99b5645ac00c790437523442403849f3c7b4645ac0d9243fe2573442400e68e90ab6645ac03eeaaf5758344240cc441152b7645ac0a8ed15cc4e34424073e83e4ab6645ac019a9f7544e344240d8de5d1db6645ac036bc6aaf4f344240a9a514cfb4645ac0a2444b1e4f344240204c4002b5645ac032337dc04d344240f7b82528b4645ac0eae2db604d344240806e1e3db4645ac0d3e8c4d44c3442400983d7d3b3645ac01a811da44c3442409ee3ed52b4645ac034a14962493442401169c0c5af645ac0112dc3c947344240e2e7bf07af645ac03ecdc98b4c3442403bff76d9af645ac0912749d74c344240e2cd1abcaf645ac0ea3e00a94d344240be11ddb3ae645ac0267156444d344240f486fbc8ad645ac0dbc01da85334424089b663eaae645ac0700a2b15543442406b9db81caf645ac011363cbd52344240",ANCHOR[0],ANCHOR[1])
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
    # Stage 6: shell demoted, U wings separated around legible placita,
    # Bent St front rhythm enlarged on its edge, portal columns thicker.
    s.prism(PTS_UV,0,1.0,mat='wall',cap=None)    # merged outline, demoted
    wing(-24,-14.5,-19,13,EAVE)          # west gallery wing (split inferred)
    wing(-13,15,8.5,18.5,3.4)            # north wing (split inferred)
    wing(15.5,26.5,-17,11.5,EAVE)        # east office wing (split inferred)
    wing(-13,14,-21,-13.5,3.25)          # south wing (split inferred)
    s.box(-14.2,15.2,-13.2,8.2,0,0.14,mat='trim')  # placita
    segportal(18,1.85,h=2.9)             # Bent St portal along front edge
    s.win(E(18),0.34,1.3,0.05,2.6,'door'); s.win(E(18),0.64,1.3,0.05,2.6,'door')
    s.win(E(18),0.15,1.1,0.95,2.7,'rect'); s.win(E(18),0.83,1.1,0.95,2.7,'rect')
    s.brackets(E(18),EAVE-0.15,n=11)
    portal(-11,12,8.4,6.5,h=2.75)        # placita portal, north wing face
    for u in (-7,0,7): idoor(u,8.5)
    for u in (-3.5,3.5): iwin(u,8.5)
    s.box(-2.2,2.2,4.4,7.8,0,3.95,mat='wall')  # heavy placita buttress
    for v in (-10,-2,6): iwin_u(v,-14.5); iwin_u(v,15.5)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.5m/total 4.0m from nomination form + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=6,wall_color_from_stage=6))
if __name__=="__main__":
    main()
