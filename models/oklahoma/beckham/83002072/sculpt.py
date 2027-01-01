#!/usr/bin/env python3
"""Hedlund Motor Company Building (83002072), 206 S. Main, Elk City.
Evidence read/viewed: 1918 Mission Revival Hedlund Motor Co., 47ft N-S x 142ft E-W, one and two story, stucco with tile decoration. West facade two 10x10ft glass show windows, transoms stuccoed with decorative brows, curvilinear niche above each under bracketed red clay tile projection, centre arched entry with gable canopy (photo), pseudo-Indian tile horizontal line below second-floor brackets with vertical accents, curvilinear parapet emphasised at corners/centres. North facade similar show window + minor entrance west, long one-story element east with 9 metal hopper windows, tile spots between mullions and coping. Photo 1 front looking east viewed.
MATCH: score 36.5, dist 3.5m, area 328.4m2; 42.5m length matches 142ft, but strip is only 7.7m wide vs documented 14.3m - footprint split, middle strip north is other half; model width spans both, split/merged flagged. 1950 south/east addition excluded.
Frame: u at -0.03deg from east, u -22.45..20.03m, v -4.64..3.1m about footprint ring vertex-mean anchor; never NRHP point.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="83002072"; NAME="Hedlund Motor Company Building"; GERS="11d3fc3b-b448-473b-857b-746c4218fcb5"
ANG=-0.03; EAVE=5.4; TOTAL=7.1; U0=-22.45; U1=20.03; V0=-4.64; V1=3.1; W=U1-U0; D=V1-V0
WALL=[0.84,0.76,0.62,1]; ROOF=[0.62, 0.26, 0.18, 1]; ACCENT=[0.3, 0.34, 0.36, 1]; TEXTURE="stucco"
ANCHOR=(-99.40446964,35.40977816)
FOOTPRINTS=[
 {'gersId': '11d3fc3b-b448-473b-857b-746c4218fcb5', 'version': 1, 'outline': [[-99.4042489, 35.4097361], [-99.4042489, 35.409806], [-99.4044163, 35.4098061], [-99.404717, 35.4098063], [-99.4047171, 35.4097363], [-99.4042489, 35.4097361]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000060000006a3cc736dfd958c0ccbe863b72b441406a3cc736dfd958c030dae38574b44140099ee7f4e1d958c0c499ba8674b44140a8c821e2e6d958c0ee18688874b4414072288de2e6d958c0f53d343d72b441406a3cc736dfd958c0ccbe863b72b44140",-99.40446964,35.40977816)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0,U0+13.5,V0,V0+14.3,0,6.2)
    s.walls(U0+13.5,U1,V0+6.2,V0+14.3,0,4.1)
    s.box(U0,U0+13.5,V0,V0+14.3,6.05,6.25,mat='roof')
    s.box(U0+13.5,U1,V0+6.2,V0+14.3,3.95,4.12,mat='roof')
    # Stage 2: openings/features
    s.win(Lf,0.5,1.7,0.1,3.2,'arch')
    seg=((U0,V0),(U0,V0+14.3))
    s.win(seg,0.20,3.0,0.55,3.55); s.win(seg,0.80,3.0,0.55,3.55)
    segN=((U0,V0+14.3),(U1,V0+14.3))
    s.win(segN,0.07,3.0,0.55,3.55); s.win(segN,0.16,1.1,0.1,2.8,'door')
    for i in range(9): s.win(segN,0.34+i*0.072,1.35,1.15,3.15)
    # Stage 3: materials/refinement
    s.box(U0-0.25,U0+0.25,V0+4.9,V0+9.4,6.2,7.1,mat='wall')
    s.box(U0-0.25,U0+0.25,V0-0.1,V0+1.6,6.2,6.85,mat='wall')
    s.box(U0-0.25,U0+0.25,V0+12.7,V0+14.4,6.2,6.85,mat='wall')
    for vv in (V0+2.86,V0+11.44):
        s.box(U0-0.85,U0+0.1,vv-2.0,vv+2.0,4.55,4.78,mat='roof')
        s.win(((U0-0.02,vv-2.0),(U0-0.02,vv+2.0)),0.5,1.7,4.95,5.75,'disc')
    s.roof_gable(U0-1.35,U0+0.1,V0+5.35,V0+8.95,3.35,4.25,axis='u',over=0.12)
    s.band(U0,U0+13.5,V0,V0+14.3,4.28,4.48,mat='accent',off=0.07)
# Stage 5 fix: Mission Revival curvilinear parapet weak on split-strip footprint
    for i in range(9):
        vv=V0+0.8+i*1.6; hh=6.35+1.15*(1-abs(i-4)/4.5)
        s.box(U0-0.4,U0+0.35,vv-0.85,vv+0.85,6.1,hh,mat='wall')
        s.box(U0-0.48,U0+0.42,vv-0.9,vv+0.9,hh,hh+0.22,mat='roof')
    s.win(((U0-0.42,V0+4.9),(U0-0.42,V0+9.4)),0.5,2.3,0.1,3.7,'arch')
    for t in (0.2,0.8): s.win(((U0-0.42,V0),(U0-0.42,V0+14.3)),t,3.6,0.45,3.8)
    s.band(U0,U0+13.5,V0,V0+14.3,4.2,4.6,mat='accent',off=0.16)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.4m/total 7.1m from nomination dimensions/storeys + photo proportion; Overture height not used as truth.",photo_credit="NRHP nomination Text/Photos PDF (cache-ok4-0)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
