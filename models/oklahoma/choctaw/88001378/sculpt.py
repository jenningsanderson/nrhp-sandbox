#!/usr/bin/env python3
"""Hugo Armory (88001378), Jefferson and Third Sts., Hugo.
Evidence read/viewed: NPS nomination Text Section 7/description + Photos PDF (cache-ok3-2). 1936 WPA Hugo Armory, single story rectangular 140x96 ft, untooled uncoursed multicolour native sandstone, 18-in walls; high-ceiling portion arched roof, other section flat roof, both parapets; pilasters at corners/doorways, hint of Art Deco. Photo viewed: massive stone arched end wall, long side elevation.
MATCH: Score 34.1 dist 5.9 m area 1468 m2, margin over 300 m2 neighbour; bbox 38x43 m vs documented 42.7x29.3 m rotated/merged parapet footprint, identity confident, footprint oversize flagged.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at -1.4deg, u -19.8..18.4 m, v -23.7..18.8 m; F=+v Bk=-v Lf=-u Rt=+u.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="88001378"; NAME="Hugo Armory"; GERS="35686ed8-78bf-4b2b-b5f0-b4f83c86ab46"
ANG=-1.39; EAVE=5.2; TOTAL=8.6; W=38.2; D=42.5
U0=-19.82; U1=18.39; V0=-23.68; V1=18.83
WALL=[0.52, 0.42, 0.34, 1]; ROOF=[0.38, 0.36, 0.34, 1]; ACCENT=[0.25, 0.24, 0.23, 1]; TEXTURE="stone"
ANCHOR=(-95.51045113,34.00842179)
FOOTPRINTS=[
 {'gersId': '35686ed8-78bf-4b2b-b5f0-b4f83c86ab46', 'version': 4, 'outline': [[-95.5105982, 34.0084472], [-95.5106652, 34.0084486], [-95.5106721, 34.008212], [-95.5102583, 34.0082036], [-95.5102513, 34.0084392], [-95.5102872, 34.0084399], [-95.5102829, 34.0085888], [-95.5105938, 34.008595], [-95.5105982, 34.0084472]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000609912a4ade057c013df3fcc14014140244d17bdaee057c03759fed714014140b21e08daaee057c0a6b73f170d014140cec06d12a8e057c0d0dac8d00c014140748f11f5a7e057c0900024891401414050e4a48ba8e057c0a23d038f1401414051cd9b79a8e057c0528e13701901414095229e91ade057c05ef415a419014140609912a4ade057c013df3fcc14014140",-95.51045113,34.00842179)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V1),(U0,V0)); Rt=((U1,V0),(U1,V1))
def build():
    # Stage 5 fix: modelled at documented 140x96 ft inside the oversize
    # footprint; faceted barrel roof over drill hall, flat parapeted section,
    # massive arched stone end wall, long-side windows/pilasters.
    s=UVSculptor(PTS,T,_th)
    A,B=-15.35,13.95
    C,D=V0,V1
    J=6.0
    Lf1=((A,D),(A,C)); Rt1=((B,C),(B,D)); EndF=((A,D),(B,D)); EndB=((B,C),(A,C))
    s.walls(A,B,C,J,0,5.2); s.walls(A,B,J,D,0,5.6)
    prof=[(A,5.2),(A+4.9,7.15),(A+9.8,8.25),((A+B)/2,8.6),(B-9.8,8.25),(B-4.9,7.15),(B,5.2)]
    for (u0,h0),(u1,h1) in zip(prof,prof[1:]):
        s.roof_shed_u(u0,u1,C,J,h0,h1,over=0.06)
    for v in (C,J):
        for (u0,h0),(u1,h1) in zip(prof,prof[1:]):
            s.seg((u0,v),(u1,v),5.2,min(h0,h1),mat='wall')
            s.box(u0,u1,v-0.14,v+0.14,min(h0,h1),max(h0,h1),mat='wall')
    s.box(A,B,J,D,5.6,5.95,mat='roof')
    s.band(A,B,J,D,5.6,6.25,mat='wall',off=0.1)
    s.band(A,B,C,J,4.9,5.2,mat='trim',off=0.09)
    for t in [i/10 for i in range(1,10)]:
        s.win(Lf1,t,0.85,1.6,4.4); s.win(Rt1,t,0.85,1.6,4.4)
    s.win(EndF,0.5,1.9,0.15,3.5,'door'); s.win(EndB,0.5,1.9,0.15,3.5,'door')
    s.win(EndF,0.22,0.85,1.6,4.4); s.win(EndF,0.78,0.85,1.6,4.4)
    s.win(EndB,0.5,1.1,5.9,7.6,'arch')
    for v in [C+2.1+i*4.25 for i in range(10)]:
        s.box(A-0.3,A+0.3,v-0.45,v+0.45,0,5.5,mat='wall')
        s.box(B-0.3,B+0.3,v-0.45,v+0.45,0,5.5,mat='wall')
    s.box(-3.4,2.0,D-0.25,D+0.25,5.95,6.7,mat='wall')
    s.box(-2.2,0.8,D-0.25,D+0.25,6.7,7.35,mat='wall')
    s.steps(EndF,0.5,w=2.8,top=0.35,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.2m/total 8.6m from nomination description + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
