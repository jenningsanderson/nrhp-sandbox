#!/usr/bin/env python3
"""Indian Citizen Building (79001984), 115 N. Ohio Ave., Atoka.
Evidence: Section 7 read; Photos PDF viewed (front facing west, oblique). Indian Citizen/Atoka Citizen-Democrat two-storey rectangular pointed red brick 25x60ft, adjoined both sides, front facade four arched windows above two large storefront windows, flat parapet roofline with corbelled cornice in photo.
MATCH: score 90 point-in 796m2 merged downtown block; documented 7.6x18.3m modelled as west-front sub-block at NRHP point, merged mass excluded, identity_held. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at -16deg, u -14.0..-6.4m, v -12.0..6.3m (F=+v face, Bk=-v, Lf=-u, Rt=+u).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="79001984"; NAME='Indian Citizen Building'; GERS="f09ca466-f7f0-4153-8261-d7087db7581b"
ANG=-16; EAVE=7.4; TOTAL=8.2
U0=-14.0; U1=-6.4; V0=-12.0; V1=6.3
WALL=[0.46, 0.24, 0.17, 1]; ROOF=[0.32, 0.3, 0.29, 1]; ACCENT=[0.15, 0.19, 0.24, 1]; TEXTURE="brick"
ANCHOR=(-96.12451251,34.38574112)
FOOTPRINTS=[{'gersId': 'f09ca466-f7f0-4153-8261-d7087db7581b', 'version': 4, 'outline': [[-96.1244032, 34.3856598], [-96.1243833, 34.3856552], [-96.1243042, 34.3858893], [-96.1245655, 34.3859494], [-96.1246203, 34.3857872], [-96.1245706, 34.3857757], [-96.1245879, 34.3857244], [-96.1246178, 34.3857312], [-96.1246469, 34.385645], [-96.1244254, 34.385594], [-96.1244032, 34.3856598]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b00000023e1d638f60758c0e230e24c5d314140ca6a5fe5f50758c024c44b265d31414059709a99f40758c02cb011d2643141406f2d93e1f80758c0967439ca66314140bc3a6cc7f90758c0939b977961314140c242f7f6f80758c0b78b1f19613141408cfe863ff90758c076a2c96a5f314140f7dfefbcf90758c0ff85d4a35f3141400fc3fd36fa0758c0d66ebbd05c314140acf2f395f60758c054c4e9245b31414023e1d638f60758c0e230e24c5d314140",-96.12451251,34.38574112)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V1),(U0,V0)); Rt=((U1,V0),(U1,V1))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.box(U0,U1,V0,V1,EAVE,EAVE+0.25,mat='roof')  # flat roof
    
    # Stage 2: openings/features
    # Stage 5 fix: four arched upper windows + corbelled cornice on west front
    for i in range(4): s.win(Lf,(i+0.5)/4,1.05,4.55,6.95,'arch')
    s.win(Lf,0.5,1.45,0.1,3.7,'door')
    s.brackets(Lf,7.25,n=9)  # corbelled cornice
    s.band(U0,U1,V0,V1,7.05,7.4,mat='trim',off=0.09)
    for seg in (F,Bk):
        for t in (0.3,0.7): s.win(seg,t,1.1,4.55,6.8,'arch')
    # Stage 3: materials/refinement
    for t in (0.22,0.78): s.win(Lf,t,2.6,0.4,3.7)  # storefronts W
    s.band(U0,U1,V0,V1,7.4,8.15,mat='wall',off=0.10)  # corbelled parapet
    for i in range(4): s.win(Rt,(i+0.5)/4,1.05,4.55,6.95,'arch'); s.win(Rt,(i+0.5)/4,1.7,0.4,3.6)  # rear windows (stage5)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.4m/total 8.2m from nomination form + photo proportion.",photo_credit="NRHP nomination Text/Photos PDF (cache-ok4-3)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
