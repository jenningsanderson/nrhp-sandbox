#!/usr/bin/env python3
"""McGee, James and Mary, House (04000487), 330 E. Butte Ave., Florence.
Evidence: 1910 one-storey Colonial Revival woodframe cottage, medium-pitched hip roof rolled roofing over scalloped shingles, 7in clapboard, box cornices, pedimented roof vent with raked molding, single+coupled 1/1 windows, transomed doors, 7.5ft wrap porch west+south with 4x4 posts concrete deck no balustrade, east porch infilled board-and-batten with fixed windows, raised ~2ft.
MATCH: score 34.2 at 5.8m but 487m2 L footprint is merged/oversize for cottage; modelled house occupies SW portion of footprint only, openings on modelled walls; identity_held merged. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u along longest footprint edge at -0.9deg, modelled rect fractions (0.02, 0.72, 0.02, 0.88) of footprint extents; openings on modelled walls only.
No procedural generator; explicit dimensions/features from nomination text/photos viewed in cache-az4-1."""
import math, sys
from pathlib import Path
REF="04000487"; NAME="McGee, James and Mary, House"; GERS="17237bd6-cc6f-4a0d-a2b8-83d8f518c49e"
ANG=-0.90; EAVE=3.5; TOTAL=5.6
WALL=[0.93, 0.91, 0.85, 1]; ROOF=[0.36, 0.33, 0.3, 1]; ACCENT=[0.28, 0.3, 0.32, 1]; TEXTURE="clapboard"
ANCHOR=(-111.38353958,33.03179762)
FOOTPRINTS=[{'gersId': '17237bd6-cc6f-4a0d-a2b8-83d8f518c49e', 'version': 4, 'outline': [[-111.3835231, 33.0318008], [-111.3835526, 33.0318012], [-111.3835513, 33.0318675], [-111.3836787, 33.0318692], [-111.3836823, 33.0316815], [-111.3834047, 33.0316778], [-111.3834016, 33.0318407], [-111.3835223, 33.0318423], [-111.3835231, 33.0318008]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000adf078a48bd85bc04afe710c12844040ee5234208cd85bc09dfccc0f12844040a675c01a8cd85bc01327f73b14844040ff2a1b318ed85bc0f6df394a1484404076a334408ed85bc0b131af230e8440407ee8ddb389d85bc02e81a5040e844040fb4edda689d85bc04397265b1384404059f21da18bd85bc09190926813844040adf078a48bd85bc04afe710c12844040",-111.38353958,33.03179762)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=(-13.12, 12.8, -13.05, 7.71)
a=U0+(U1-U0)*0.02; b=U0+(U1-U0)*0.72; c=V0+(V1-V0)*0.02; d=V0+(V1-V0)*0.88
cx=(a+b)/2; cy=(c+d)/2; W=b-a; D=d-c
F=((a,d),(b,d)); Bk=((b,c),(a,c)); Lf=((a,c),(a,d)); Rt=((b,d),(b,c))
F2=F; B2=Bk; L2=Lf; R2=Rt
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 5 fix: pedimented louvered roof vent (not a dormer), differentiated
    # east board-and-batten infill, west porch posts, raised foundation.
    x1=b-1.6; y0=c+1.9
    s.box(a-0.08,x1+0.08,y0-0.08,d+0.08,0,0.58,mat='trim')  # raised base
    s.walls(a,x1,y0,d,0.55,EAVE); s.roof_hip(a,x1,y0,d,EAVE,TOTAL,inset=2.7,over=0.45)
    s.box(a,b,c,y0,0,0.3,mat='trim'); s.box(a-0.0,a+1.7,y0,d,0,0.3,mat='trim')
    front=((x1,y0),(a,y0))
    s.win(front,0.42,1.05,0.7,3.0,'door')
    for t in (0.16,0.68,0.80): s.win(front,t,0.95,1.35,3.05)
    for t in (0.3,0.62): s.win(((a,y0),(a,d)),t,0.95,1.35,3.0); s.win(((x1,d),(a,d)),t,0.95,1.35,3.0)
    # east infill panel proud of wall, vertical battens, windows on panel face
    s.box(x1,x1+0.14,y0,d,0.55,3.25,mat='trim')
    for i in range(9):
        v=y0+0.5+(d-y0-1.0)*i/8; s.box(x1+0.14,x1+0.22,v-0.05,v+0.05,0.55,3.25,mat='wall')
    for t in (0.3,0.55,0.8): s.win(((x1+0.22,d),(x1+0.22,y0)),t,1.15,1.3,2.9)
    # wrap porch roofs with fascia, posts south and west
    s.roof_hip(a-0.05,x1+0.05,c-0.05,y0+0.1,3.05,3.7,inset=1.2,over=0.25)
    s.roof_shed_u(a-0.05,a+1.75,y0,d,3.7,3.05,over=0.2)
    s.box(a-0.1,x1+0.1,c-0.12,c+0.08,2.82,3.06,mat='trim')
    s.box(a-0.12,a+0.08,y0,d+0.05,2.82,3.06,mat='trim')
    for u in (a+0.35,cx-1.6,cx+1.4,x1-0.4): s.column(u,c+0.32,0.3,2.86,0.07,mat='trim')
    for v in (y0+0.6,cy,d-0.5): s.column(a+0.35,v,0.3,2.86,0.07,mat='trim')
    # pedimented roof vent on front hip face: louver panel + triangular cap
    vu=cx-0.4; vv=y0+1.15
    s.box(vu-0.42,vu+0.42,vv-0.30,vv+0.30,3.95,4.75,mat='trim')
    for i in range(3): s.box(vu-0.34,vu+0.34,vv-0.36,vv-0.28,4.08+i*0.22,4.18+i*0.22,mat='accent')
    s.roof_gable(vu-0.58,vu+0.58,vv-0.42,vv+0.42,4.75,5.18,axis='v',over=0.05,mat='roof',gable='trim')
    s.band(a,x1,y0,d,3.32,3.55,mat='trim',off=0.08)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.5m/total 5.6m from nomination storeys/ceilings + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
