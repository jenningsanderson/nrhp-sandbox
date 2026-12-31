#!/usr/bin/env python3
"""Douglass, James S. Melquides E., House (04000486), 850 S. Park St., Florence.
Evidence: 1874 one-storey stuccoed adobe, square plan, medium-pitched hipped galvanized corrugated sheet-metal roof, recessed 10ft porch wrapping north/east/south (summary; description says north/east/west) with 4x4 wood posts, concrete deck, low 16in stuccoed balustrade; symmetrical east front, central 3-panel door flanked by 6/6 windows; porch infill at rear corners.
MATCH: nearest footprint 10.0m score 30.0, margin 12 over larger neighbour; footprint smaller than documented 55x57ft incl. porch, so core+porch compressed to footprint; identity_held. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u along longest footprint edge at -90.3deg, modelled rect fractions (0.02, 0.98, 0.02, 0.98) of footprint extents; openings on modelled walls only.
No procedural generator; explicit dimensions/features from nomination text/photos viewed in cache-az4-1."""
import math, sys
from pathlib import Path
REF="04000486"; NAME="Douglass, James S. Melquides E., House"; GERS="199adac7-3391-4c0f-a118-b252d1c7c292"
ANG=-90.27; EAVE=3.1; TOTAL=5.4
WALL=[0.89, 0.83, 0.71, 1]; ROOF=[0.66, 0.67, 0.68, 1]; ACCENT=[0.32, 0.25, 0.18, 1]; TEXTURE="stucco"
ANCHOR=(-111.38299513,33.02423885)
FOOTPRINTS=[{'gersId': '199adac7-3391-4c0f-a118-b252d1c7c292', 'version': 4, 'outline': [[-111.3830545, 33.0241772], [-111.3829364, 33.0241768], [-111.3829358, 33.0243005], [-111.3830538, 33.0243009], [-111.3830545, 33.0241772]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000007b8505f783d85bc088a70d3d18834040ac9cac0782d85bc035a9b23918834040ed5d280582d85bc063635e471c834040f2e615f483d85bc0b661b94a1c8340407b8505f783d85bc088a70d3d18834040",-111.38299513,33.02423885)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=(-6.84, 6.84, -5.51, 5.51)
a=U0+(U1-U0)*0.02; b=U0+(U1-U0)*0.98; c=V0+(V1-V0)*0.02; d=V0+(V1-V0)*0.98
cx=(a+b)/2; cy=(c+d)/2; W=b-a; D=d-c
F=((a,d),(b,d)); Bk=((b,c),(a,c)); Lf=((a,c),(a,d)); Rt=((b,d),(b,c))
F2=F; B2=Bk; L2=Lf; R2=Rt
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 5 fix: deeper wrap porch (closer to documented 10 ft proportion),
    # steeper medium-pitch hip with smaller overhang, distinct rear infill.
    x0,x1=a+2.0,b-2.0; y0,y1=c+0.5,d-2.4  # core walls
    s.walls(x0,x1,y0,y1,0,EAVE); s.roof_hip(a,b,c,d,EAVE,TOTAL,inset=3.5,over=0.22)
    s.box(a,b,c,d,0,0.2,mat='trim')
    front=((x0,y1),(x1,y1))
    s.win(front,0.5,1.05,0.15,2.5,'door')
    for t in (0.18,0.82): s.win(front,t,1.05,0.9,2.55)
    for t in (0.32,0.68):
        s.win(((x0,y1),(x0,y0)),t,1.0,0.9,2.5); s.win(((x1,y0),(x1,y1)),t,1.0,0.9,2.5)
        s.win(((x1,y0),(x0,y0)),t,1.0,0.9,2.5)
    for u in (a+0.3,a+2.6,cx-1.4,cx+1.4,b-2.6,b-0.3): s.column(u,d-0.3,0.2,3.02,0.07,mat='trim')
    for v in (c+1.6,cy-0.6,y1-0.4):
        s.column(a+0.3,v,0.2,3.02,0.07,mat='trim'); s.column(b-0.3,v,0.2,3.02,0.07,mat='trim')
    s.walls(a,b,d-0.18,d,0.2,0.62,mat='wall',sides='N')
    s.walls(a,a+0.18,c,d,0.2,0.62,mat='wall',sides='W')
    s.walls(b-0.18,b,c,d,0.2,0.62,mat='wall',sides='E')
    s.box(a,b,d-0.24,d+0.04,0.62,0.72,mat='trim')  # balustrade cap
    # rear-corner porch infill, differentiated material + windows on infill walls
    s.box(a,x0,c,y0+1.5,0.2,2.85,mat='trim'); s.box(x1,b,c,y0+1.5,0.2,2.85,mat='trim')
    s.win(((a,c),(a,y0+1.5)),0.5,0.9,0.95,2.45); s.win(((b,y0+1.5),(b,c)),0.5,0.9,0.95,2.45)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.1m/total 5.4m from nomination storeys/ceilings + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
