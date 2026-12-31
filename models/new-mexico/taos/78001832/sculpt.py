#!/usr/bin/env python3
"""Luhan, Mabel Dodge, House (78001832), Luhan Lane, Taos.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF. Mabel Dodge Luhan Big House: adobe compound from two small houses around central entrance court, L-shaped living/dining/kitchen wing with portal across front, corner fireplaces, second-story bedrooms + third-story sun room (former open sleeping porch, exterior stair), adobe/log-cabin/storage additions, placita, solid facade small openings on St Teresa house. Photos viewed: house behind wall/trees, long portal with benches.
MATCH: Top candidate score22.3 dist17.7m area652.9m2 NE of NRHP point; published exact location of Big House (36.408408,-105.564967) falls inside this footprint, supporting identity over SW candidate. Merged compound incl. smaller houses; provisional.
Anchor = footprint ring vertex-mean, never NRHP point. Frame: u 61.63m at 250.0deg, v 19.43m, front facade at +v.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="78001832"; NAME='Luhan, Mabel Dodge, House'; GERS="a935a2a3-ab5e-455d-a4c9-0088c648f40f"
ANG=250.00; EAVE=3.6; TOTAL=8.6; W=61.63; D=19.43; CU=-3.86; CV=0.39
U0=CU-W/2; U1=CU+W/2; V0=CV-D/2; V1=CV+D/2
WALL=[0.78, 0.66, 0.52, 1]; ROOF=[0.44, 0.38, 0.32, 1]; ACCENT=[0.22, 0.16, 0.11, 1]; TEXTURE="stucco"
ANCHOR=(-105.56490921, 36.40850179)
FOOTPRINTS=[
 {'gersId': 'a935a2a3-ab5e-455d-a4c9-0088c648f40f', 'version': 4, 'outline': [[-105.564946, 36.4086666], [-105.5649635, 36.4086213], [-105.5648925, 36.4086036], [-105.5649916, 36.4083455], [-105.5650577, 36.4083619], [-105.5650839, 36.4082938], [-105.564937, 36.4082573], [-105.564904, 36.4083431], [-105.5648648, 36.4083334], [-105.564696, 36.4087727], [-105.5647572, 36.408788], [-105.5648163, 36.4086343], [-105.564946, 36.4086666]]},
]
PTS_UV=[(-15.99,-9.33), (-10.75,-9.09), (-11.09,-2.44), (18.76,-1.03), (19.08,-7.21), (26.96,-6.84), (26.25,6.90), (16.32,6.44), (16.13,10.11), (-34.67,7.71), (-34.39,1.98), (-16.61,2.81)]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d0000006380441328645ac0d7fbe82f4f344240c2fbaa5c28645ac079f9e7b34d3442405d50df3227645ac091836d1f4d344240f12087d228645ac001fc53aa443442409776c5e729645ac05ab7e63345344240c17fa9552a645ac06d14a3f84234424039d384ed27645ac038ed73c6413442404b581b6327645ac00d0632964434424057aab0be26645ac0a76ed34444344240a60bb1fa23645ac0b2fff0a9523442408e0b62fb24645ac0a67f492a53344240db2f44f325645ac00e43f5204e3442406380441328645ac0d7fbe82f4f344240",ANCHOR[0],ANCHOR[1])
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
    # Stage 6: shell demoted, L wing split around entrance court,
    # long portal/benches/sun room enlarged, openings on wing faces.
    s.prism(PTS_UV,0,1.0,mat='wall',cap=None)    # merged outline, demoted
    wing(-33,-13,2,9.5,EAVE)             # L wing west part (split inferred)
    wing(-11,15,2,9.5,EAVE)              # L wing east part (split inferred)
    wing(16.5,26,-6,6.5,3.25)            # east house wing
    wing(-15,-9.5,-9,0.5,2.75,par=0.18)  # smaller south-west house, demoted
    s.box(-8.8,16,-5.8,1.7,0,0.14,mat='trim')  # central entrance court
    portal(-30,13,1.9,-0.2,h=2.85)       # long portal across L-wing front
    for u in range(-26,12,6): s.box(u,u+3.0,0.35,1.0,0.42,0.68,mat='accent')  # benches
    for u in (-22,-12,-2,8): idoor(u,2.0)
    for u in (-17,-7,3): iwin(u,2.0)
    upper(-12,8,3.2,9,EAVE,6.8)          # second-story bedrooms
    for u in (-9,-4,1,6): iwin(u,3.2,1.0,4.7,6.25)
    upper(-3.2,3.2,4.2,8.2,6.8,8.6)      # third-story sun room
    for u in (-1.9,0,1.9): iwin(u,4.2,0.95,7.2,8.35)
    for k in range(7):                   # exterior stair
        s.box(8.6,10.3,3.0+0.55*k,3.58+0.55*k,0,0.52*(k+1),mat='wall')
    for u in (-28,-20,-6,12): iwin(u,9.5)       # exterior north face
    for v in (-3,2): iwin_u(v,26.0)
    s.chimney(-6,7.5,3.6,5.5,0.85); s.chimney(12,6,3.6,5.3,0.85)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.6m/total 8.6m from nomination form + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=6,wall_color_from_stage=6))
if __name__=="__main__":
    main()
