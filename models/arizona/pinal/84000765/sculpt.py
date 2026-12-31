#!/usr/bin/env python3
"""Acadia Ranch (84000765), AZ 77, Oracle.
Evidence: One-storey L-shaped Acadia Ranch main house: 29x40ft adobe core plus frame/stone additions east+south, wooden shed-roofed porch chamfered posts across north and most of west, central entry paired round-arched windows, paneled doors in additions interspersed 2/2 windows, hipped corrugated/V-crimp galvanized roof core+east wing, shallow gable south dining addition, eight chimney locations documented.
MATCH: named 'Acadia Ranch Museum' footprint 85.5m score 19.4 chosen over nearest 12.4m 153m2 footprint which fits documented 20x60ft outbuilding/guest house; name+size convergence, identity_held distance. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u along longest footprint edge at 167.2deg, modelled rect fractions (0.02, 0.98, 0.02, 0.98) of footprint extents; openings on modelled walls only.
No procedural generator; explicit dimensions/features from nomination text/photos viewed in cache-az4-1."""
import math, sys
from pathlib import Path
REF="84000765"; NAME="Acadia Ranch"; GERS="9562af4f-b7df-40e7-a406-fe97bf28ee23"
ANG=167.21; EAVE=3.3; TOTAL=5.2
WALL=[0.9, 0.84, 0.72, 1]; ROOF=[0.7, 0.71, 0.72, 1]; ACCENT=[0.34, 0.26, 0.18, 1]; TEXTURE="stucco"
ANCHOR=(-110.76491887,32.60950737)
FOOTPRINTS=[{'gersId': '9562af4f-b7df-40e7-a406-fe97bf28ee23', 'version': 2, 'outline': [[-110.7647888, 32.609556], [-110.7650272, 32.6096019], [-110.7650662, 32.6094578], [-110.7649227, 32.6094302], [-110.7649016, 32.6095083], [-110.7648067, 32.60949], [-110.7647888, 32.609556]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000070000003716b94cf2b05bc0508a56ee054e40403b23a534f6b05bc02c0a606f074e40409a1139d8f6b05bc064a593b6024e4040f41d577ef4b05bc0ed180dcf014e40401e2ad725f4b05bc0fe91335e044e4040bf10cd97f2b05bc0999eb0c4034e40403716b94cf2b05bc0508a56ee054e4040",-110.76491887,32.60950737)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=(-10.7, 12.26, -7.94, 8.4)
a=U0+(U1-U0)*0.02; b=U0+(U1-U0)*0.98; c=V0+(V1-V0)*0.02; d=V0+(V1-V0)*0.98
cx=(a+b)/2; cy=(c+d)/2; W=b-a; D=d-c
F=((a,d),(b,d)); Bk=((b,c),(a,c)); Lf=((a,c),(a,d)); Rt=((b,d),(b,c))
F2=F; B2=Bk; L2=Lf; R2=Rt
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 5 fix: west porch added (L-plan legible), eight chimneys, addition
    # materials differentiated, openings on actual modelled walls.
    x0=a+3.0; xe=b-1.0; y0=c+3.2; y1=d-2.0; xm=cx+2.0
    s.walls(x0,xm,y0,y1,0,EAVE)                       # adobe core
    s.walls(xm,xe,y0,y1,0,EAVE,mat='trim')            # frame east addition
    s.roof_hip(x0,xe,y0,y1,EAVE,TOTAL,inset=3.0,over=0.45)
    s.walls(x0,cx+1.0,c,y0,0,3.1)                     # stone south addition
    s.box(x0-0.12,cx+1.12,c-0.12,y0+0.05,0,0.85,mat='trim')  # stone base band
    s.roof_gable(x0,cx+1.0,c,y0,3.1,4.6,axis='v',over=0.35)
    s.box(a+0.55,xe+0.3,y1,d,0,0.25,mat='trim')       # north porch deck
    s.box(a+0.55,x0,y0-0.4,y1,0,0.25,mat='trim')      # west porch deck
    front=((x0,y1),(xe,y1))
    s.win(front,0.42,1.05,0.15,2.55,'door')
    for t in (0.52,0.60): s.win(front,t,0.85,1.0,2.7,'arch')
    for t in (0.14,0.78,0.92): s.win(front,t,1.0,0.95,2.55)
    for t in (0.30,0.62):
        s.win(((x0,y1),(x0,y0)),t,1.0,0.95,2.5)       # west core wall, under porch
        s.win(((xe,y0),(xe,y1)),t,1.0,0.95,2.5)       # east addition wall
    s.win(((cx+1.0,c),(x0,c)),0.35,1.0,0.95,2.5)     # south addition
    s.win(((cx+1.0,c),(x0,c)),0.72,1.05,0.15,2.5,'door')
    s.win(((x0,c),(x0,y0)),0.5,1.0,0.95,2.5)
    # north + west shed porches, chamfered-post columns
    s.roof_shed_v(a+0.45,xe+0.4,y1-0.15,d+0.15,3.35,2.8,over=0.22)
    s.roof_shed_u(a+0.45,x0+0.15,y0-0.5,y1+0.1,2.8,3.35,over=0.22)
    for u in (a+0.85,x0+0.4,cx-2.5,cx+1.5,xe-0.3): s.column(u,d-0.35,0.25,2.82,0.08,mat='trim')
    for v in (y0+0.2,cy-0.5,y1-0.6): s.column(a+0.85,v,0.25,2.82,0.08,mat='trim')
    # eight documented chimney locations along core/east/south ridges
    for u,v,h in ((x0+1.6,cy+1.2,5.55),(cx-1.8,cy+0.4,5.75),(cx+0.6,cy-0.6,5.6),
                  (xm+1.8,cy+0.8,5.7),(xe-2.2,cy-0.4,5.55),(xe-4.6,cy+1.4,5.65),
                  (x0+1.8,c+1.7,5.0),(cx-0.6,c+1.7,5.1)):
        s.chimney(u,v,h-1.7,h,0.58,mat='wall')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.3m/total 5.2m from nomination storeys/ceilings + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
