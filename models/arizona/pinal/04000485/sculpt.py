#!/usr/bin/env python3
"""Brockway, Dr. George M. and Esther A., House (04000485), 501 S. Central Ave., Florence.
Evidence: One-storey stuccoed adobe/woodframe Colonial Revival (Late Transitional), square plan, cross-hipped corrugated sheet-metal roof over shakes, 10ft ceilings, symmetrical west front central door flanked by 1/1 windows, full-width 6.5ft front porch (concrete deck, 4in wood posts, hipped roof, no balustrade), rear kitchen/bath lean-to conversion.
MATCH: nearest footprint 14.9m, score 25.1, margin only 2.5 over neighbour; assumptive match, identity_held. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u along longest footprint edge at 178.8deg, modelled rect fractions (0.03, 0.97, 0.03, 0.97) of footprint extents; openings on modelled walls only.
No procedural generator; explicit dimensions/features from nomination text/photos viewed in cache-az4-1."""
import math, sys
from pathlib import Path
REF="04000485"; NAME="Brockway, Dr. George M. and Esther A., House"; GERS="7ae9b3e9-04b3-4c98-8b0e-d52785ebf009"
ANG=178.83; EAVE=3.4; TOTAL=5.3
WALL=[0.88, 0.81, 0.69, 1]; ROOF=[0.62, 0.63, 0.64, 1]; ACCENT=[0.3, 0.24, 0.18, 1]; TEXTURE="stucco"
ANCHOR=(-111.39100905,33.02885915)
FOOTPRINTS=[{'gersId': '7ae9b3e9-04b3-4c98-8b0e-d52785ebf009', 'version': 4, 'outline': [[-111.3909152, 33.0289115], [-111.3911002, 33.0289147], [-111.3911029, 33.0288068], [-111.3909179, 33.0288036], [-111.3909152, 33.0289115]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000098e02fc104d95bc0397d3d5fb3834040611d22c907d95bc0d46f157ab3834040bb3775d407d95bc082f3f3f0af834040f2fa82cc04d95bc0e8001cd6af83404098e02fc104d95bc0397d3d5fb3834040",-111.39100905,33.02885915)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=(-8.64, 8.64, -5.96, 5.96)
a=U0+(U1-U0)*0.03; b=U0+(U1-U0)*0.97; c=V0+(V1-V0)*0.03; d=V0+(V1-V0)*0.97
cx=(a+b)/2; cy=(c+d)/2; W=b-a; D=d-c
F=((a,d),(b,d)); Bk=((b,c),(a,c)); Lf=((a,c),(a,d)); Rt=((b,d),(b,c))
F2=F; B2=Bk; L2=Lf; R2=Rt
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 5 fix: documented square plan modelled square (core+porch) centred in
    # the elongated assumptive footprint instead of stretching bays to fill it.
    hw=(d-c)/2  # half of footprint depth: total plan square
    x0,x1=cx-hw,cx+hw; pf=d-2.0  # porch front wall of core
    s.walls(x0,x1,c,pf,0,EAVE); s.roof_hip(x0,x1,c,pf,EAVE,TOTAL,inset=2.9,over=0.42)
    s.box(x0,x1,pf,d,0,0.22,mat='trim')  # porch deck
    front=((x0,pf),(x1,pf))
    s.win(front,0.5,1.05,0.15,2.55,'door')
    for t in (0.20,0.80): s.win(front,t,1.05,0.95,2.65)
    for t in (0.30,0.65):
        s.win(((x0,pf),(x0,c)),t,1.0,0.95,2.6); s.win(((x1,c),(x1,pf)),t,1.0,0.95,2.6)
    # rear lean-to conversion: distinct low volume + shed roof + rear openings
    s.walls(x0+0.6,x1-0.6,c-0.02,c+1.7,0,2.55,mat='trim',sides='S')
    s.roof_shed_v(x0+0.4,x1-0.4,c-0.15,c+1.85,2.55,3.05,over=0.12,mat='roof')
    for t in (0.30,0.70): s.win(((x1-0.6,c-0.02),(x0+0.6,c-0.02)),t,0.95,0.95,2.3)
    # full-width (of square core) hipped porch, clearly below main eave, 6 posts
    s.roof_hip(x0-0.08,x1+0.08,pf-0.05,d+0.12,2.72,3.38,inset=1.15,over=0.22)
    for i in range(6):
        u=x0+0.35+(x1-x0-0.7)*i/5; s.column(u,d-0.30,0.22,2.74,0.07,mat='trim')
    s.box(x0,x1,d-0.42,d-0.18,2.55,2.74,mat='trim')  # porch beam
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.4m/total 5.3m from nomination storeys/ceilings + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
