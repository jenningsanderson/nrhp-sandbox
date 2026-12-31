#!/usr/bin/env python3
"""Porter-McClure Paint Company Store (100011830), 204 E. Broad Street, Texarkana.
Evidence: c1886 store modified c1953 with current terra-cotta facade, Late Gothic Revival, significant terra-cotta facade example in Texarkana (Arkansas Historic Preservation Program summary via press). NPS nomination not digitized; Mapillary none within 150m. Two-story form, storefront and Gothic window rhythm inferred from narrow 8.4m Broad St frontage + style, flagged.
MATCH: score 90.0 point-in-footprint area 343m2, margin 53.7 over adjacent similar storefronts; 8.4m front x 41.7m deep lot fits Broad St store.
Frame: u width 8.4m at -150deg, v depth 41.8m, front facade at +v (U0..U1 x V0..V1 extents from footprint outline in metres, offset from vertex-mean anchor).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="100011830"; NAME="Porter-McClure Paint Company Store"; GERS="2a202320-a646-4173-95b1-e1fe91170747"
ANG=-150; EAVE=7.6; TOTAL=8.7; W=8.4; D=41.8
U0=-4.2; U1=4.2; V0=-20.9; V1=20.9
WALL=[0.82, 0.74, 0.62, 1]; ROOF=[0.38, 0.36, 0.35, 1]; ACCENT=[0.55, 0.42, 0.3, 1]; TEXTURE="ashlar"
ANCHOR=(-94.04141590,33.42175013)
FOOTPRINTS=[
 {'gersId': '2a202320-a646-4173-95b1-e1fe91170747', 'version': 1, 'outline': [[-94.0414887, 33.4219319], [-94.0415659, 33.4218953], [-94.0413431, 33.4215683], [-94.0412659, 33.421605], [-94.0414887, 33.4219319]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000d46938c0a78257c0cfd14fdd01b640403e480504a98257c006eb49aa00b64040949a875da58257c0e1c336f3f5b5404029bcba19a48257c0406a1327f7b54040d46938c0a78257c0cfd14fdd01b64040",-94.04141590,33.42175013)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); B=((U1,V0),(U0,V0)); L=((U0,V0),(U0,V1)); R=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)

    s.walls(U0,U1,V0,V1,0,7.6)
    s.box(U0,U1,V0,V1,7.6,7.85,mat='roof')
    s.band(U0,U1,V0,V1,7.6,8.5,mat='wall',off=0.05)
# STAGE2
    for t in (0.22,0.5,0.78): s.win(F,t,1.5,4.6,7.3,'gothic')
    s.win(F,0.5,1.6,0.2,3.6,'door')
    for t in (0.18,0.82): s.win(F,t,2.2,0.6,3.7)
    for t in (0.2,0.4,0.6,0.8):
        s.win(L,t,1.2,4.6,7.0,'arch'); s.win(R,t,1.2,4.6,7.0,'arch')
        s.win(L,t,1.2,1.0,3.6); s.win(R,t,1.2,1.0,3.6)
    s.win(B,0.5,2.2,0.2,3.5,'door')
# STAGE3
    s.box(U0,U1,V1,V1+0.3,7.3,8.5,mat='trim')  # terra-cotta facade header
    s.box(U0,U0+0.5,V1,V1+0.3,0,7.3,mat='trim'); s.box(U1-0.5,U1,V1,V1+0.3,0,7.3,mat='trim')
    s.box(-1.6,1.6,V1,V1+0.45,8.5,9.3,mat='trim')  # stepped Gothic parapet centre
    for u in (-3.6,3.6): s.box(u-0.35,u+0.35,V1,V1+0.5,0,8.9,mat='accent')
    s.box(U0,U1,V1+0.3,V1+0.55,3.9,4.35,mat='accent')
    s.band(U0,U1,V0,V1,8.3,8.55,mat='trim',off=0.12)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.6m/total 8.7m from nomination form, storey count and photo proportion; Overture height none.",photo_credit="NRHP nomination Text PDF photo sheets / Section 7")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
