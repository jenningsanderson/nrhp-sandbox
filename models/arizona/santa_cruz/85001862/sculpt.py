#!/usr/bin/env python3
"""Mediterranean Style House (85001862), 124 Walnut, Nogales.
Evidence: NPS nomination Text (Section 7/form) read + Photos PDF viewed, cache-az2-1. 1917-30 1-story Mediterranean brick house 50x35ft, rusticated stucco, flat built-up roof, multiple arched/undulated parapet, Mission casements, trefoil arched main opening, recessed offset entry porch with compressed elliptical arch + Spanish clay tile, floral plaster relief; photo viewed.
MATCH: GERS b74fbd30-902d-46de-8245-4ff26ec2708c v1 score 90.0 dist 0.0m area 166.2m2 margin 57.6; ['point-in-footprint', 'dist 0.0m']. Anchor=footprint ring vertex-mean, never NRHP point [-110.94109157499997, 31.338567665000028].
Frame: u front width 15.5m at 56.6deg, v depth 10.5m, front +v, centre offset (0,0). No generator; explicit dimensions."""
import math, sys
from pathlib import Path
REF="85001862"; NAME='Mediterranean Style House'; GERS="b74fbd30-902d-46de-8245-4ff26ec2708c"
ANG=56.6; EAVE=3.6; TOTAL=4.4; W=15.5; D=10.5; CU=0; CV=0
WALL=[0.88, 0.82, 0.72, 1]; ROOF=[0.62, 0.32, 0.22, 1]; ACCENT=[0.3, 0.25, 0.2, 1]; TEXTURE="stucco"
ANCHOR=(-110.94109817,31.33852987)
FOOTPRINTS=[{'gersId': 'b74fbd30-902d-46de-8245-4ff26ec2708c', 'version': 1, 'outline': [[-110.9410075, 31.3385773], [-110.9411018, 31.3386299], [-110.9411999, 31.3385017], [-110.9411256, 31.3384603], [-110.9410871, 31.3385106], [-110.9410671, 31.3384994], [-110.9410075, 31.3385773]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000070000009b72857739bc5bc001ab7e00ad563f403b4d0b033bbc5bc0a0f2f972b0563f40e75f819e3cbc5bc0f123230ca8563f406b5bde663bbc5bc08e7e8f55a5563f40004c63c53abc5bc06e5974a1a8563f40dc7580713abc5bc033b78ce5a7563f409b72857739bc5bc001ab7e00ad563f40",-110.94109817,31.33852987)
T,_th=uv_transform(ANG)
U0=CU-W/2; U1=CU+W/2; V0=CV-D/2; V1=CV+D/2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(U0,U1,V0,V1,0,EAVE)
    # stage-5: flat built-up roof (dark accent) behind parapet; red tile only on entry porch
    s.box(U0+0.15,U1-0.15,V0+0.15,V1-0.15,EAVE-0.12,EAVE+0.02,mat='accent')
    s.band(U0,U1,V0,V1,EAVE-0.2,EAVE+0.55,mat='wall',off=0.09)
    # openings on modelled walls (segments F/Bk/Lf/Rt are modelled rect, not footprint bbox)
    s.win(F,.3,2.4,0.7,2.9,'arch'); s.win(F,.62,1.0,1.0,2.7,'arch'); s.win(F,.85,1.0,1.0,2.7,'arch')
    s.win(F,.48,1.1,0.15,2.7,'door')
    for t in (.3,.65): s.win(Lf,t,0.9,1.0,2.6,'arch'); s.win(Rt,t,0.9,1.0,2.6)
    for t in (.3,.6): s.win(Bk,t,0.9,1.0,2.6)
    # features/materials refinement
    s.roof_shed_v(U0+W*.36,U0+W*.60,V1-0.1,V1+1.5,3.25,2.95,over=0.12,mat='roof')
    s.column(U0+W*.4,V1+1.35,0,2.95,0.14); s.column(U0+W*.56,V1+1.35,0,2.95,0.14)
    s.win(((U0+W*.38,V1+1.5),(U0+W*.58,V1+1.5)),.5,1.6,0.2,2.9,'arch')
    # undulated/arched parapet: alternating raised arched blocks along front and sides
    for i,u in enumerate([U0+1.2,U0+3.4,U0+5.6,U0+7.8,U0+10.0,U0+12.2,U0+14.3]):
        top=EAVE+(0.95 if i%2==0 else 0.65)
        s.box(u-0.85,u+0.85,V1-0.12,V1+0.16,EAVE+0.35,top,mat='wall')
        s.win(((u-0.85,V1+0.16),(u+0.85,V1+0.16)),.5,0.8,EAVE+0.42,top-0.05,'arch',mat='trim')
    for v in (V0+2.0,V0+5.0,V0+8.0):
        s.box(U0-0.16,U0+0.12,v-0.8,v+0.8,EAVE+0.35,EAVE+0.85,mat='wall')
        s.box(U1-0.12,U1+0.16,v-0.8,v+0.8,EAVE+0.35,EAVE+0.85,mat='wall')
    # trefoil main opening: three lobes over the large front arch + floral relief discs
    for dt in (-0.055,0,0.055): s.win(F,.3+dt,0.62,2.55,3.35,'arch')
    for t in (.46,.72): s.win(F,t,0.55,2.85,3.4,'disc',mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.6m/total 4.4m from nomination form/photo proportion"+(" and Overture height" if False else "")+"; inference flagged in README.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
