#!/usr/bin/env python3
"""Mallette, Sylvester M., Cabin (84003056), River St. and Copper King, Red River.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF. Sylvester M. (Vet) Mallette Cabin: one-story rectangular single log pen c.31ft4 front x 20ft sides, low-pitched gabled plank roof now asbestos shingles, logs >1ft diameter, double ridge poles, walls c.6.5ft at corners, centered board-and-batten east door, 2/2 double-hung windows east/north/south, shed-roofed rear additions, squared-wood chinking flanking openings. Photo viewed: 3/4 front (east) + north sides looking SW, wood pile at cabin.
MATCH: REASSIGNED within candidates: top candidate score90 area945.6m2 is merged town block - rejected. Chosen candidate 1 score37.1 dist2.9m area124.1m2, size consistent with 9.5x6.1m pen + shed additions.
Anchor = footprint ring vertex-mean, never NRHP point. Frame: u 15.88m at 225.0deg, v 11.61m, front facade at +v.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="84003056"; NAME='Mallette, Sylvester M., Cabin'; GERS="4a2baff7-0081-4200-864e-4d13d8db204c"
ANG=224.98; EAVE=2.1; TOTAL=3.9; W=15.88; D=11.61; CU=-1.20; CV=1.31
U0=CU-W/2; U1=CU+W/2; V0=CV-D/2; V1=CV+D/2
WALL=[0.44, 0.32, 0.21, 1]; ROOF=[0.45, 0.42, 0.39, 1]; ACCENT=[0.34, 0.26, 0.18, 1]; TEXTURE="clapboard"
ANCHOR=(-105.40421893, 36.70551365)
FOOTPRINTS=[
 {'gersId': '4a2baff7-0081-4200-864e-4d13d8db204c', 'version': 4, 'outline': [[-105.4042603, 36.7054908], [-105.4042752, 36.7054729], [-105.4042039, 36.7054348], [-105.4041126, 36.7055448], [-105.4041705, 36.7055757], [-105.404205, 36.7055341], [-105.404241, 36.7055533], [-105.4042829, 36.7055028], [-105.4042603, 36.7054908]]},
]
PTS_UV=[(4.40,-0.82), (6.74,-0.36), (5.21,7.11), (-9.15,4.27), (-7.91,-1.80), (-2.48,-0.72), (-1.70,-4.49), (4.89,-3.19)]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000090000008ee49766df595ac07fd0c4854d5a42405ea516a5df595ac06ddb9cef4c5a42409ada087ade595ac0ebba01b04b5a4240b33918fbdc595ac072eec04a4f5a424083e0f1eddd595ac0182df64d505a42404df8a57ede595ac03ddbfef04e5a4240f3aca415df595ac0dd8a0e924f5a4240407562c5df595ac0439e6eea4d5a42408ee49766df595ac07fd0c4854d5a4240",ANCHOR[0],ANCHOR[1])
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    E=lambda i:(PTS_UV[i],PTS_UV[(i+1)%len(PTS_UV)])
    def wing(u0,u1,v0,v1,h,mat='wall'):
        s.box(u0,u1,v0,v1,0,h,mat=mat); s.box(u0-0.12,u1+0.12,v0-0.12,v1+0.12,h,h+0.22,mat='roof')
    def upper(u0,u1,v0,v1,h0,h1,mat='wall'):
        s.box(u0,u1,v0,v1,h0,h1,mat=mat); s.box(u0-0.12,u1+0.12,v0-0.12,v1+0.12,h1,h1+0.22,mat='roof')
    def portal(u0,u1,vface,vout,h=2.7):
        s.box(u0,u1,min(vface,vout),max(vface,vout),h,h+0.18,mat='roof')
        n=max(2,int((u1-u0)/2.4))
        for i in range(n+1): s.column(u0+(u1-u0)*i/n,vout,0,h,0.10)
    def portal_u(v0,v1,uface,uout,h=2.7):
        s.box(min(uface,uout),max(uface,uout),v0,v1,h,h+0.18,mat='roof')
        n=max(2,int((v1-v0)/2.4))
        for i in range(n+1): s.column(uout,v0+(v1-v0)*i/n,0,h,0.10)
    def segportal(i,off,h=2.65):
        a,b=E(i); dx,dy=b[0]-a[0],b[1]-a[1]; L=(dx*dx+dy*dy)**0.5
        nx,ny=dy/L,-dx/L
        mx,my=(a[0]+b[0])/2,(a[1]+b[1])/2
        if (mx-CU)*nx+(my-CV)*ny<0: nx,ny=-nx,-ny
        n=max(3,int(L/2.6))
        for k in range(n+1):
            t=0.06+0.88*k/n; s.column(a[0]+dx*t+nx*off,a[1]+dy*t+ny*off,0,h,0.10)
        for k in range(n*2):
            t=0.06+0.88*(k+0.5)/(n*2); cx,cy=a[0]+dx*t+nx*off/2,a[1]+dy*t+ny*off/2
            s.box(cx-0.85,cx+0.85,cy-0.85,cy+0.85,h,h+0.16,mat='roof')
    def iwin(u,vface,w=0.9,h0=1.05,h1=2.5): s.box(u-w/2,u+w/2,vface-0.05,vface+0.05,h0,h1,mat='accent')
    def idoor(u,vface,w=1.0,h=2.35): s.box(u-w/2,u+w/2,vface-0.05,vface+0.05,0.05,h,mat='accent')
    def iwin_u(v,uface,w=0.9,h0=1.05,h1=2.5): s.box(uface-0.05,uface+0.05,v-w/2,v+w/2,h0,h1,mat='accent')
    def idoor_u(v,uface,w=1.0,h=2.35): s.box(uface-0.05,uface+0.05,v-w/2,v+w/2,0.05,h,mat='accent')
    def logcourses(u0,u1,v0,v1,h):
        z=0.32
        while z<h-0.1:
            s.box(u0-0.04,u1+0.04,v1-0.03,v1+0.05,z,z+0.07,mat='trim')
            s.box(u0-0.04,u1+0.04,v0-0.05,v0+0.03,z,z+0.07,mat='trim')
            s.box(u0-0.05,u0+0.03,v0-0.04,v1+0.04,z,z+0.07,mat='trim')
            s.box(u1-0.03,u1+0.05,v0-0.04,v1+0.04,z,z+0.07,mat='trim')
            z+=0.34
    # Stage 5 fix: horizontal logs (was ashlar); single pen at documented
    # size, shed additions stepped behind, centered east door, 2/2 windows.
    s.box(-8,1.5,-1,5,0,EAVE,mat='wall')            # single log pen c.31x20ft
    s.roof_gable(-8,1.5,-1,5,EAVE,TOTAL,axis='u',over=0.4)
    logcourses(-8,1.5,-1,5,EAVE)
    s.box(-7,0,-4.3,-1,0,1.85,mat='wall')           # rear shed additions
    s.roof_shed_v(-7,0,-4.3,-1,1.55,2.15)
    logcourses(-7,0,-4.3,-1,1.85)
    s.win(((1.5,-1),(1.5,5)),0.5,1.05,0.05,2.0,'door')  # centered board-and-batten east door
    for t in (0.16,0.84): s.win(((1.5,-1),(1.5,5)),t,0.75,0.95,1.95,'rect')  # 2/2 east
    for u in (-6,-3.2): iwin(u,5.0,0.75,0.95,1.95)  # north 2/2
    iwin(-4.5,-1.0,0.75,0.95,1.95)                  # south 2/2
    s.chimney(-6.8,2,2.8,4.5,0.65,mat='accent')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 2.1m/total 3.9m from nomination form + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
