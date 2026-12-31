#!/usr/bin/env python3
"""Blumenschein, Ernest L., House (66000495), Ledoux St., Taos.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF. 11-room single-story Spanish Colonial adobe (pre-1823), cement-stucco over adobe, flat roof, enclosed by mud walls with gateway into interior courtyard on Ledoux St; T-shaped lot c.125ft on Ledoux. Photos viewed: gateway/portal frame and courtyard wall from Ledoux, house behind wall.
MATCH: Top candidate score74.0 dist4.2m, name 'Ernest L Blumenschein House Historic Site' - name+distance convergence; area713.6m2 is courtyard complex incl. walls/outbuildings, larger than house alone.
Anchor = footprint ring vertex-mean, never NRHP point. Frame: u 48.43m at -16.1deg, v 37.34m, front facade at +v.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="66000495"; NAME='Blumenschein, Ernest L., House'; GERS="d4003556-ed1a-4124-bd85-90cfef53ceb2"
ANG=-16.12; EAVE=3.4; TOTAL=3.9; W=48.43; D=37.34; CU=1.02; CV=1.35
U0=CU-W/2; U1=CU+W/2; V0=CV-D/2; V1=CV+D/2
WALL=[0.76, 0.64, 0.5, 1]; ROOF=[0.44, 0.38, 0.32, 1]; ACCENT=[0.22, 0.16, 0.11, 1]; TEXTURE="stucco"
ANCHOR=(-105.57644939, 36.40581771)
FOOTPRINTS=[
 {'gersId': 'd4003556-ed1a-4124-bd85-90cfef53ceb2', 'version': 2, 'outline': [[-105.5765522, 36.4060303], [-105.5766489, 36.4060141], [-105.5766325, 36.405826], [-105.5766617, 36.4058216], [-105.5766544, 36.4057026], [-105.5765796, 36.4057071], [-105.5765777, 36.4057291], [-105.5763313, 36.4057643], [-105.5763258, 36.4056968], [-105.5761962, 36.4057056], [-105.5762108, 36.4058246], [-105.5762802, 36.4058187], [-105.5762857, 36.4058701], [-105.5763733, 36.4058598], [-105.5763751, 36.4058363], [-105.5764372, 36.4058275], [-105.5764354, 36.4058466], [-105.576531, 36.4058377], [-105.5765522, 36.4060303]]},
]
PTS_UV=[(-15.37,20.02), (-23.20,15.89), (-16.02,-3.67), (-18.39,-4.87), (-14.11,-17.32), (-7.81,-14.99), (-8.32,-12.60), (11.80,-2.73), (14.35,-9.77), (25.23,-5.61), (20.32,6.67), (14.53,4.31), (12.48,9.63), (5.26,6.36), (5.82,3.82), (0.75,1.34), (0.32,3.42), (-7.64,0.09)]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000013000000f5db323be6645ac0b0d705cdf83342408fb1c9d0e7645ac0819b2045f8334240e353008ce7645ac0e9ee3a1bf2334240c5967906e8645ac0550152f6f13342400c46dbe7e7645ac07a731310ee3342409c621faee6645ac0a420d335ee334240964627a6e6645ac08cc45feeee334240514aad9ce2645ac03231a715f0334240d4b59b85e2645ac0c20b6cdfed33424016c50666e0645ac0ebe63d29ee334240876643a3e0645ac0c6747c0ff2334240451559c6e1645ac0784dfeddf1334240c2a96adde1645ac04ef62a8df33342406872d64ce3645ac06ce1c336f3334240a42e6354e3645ac0cb03a271f2334240a98cda58e4645ac0a228d027f23342406dd04d51e4645ac0ad1809c8f2334240558847e2e5645ac0ef7d607df2334240f5db323be6645ac0b0d705cdf8334240",ANCHOR[0],ANCHOR[1])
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
    # Stage 6: mud wall below house eaves so house-behind-wall reads;
    # gateway raised/framed, courtyard + portal legible, wing-face openings.
    s.prism(PTS_UV,0,2.65,mat='wall',cap=None)  # enclosing mud walls
    wing(-22,-15.5,-3,15,3.25)           # west wing (split inferred)
    wing(-14,10,-15,-4,3.65)             # south house wing, above mud wall
    wing(11,24,-8,4,3.25)                # east rooms (split inferred)
    s.box(-15,10.6,-3.6,7.5,0,0.14,mat='trim')  # enclosed courtyard
    portal(-11,8,-3.9,-2.0,h=2.85)       # courtyard portal, south wing face
    for u in (-8,-1,6): idoor(u,-4.0)
    for u in (-4.5,2.5): iwin(u,-4.0)
    for u in (-10,-3,4): iwin(u,-15.0)          # exterior south face
    for v in (-5,0): iwin_u(v,24.0)
    s.seg((-17.6,18.9),(-21.5,16.9),0,3.75,'wall')  # gateway wall segment
    s.win(((-17.6,18.9),(-21.5,16.9)),0.5,2.0,0.05,3.35,'arch')
    for p in ((-18.3,18.55),(-20.8,17.25)): s.column(p[0],p[1],0,3.95,0.17)
    s.box(-21.6,-17.4,17.2,19.2,3.95,4.18,mat='accent')  # gateway lintel beam
    s.brackets(((-14,-15),(10,-15)),3.45,n=9)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.4m/total 3.9m from nomination form + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=6,wall_color_from_stage=6))
if __name__=="__main__":
    main()
