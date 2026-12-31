#!/usr/bin/env python3
"""Hodgeman County Courthouse (02000429), 500 Main St., Jetmore.
Evidence: 1929 3.5-story Second Renaissance Revival, gray brick + Carthage granite, 80ft N-S x 68ft E-W, 43.5ft to roofline +2-3ft parapet, green terra-cotta tile parapet coping/diamond belt, dentiled cornice, rusticated granite base, west front 3 arched entrances, 6 pilasters, HODGEMAN COUNTY bronze letters (band modelled, lettering not), elongated center windows, granite lintels/sills, raised granite porch/balustrade, NE gray-brick chimney, south recessed entrance. Photos 1,3 viewed (west/east).
MATCH: REJECT nearest 70cd83cd (51.7m2, 7.2m square, dist3.8, score36.2): far too small for documented 80x68ft courthouse. Chosen 87c73c89 504.6m2 20.7x24.3m = 68x80ft exactly, dist17.4 score22.6, height8.3 (understates 13.3m documented). Size convergence decisive; identity confident despite score<34.
Frame: u at 90deg, U -12.13..12.13, V -10.35..10.35 from footprint outline; anchor=ring vertex-mean, never NRHP point.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="02000429"; NAME='Hodgeman County Courthouse'; GERS="87c73c89-0806-4f63-8026-0ee7ed063ca4"
ANG=90; EAVE=13.3; TOTAL=14.1
U0=-12.13; U1=12.13; V0=-10.35; V1=10.35; W=U1-U0; D=V1-V0
WALL=[0.62, 0.6, 0.56, 1]; ROOF=[0.24, 0.42, 0.37, 1]; ACCENT=[0.18, 0.34, 0.31, 1]; TEXTURE="brick"
ANCHOR=(-99.89319689999999,38.08411555)
FOOTPRINTS=[{'gersId': '87c73c89-0806-4f63-8026-0ee7ed063ca4', 'version': 2, 'outline': [[-99.8930788, 38.0842253], [-99.893315, 38.0842253], [-99.893315, 38.0840058], [-99.8930788, 38.0840058], [-99.8930788, 38.0842253]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000000fb0fb3328f958c0767f06e5c70a4340ae81ad122cf958c0767f06e5c70a4340ae81ad122cf958c050d6b9b3c00a43400fb0fb3328f958c050d6b9b3c00a43400fb0fb3328f958c0767f06e5c70a4340",-99.89319689999999,38.08411555)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1 massing
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.box(U0+0.4,U1-0.4,V0+0.4,V1-0.4,EAVE,EAVE+0.35,mat='roof')
    # Stage 2 openings
    F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
    for t in (0.42,0.5,0.58): s.win(F,t,1.5,0.4,3.1,'arch')
    for t in (0.08,0.17,0.83,0.92):
        s.win(F,t,1.25,0.7,2.9); s.win(F,t,1.25,3.7,6.6); s.win(F,t,1.25,7.6,10.3); s.win(F,t,1.2,11.3,12.7)
    for t in (0.34,0.42,0.5,0.58,0.66):
        s.win(F,t,1.15,3.7,6.2); s.win(F,t,1.15,6.5,10.6); s.win(F,t,1.15,11.3,12.7)
    for seg in (Lf,Rt):
        for t in (0.12,0.28,0.44,0.6,0.76,0.9):
            s.win(seg,t,1.2,0.7,2.9); s.win(seg,t,1.2,3.7,6.6); s.win(seg,t,1.2,7.6,10.3); s.win(seg,t,1.15,11.3,12.7)
    for t in (0.1,0.24,0.38,0.52,0.66,0.8,0.92):
        s.win(Bk,t,1.2,3.7,6.6); s.win(Bk,t,1.2,7.6,10.3); s.win(Bk,t,1.15,11.3,12.7)
    s.win(Bk,0.5,1.1,0.2,2.7,'door'); s.win(Lf,0.5,1.1,0.2,2.7,'arch')
    # Stage 3 refinement
    s.band(U0,U1,V0,V1,0,3.25,mat='trim',off=0.09)
    s.band(U0,U1,V0,V1,10.85,11.15,mat='trim',off=0.12)
    s.band(U0,U1,V0,V1,13.05,13.75,mat='roof',off=0.14)
    for u in (-6.2,-3.7,-1.25,1.25,3.7,6.2): s.box(u-0.32,u+0.32,V1,V1+0.22,3.4,10.85,mat='trim')
    s.box(-5.2,5.2,V1,V1+0.16,10.55,10.95,mat='accent')
    s.box(-4.6,4.6,V1,V1+1.5,0,0.55,mat='trim'); s.steps(F,0.5,w=5.5,top=0.55,n=3)
    s.rail(((-4.6,V1+1.45),(-1.6,V1+1.45)),0.55,1.35,n=7); s.rail(((1.6,V1+1.45),(4.6,V1+1.45)),0.55,1.35,n=7)
    s.chimney(U1-1.4,V0+1.2,12.5,16.2,1.15)
    s.column(7.5,V1+2.2,0,13.5,0.05,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 13.3m/total 14.1m from nomination dimensions/photo proportion; Overture height 8.295612335205078 not relied on.",photo_credit="NRHP nomination text/photos")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
