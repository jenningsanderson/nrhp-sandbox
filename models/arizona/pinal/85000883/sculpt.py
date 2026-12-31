#!/usr/bin/env python3
"""Cruz Trading Post (85000883), 200 W. Main St., Casa Grande.
Evidence: Cruz Trading Post: stuccoed adobe rectangular, one storey front stepping to two-storey rear addition, Pueblo Revival projecting vigas flat roof stepped parapets, lower arcade full front width rounded openings stepped parapet, infilled smaller entry + glass-block/plywood front window symmetrical, rear upper double-hung windows equally placed, random other openings; lot 25ft on Main x 100.5ft.
MATCH: point-in-footprint score 90 but 829m2 footprint is merged downtown block; narrow 25x100ft trading-post portion modelled within footprint only; identity_held merged. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u along longest footprint edge at -124.6deg, modelled rect fractions (0.36, 0.64, 0.02, 0.98) of footprint extents; openings on modelled walls only.
No procedural generator; explicit dimensions/features from nomination text/photos viewed in cache-az4-1."""
import math, sys
from pathlib import Path
REF="85000883"; NAME="Cruz Trading Post"; GERS="86d913b4-1329-4b4c-bb09-9535b260ec61"
ANG=-124.60; EAVE=3.7; TOTAL=7.5
WALL=[0.91, 0.86, 0.76, 1]; ROOF=[0.48, 0.4, 0.32, 1]; ACCENT=[0.34, 0.27, 0.2, 1]; TEXTURE="stucco"
ANCHOR=(-111.75578830,32.87664055)
FOOTPRINTS=[{'gersId': '86d913b4-1329-4b4c-bb09-9535b260ec61', 'version': 1, 'outline': [[-111.7558263, 32.8768213], [-111.7560027, 32.876605], [-111.7557503, 32.8764598], [-111.7555739, 32.8766761], [-111.7558263, 32.8768213]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000003afd45755ff05bc0d6f72bae3b704040030c265962f05bc04a41b797347040404d9c81365ef05bc01da1b0d52f704040848da1525bf05bc0a85725ec367040403afd45755ff05bc0d6f72bae3b704040",-111.75578830,32.87664055)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=(-14.62, 14.62, -14.27, 14.27)
a=U0+(U1-U0)*0.36; b=U0+(U1-U0)*0.64; c=V0+(V1-V0)*0.02; d=V0+(V1-V0)*0.98
cx=(a+b)/2; cy=(c+d)/2; W=b-a; D=d-c
F=((a,d),(b,d)); Bk=((b,c),(a,c)); Lf=((a,c),(a,d)); Rt=((b,d),(b,c))
F2=F; B2=Bk; L2=Lf; R2=Rt
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 5 fix: projecting vigas at readable scale, true stepped parapets
    # in silhouette (arcade + rear block), openings on modelled wall segments.
    ym=cy-1.0; yf=d-1.8
    s.walls(a,b,ym,yf,0,EAVE); s.walls(a,b,c,ym,0,6.6)
    s.box(a+0.2,b-0.2,ym+0.2,yf-0.2,EAVE-0.15,EAVE+0.02,mat='roof')
    s.box(a+0.2,b-0.2,c+0.2,ym-0.2,6.45,6.62,mat='roof')
    s.box(a,b,yf,d,0,0.2,mat='trim')
    s.win(((a,yf),(b,yf)),0.32,1.05,0.15,2.7,'door'); s.win(((a,yf),(b,yf)),0.68,1.25,0.9,2.7)
    for t in (0.25,0.5,0.75):
        s.win(((a,ym),(b,ym)),t,1.0,4.15,5.95)        # upper front of rear block
        s.win(((b,c),(a,c)),t,1.0,4.15,5.95)
        s.win(((a,ym),(a,c)),t,1.0,4.15,5.95); s.win(((b,c),(b,ym)),t,1.0,4.15,5.95)
    for t in (0.3,0.7):
        s.win(((a,yf),(a,ym)),t,0.95,0.9,2.6); s.win(((b,ym),(b,yf)),t,0.95,0.9,2.6)
    # arcade with stepped parapet silhouette
    s.box(a-0.1,b+0.1,yf-0.1,d+0.1,3.02,3.30,mat='roof')
    for u in (a+0.4,cx,b-0.4): s.box(u-0.42,u+0.42,d-0.5,d,0,3.05,mat='wall')
    for t in (0.18,0.5,0.82): s.win(((a,d),(b,d)),t,1.35,0.25,2.9,'arch')
    for hw,h in ((4.1,3.62),(2.9,3.94),(1.7,4.26)):
        s.box(cx-hw,cx+hw,d-0.28,d+0.06,h-0.34,h,mat='wall')
    # stepped parapets on rear block front and sides
    for hw,h in ((4.1,6.92),(2.9,7.22),(1.7,7.52)):
        s.box(cx-hw,cx+hw,ym-0.06,ym+0.28,h-0.34,h,mat='wall')
    for sgn in (-1,1):
        for i,(v0,v1,h) in enumerate(((c,ym-4.5,6.85),(ym-4.5,ym,7.15))):
            u=a if sgn<0 else b
            s.box(u-0.14,u+0.14,v0,v1,6.35,h,mat='wall')
    # projecting vigas: dark ends under arcade roof and rear parapet
    for i in range(7):
        u=a+0.65+(b-a-1.3)*i/6
        s.box(u-0.13,u+0.13,d-0.55,d+0.28,2.78,3.04,mat='accent')
        s.box(u-0.13,u+0.13,ym-0.28,ym+0.55,6.02,6.28,mat='accent')
    s.band(a,b,c,ym,6.35,6.62,mat='wall',off=0.1); s.band(a,b,ym,yf,3.5,3.82,mat='wall',off=0.1)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.7m/total 7.5m from nomination storeys/ceilings + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
