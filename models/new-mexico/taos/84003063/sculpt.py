#!/usr/bin/env python3
"""Young, Brigham J., House (84003063), Main St., Red River.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF. Brigham J. Young House: one-story rectangular brick house 25ft fronting Main St x 36ft deep, front-gabled corrugated metal roof, segmental-arched openings, three front doors, two rear doors, wooden porch overhangs front/rear c.5ft on logs, two chimneys serving six corner fireplaces, only brick building in Red River. Photo viewed: looking NE from Main St, brick gable front.
MATCH: Duplicate-point split (see 84003059): top candidate score36.6 dist3.4m area652.5m2 south/Main St merged block - contains Young House among later additions; house plan 7.6x11m is much smaller than footprint. Provisional/merged, modelled at footprint scale with brick gable form; verify sub-footprint.
Anchor = footprint ring vertex-mean, never NRHP point. Frame: u 37.97m at 232.8deg, v 23.76m, front facade at +v.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="84003063"; NAME='Young, Brigham J., House'; GERS="f52fca82-495a-4b0e-9f61-2359eda362ca"
ANG=232.77; EAVE=3.4; TOTAL=5.9; W=37.97; D=23.76; CU=2.42; CV=-0.01
U0=CU-W/2; U1=CU+W/2; V0=CV-D/2; V1=CV+D/2
WALL=[0.93, 0.91, 0.86, 1]; ROOF=[0.5, 0.5, 0.52, 1]; ACCENT=[0.22, 0.16, 0.11, 1]; TEXTURE="brick"
ANCHOR=(-105.4005263, 36.7061274)
FOOTPRINTS=[
 {'gersId': 'f52fca82-495a-4b0e-9f61-2359eda362ca', 'version': 2, 'outline': [[-105.4006473, 36.7060977], [-105.400731, 36.7060113], [-105.4005693, 36.7059106], [-105.400359, 36.7061277], [-105.4004012, 36.7061539], [-105.4003505, 36.7062063], [-105.4005186, 36.7063109], [-105.4005987, 36.7062283], [-105.4004951, 36.7061638], [-105.4005923, 36.7060635], [-105.4006473, 36.7060977]]},
]
PTS_UV=[(9.15,-6.61), (21.27,-6.78), (21.40,11.44), (-9.06,11.87), (-9.09,7.12), (-16.44,7.22), (-16.57,-11.72), (-4.97,-11.89), (-4.89,-0.22), (9.19,-0.42)]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b000000c4ae9234a4595ac0f2a3d068615a424093dfa293a5595ac0a00d0a945e5a424006d26aeda2595ac02b734e475b5a424031ea5a7b9f595ac05d267964625a4240ded15a2ca0595ac0af384140635a4240fc1bb4579f595ac0555dd1f7645a4240241cc418a2595ac077274465685a42407dd4ba68a3595ac03d015eb0655a4240542d33b6a1595ac03e4f4d93635a4240e2e1e24da3595ac01cb3ec49605a4240c4ae9234a4595ac0f2a3d068615a4240",ANCHOR[0],ANCHOR[1])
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
    # Stage 6: merged block demoted/split low, white brick house
    # dominant, segmental-arch doors enlarged on front face.
    wing(-5.5,9,-6,10.5,2.15,par=0.15)   # merged Main St block W, demoted
    wing(10,20,-6,10.5,1.95,par=0.15)    # merged Main St block E, demoted
    wing(-16,-5.5,-11.5,-2.5,2.0,par=0.15)
    s.box(-15,-7.4,-1,10,0,EAVE,mat='wall')  # brick house 25x36ft
    s.roof_gable(-15,-7.4,-1,10,EAVE,TOTAL,axis='v',over=0.35)  # front gable
    for t in (0.2,0.5,0.8):
        s.win(((-15,10),(-7.4,10)),t,1.3,0.05,2.75,'arch')  # three segmental-arch doors
    s.box(-15.35,-7.05,10,11.7,2.75,2.94,mat='roof')  # porch overhang on log posts
    for u in (-14.8,-11.2,-7.6): s.column(u,11.45,0,2.75,0.14)
    for v in (1.5,5.5): iwin_u(v,-15,0.95,1.0,2.6); iwin_u(v,-7.4,0.95,1.0,2.6)
    for u in (-13.2,-9.2): idoor(u,-1.0,1.05,2.45)   # two rear doors
    s.chimney(-13.5,3,4.3,6.6,0.75,mat='wall'); s.chimney(-8.9,7,4.3,6.6,0.75,mat='wall')
    for u in (0,5,14): iwin(u,10.5,0.95,0.9,2.0)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.4m/total 5.9m from nomination form + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=6,wall_color_from_stage=6))
if __name__=="__main__":
    main()
