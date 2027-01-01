#!/usr/bin/env python3
"""Masonic Temple (80003251), 301 Court St., Atoka.
Evidence: Section 7 read; Photos PDF viewed (NE exterior, rear oblique). Three-storey red-brick Masonic Temple approx 51x95ft NE corner Court/Pennsylvania, brick pilasters, decorative cornice enclosing marble slab with masonic emblem/'Masonic Temple' (lettering not modelled), art-nouveau stained-glass third-storey front windows, symmetrical 2nd/3rd windows, marble inlays south facade between floors, front plate glass + two entries, west plate window/half windows/two entries, later aluminium storefront/awning south, west windows bricked.
MATCH: score 90 point-in 2645m2 merged block; documented 15.5x29m modelled as sub-block at NRHP point, merged mass excluded, identity_held. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at -16deg, u -2.0..13.5m, v -24.0..5.0m (F=+v face, Bk=-v, Lf=-u, Rt=+u).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="80003251"; NAME='Masonic Temple'; GERS="0ef4d286-40cf-4000-aab4-3b4c62f257a7"
ANG=-16; EAVE=11.4; TOTAL=12.4
U0=-2.0; U1=13.5; V0=-24.0; V1=5.0
WALL=[0.46, 0.24, 0.17, 1]; ROOF=[0.32, 0.3, 0.29, 1]; ACCENT=[0.15, 0.19, 0.24, 1]; TEXTURE="brick"
ANCHOR=(-96.12499987,34.38549283)
FOOTPRINTS=[{'gersId': '0ef4d286-40cf-4000-aab4-3b4c62f257a7', 'version': 2, 'outline': [[-96.1246641, 34.3851841], [-96.1246104, 34.3851908], [-96.1245092, 34.3854784], [-96.1246667, 34.3855161], [-96.1246909, 34.3854874], [-96.125115, 34.3856118], [-96.1251419, 34.3855494], [-96.1253318, 34.3856051], [-96.1253073, 34.3856619], [-96.1254254, 34.3856965], [-96.1255359, 34.3854396], [-96.1246641, 34.3851841]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000c0000000f1f227ffa0758c037386cb64d314140742fe69df90758c02b5ca0ee4d31414046836ff5f70758c03ea8305b573141409ed9098afa0758c06dca709758314140f7668aeffa0758c09202b0a6573141404c4f58e2010858c0d1f93aba5b314140fff62b53020858c008ffc7ae593141408689ab6f050858c0ddd506825b314140cedce808050858c018e87f5e5d3141409dc541f8060858c041d7be805e314140553ebac7080858c0aa4ab615563141400f1f227ffa0758c037386cb64d314140",-96.12499987,34.38549283)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V1),(U0,V0)); Rt=((U1,V0),(U1,V1))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.box(U0,U1,V0,V1,EAVE,EAVE+0.25,mat='roof')  # flat roof
    
    # Stage 2: openings/features
    # Stage 5 fix: symmetrical 2nd/3rd windows, stained-glass top floor, pilasters, marble inlays
    for i in range(5):
        t=(i+0.5)/5
        s.win(Bk,t,1.15,4.35,6.9)
        s.win(Bk,t,1.15,7.95,10.75,'arch')  # art-nouveau stained glass, 3rd storey
        s.win(Bk,t,1.5,7.55,7.9,mat='trim')  # marble inlay between floors
    for i in range(6):
        u=U0+i*(U1-U0)/5; s.box(u-0.28,u+0.28,V0-0.24,V0,0,11.4,mat='wall')  # pilasters
    s.win(Bk,0.3,1.45,0.1,3.65,'door'); s.win(Bk,0.72,1.45,0.1,3.65,'door')  # two entries
    for z in (4.35,7.95):
        for t in (0.15,0.35,0.55,0.75,0.92):
            s.win(Lf,t,1.1,z,z+2.55); s.win(Rt,t,1.1,z,z+2.55)
    s.win(Lf,0.5,2.6,0.4,3.6); s.win(Lf,0.18,1.35,0.1,3.6,'door'); s.win(Lf,0.84,1.35,0.1,3.6,'door')
    s.brackets(Bk,11.25,n=10)  # decorative cornice dentils
    # Stage 3: materials/refinement
    for t in (0.14,0.5,0.86): s.win(Bk,t,2.8,0.4,3.6)  # plate glass front
    s.box(U0,U1,V0-1.4,V0,3.7,3.95,mat='accent')  # aluminium awning
    s.band(U0,U1,V0,V1,11.4,12.35,mat='wall',off=0.11)  # decorative cornice
    s.box(2.0,9.5,V0-0.25,V0,10.9,11.4,mat='trim')  # marble emblem slab (no lettering)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 11.4m/total 12.4m from nomination form + photo proportion.",photo_credit="NRHP nomination Text/Photos PDF (cache-ok4-3)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
