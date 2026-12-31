#!/usr/bin/env python3
"""Withers Log House (00000341), 344 Wassou, Crystal Bay.
Evidence read/viewed: 1931 1.5-story log house, steep main side gable crossed by lower gables (cruciform roofline), wood-shingle gable ends, composition shingles, grouped six-light casements, stone chimney/fireplace, porch to lake. Photo1 steep crossed gables viewed NE.
MATCH: Top bd6b2db6 score16.2 dist23.8m area280m2 assumptive <=25m; footprint larger than house (terraces/merged), main block modelled inside it, flagged.
Frame: u at 26deg from east, u -9..9m, v -6..6m, front +v unless body notes otherwise.
Anchor = footprint ring vertex-mean (-120.00254377391305, 39.23651210869565), never the NRHP point.
No arguments; writes candidate.gltf beside itself. No generator, no photo textures.
Stage-5 fix round applied against independent judge HELD verdict (stage-3 mean 2.50); pending independent re-judge. Fix agent ce97b4f7-250e-442e-b7aa-ee16cf143927.
"""
import math, sys
from pathlib import Path
REF="00000341"; NAME='Withers Log House'; GERS="bd6b2db6-1928-40fd-b03f-5d8a1eb45b4c"
ANG=26; EAVE=3.9; TOTAL=7.8
U0,U1,V0,V1=-7.2,7.2,-4.8,4.8
WALL=[0.32, 0.2, 0.11, 1]; ROOF=[0.38, 0.32, 0.26, 1]; ACCENT=[0.55, 0.5, 0.44, 1]; TEXTURE="clapboard"  # horizontal courses read as log joints; palette is log/shingle/stone
ANCHOR=(-120.00254377391305,39.23651210869565)
FOOTPRINTS=[
 {'gersId': 'bd6b2db6-1928-40fd-b03f-5d8a1eb45b4c', 'version': 2, 'outline': [[-120.0025438, 39.236567], [-120.0025519, 39.2365681], [-120.0025536, 39.2365708], [-120.0026461, 39.2365353], [-120.0026385, 39.2365234], [-120.0026649, 39.2365133], [-120.0026479, 39.2364864], [-120.0027216, 39.2364582], [-120.0026794, 39.2363915], [-120.0025926, 39.2364248], [-120.0025884, 39.2364181], [-120.0024802, 39.2364596], [-120.0024872, 39.2364708], [-120.0024308, 39.2364924], [-120.0024346, 39.2364985], [-120.002411, 39.2365075], [-120.0024328, 39.2365419], [-120.0024568, 39.2365327], [-120.0024768, 39.2365642], [-120.0024961, 39.2365568], [-120.0025038, 39.236569], [-120.0025306, 39.2365588], [-120.0025374, 39.2365694], [-120.0025438, 39.236567]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000018000000af7378ad29005ec00b28d4d3479e4340bbc271cf29005ec070630edd479e43402c1f93d629005ec02398b4f3479e4340913d8c5a2b005ec0beece8c9469e434079cdab3a2b005ec08fde1566469e4340379666a92b005ec0d6485c11469e4340ccf918622b005ec071f9b42f459e43408abf37972c005ec07eef2543449e4340ded737e62b005ec0b5c6a013429e43408b0d277a2a005ec04ffbf72a439e4340555689682a005ec05bd7c3f2429e4340cd78b6a228005ec0a269e44e449e434027aa12c028005ec0bf3ad8ac449e434033a083d327005ec054e00962459e43403fd873e327005ec0cb863595459e4340a489778027005ec01ee1b4e0459e4340031ce7db27005ec01d514601479e4340c8e9904028005ec0a07719b4469e4340ebbf739428005ec0c33357bc479e434086f766e528005ec0bed2437e479e434068c7b20529005ec0ac1f9be4479e4340500f1b7629005ec05eca0a8f479e43401481a09229005ec0ff1df6e7479e4340af7378ad29005ec00b28d4d3479e4340",*ANCHOR)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # stage-5: house shrunk inside terrace/merged footprint; taller log walls
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_gable(U0,U1,V0,V1,EAVE,TOTAL,axis='u',over=.5,gable='roof')
    s.walls(-2.7,2.7,V0-.9,V1+.9,0,EAVE-.25,sides='NESW')
    s.roof_gable(-2.7,2.7,V0-.9,V1+.9,EAVE-.25,TOTAL-.9,axis='v',over=.45,gable='roof')
    for h in (.65,1.2,1.75,2.3,2.85,3.4):  # log-course joints
        s.band(U0,U1,V0,V1,h,h+.07,mat='roof',off=.035)
    for u in (-5.7,-4.85,-4.0,4.0,4.85,5.7):  # grouped six-light casements
        s.win(F,(u-U0)/(U1-U0),.62,1.15,2.95)
    s.win(F,.5,1.1,.1,2.7,'door')
    for u in (-5.2,-4.35,4.35,5.2): s.win(Bk,(U1-u)/(U1-U0),.62,1.15,2.95)
    for seg in (Lf,Rt):
        s.win(seg,.35,.85,1.15,2.95); s.win(seg,.65,.85,1.15,2.95); s.win(seg,.5,.7,4.7,6.0)
    s.box(4.15,5.55,-.75,.75,0,3.2,mat='accent'); s.box(4.35,5.35,-.6,.6,3.2,5.6,mat='accent')
    s.box(4.5,5.2,-.45,.45,5.6,8.35,mat='accent'); s.box(4.38,5.32,-.57,.57,8.2,8.45,mat='trim')
    s.box(-5.2,5.2,V1,V1+1.7,0,.35,mat='accent'); s.roof_shed_v(-5.2,5.2,V1,V1+1.7,3.35,2.95,over=.22)
    for u in (-5.0,-2.5,2.5,5.0): s.column(u,V1+1.5,.35,2.95,.10)
    s.rail(((-5.1,V1+1.58),(-1.1,V1+1.58)),.35,1.15,n=10); s.rail(((1.1,V1+1.58),(5.1,V1+1.58)),.35,1.15,n=10)
    s.steps(((-1.1,V1+1.7),(1.1,V1+1.7)),.5,w=1.9,top=.35,n=2)
    s.band(U0,U1,V0,V1,0,.55,mat='accent',off=.06)  # stone foundation
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Eave 3.4m/total 8.2m from nomination form, photo proportion and Overture height 4.933746337890625.",
 photo_credit="NRHP nomination Photos PDF / substitute source in README")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",
          extras={"held":True,"heldReason":"stage-5 fix applied; pending independent re-judge (stage-3 HELD mean 2.50)"}))
if __name__=="__main__":
    main()
