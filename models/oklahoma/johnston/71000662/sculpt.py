#!/usr/bin/env python3
"""White House of the Chickasaws (71000662), NW of Emet, Emet.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-ok2-1). 1895 gingerbread 1-story frame house, encircling front porch with ornamental walnut woodwork, center section 4 rooms S-N flanked by 2-room wings, breezeway enclosed c.1904 with attic bedroom/bath, two ornate fireplaces. Photo 1 (front from SSW): white siding, wraparound porch on slender columns with lattice skirt, hipped main roof, central pyramidal-roof dormer, tall narrow windows.
MATCH: score 90 point-in-footprint, area 327.8m2, margin 79.8; footprint 20x23m contains house+porch. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 12.8deg from east; model rect u[-8,8] v[-8,9] m about anchor.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="71000662"; NAME='White House of the Chickasaws'; GERS="4a566ef8-5680-446c-904c-d6f1e1da3f28"
ANG=12.8; EAVE=3.6; TOTAL=7.0
U0,U1,V0,V1=-8,8,-8,9
WALL=[0.92, 0.9, 0.84, 1]; ROOF=[0.45, 0.42, 0.4, 1]; ACCENT=[0.25, 0.28, 0.3, 1]; TEXTURE="siding"
ANCHOR=(-96.54605828,34.20858045)
FOOTPRINTS=[
 {'gersId': '4a566ef8-5680-446c-904c-d6f1e1da3f28', 'version': 4, 'outline': [[-96.5459368, 34.2085586], [-96.5459579, 34.208646], [-96.5460249, 34.208635], [-96.5460383, 34.2086904], [-96.5461441, 34.208673], [-96.5461297, 34.2086132], [-96.5461684, 34.2086069], [-96.5461449, 34.2085096], [-96.5460959, 34.2085177], [-96.5460854, 34.2084742], [-96.5459796, 34.2084916], [-96.5459935, 34.2085492], [-96.5459368, 34.2085586]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d000000b56be7a0f02258c05826570cb21a41408b5f67f9f02258c07a3881e9b41a41404f136c12f22258c086e63a8db41a41404337a04af22258c09d7ef55db61a4140d1196206f42258c07347ffcbb51a4140f437fcc9f32258c0c8c15bd6b31a4140f4064e6cf42258c0279c82a1b31a41402418bd09f42258c076734c71b01a4140b3be373cf32258c08e113fb5b01a4140ad742d10f32258c0a6875748af1a41401f926b54f12258c0d0be4ddaaf1a41400795b88ef12258c0b1cd7cbdb11a4140b56be7a0f02258c05826570cb21a4140",-96.54605828,34.20858045)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V1),(U0,V0)); Rt=((U1,V0),(U1,V1))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing / Stage 2: openings / Stage 3: materials+features
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_hip(U0,U1,V0,V1,EAVE,TOTAL,4.5,over=0.4)
    s.box(U0-2.2,U1+2.2,V0-2.6,V0,0,0.55,mat='trim')  # porch deck S
    s.box(U0-2.2,U0,V0,V1-2,0,0.55,mat='trim')  # porch deck W
    [s.win(F,t,0.95,0.9,2.9) for t in (0.18,0.38,0.62,0.82)]
    [s.win(Bk,t,0.95,0.9,2.9) for t in (0.25,0.5,0.75)]
    [s.win(Lf,t,0.95,0.9,2.9) for t in (0.3,0.55,0.8)]
    [s.win(Rt,t,0.95,0.9,2.9) for t in (0.3,0.55,0.8)]
    s.win(Bk,0.5,1.2,0.55,2.8,'door')  # front door faces -v (south, photo SSW)
    s.roof_shed_v(U0-2.4,U1+2.4,V0-2.8,V0+0.3,3.15,3.75)  # porch roof S
    s.roof_shed_u(U0-2.8,U0+0.3,V0,V1-2,3.15,3.75)  # porch roof W
    [s.column(u,V0-2.45,0.55,3.15,0.07) for u in (-10,-6,-2,2,6,10)]
    [s.column(U0-2.05,v,0.55,3.15,0.07) for v in (-4,0,4)]
    s.rail(((U0-2.2,V0-2.55),(U1+2.2,V0-2.55)),0.55,1.35,n=16)
    s.dormer(0,V0+1.2,'S',4.4,w=2.4,h=1.6,depth=2.2)  # central attic dormer
    s.chimney(-4,2,5.2,7.4,0.8); s.chimney(4.5,-1,5.2,7.4,0.8)  # two fireplaces
    # stage5: encircling porch continued on east side; wing breaks; gingerbread frieze
    s.box(U1,U1+2.2,V0,V1-2,0,0.55,mat='trim')
    s.roof_shed_u(U1-0.3,U1+2.4,V0,V1-2,3.75,3.15)
    [s.column(U1+2.05,v,0.55,3.15,0.07) for v in (-4,0,4)]
    s.rail(((U1+2.2,V0),(U1+2.2,V1-2)),0.55,1.35,n=12)
    s.rail(((U0-2.2,V0),(U0-2.2,V1-2)),0.55,1.35,n=12)
    for uu in (-2.7,2.7): s.box(uu-0.14,uu+0.14,V0-0.06,V0+0.06,0.55,3.35,mat='accent')  # centre/wing breaks S
    s.box(U0-2.2,U1+2.2,V0-2.62,V0-2.42,2.75,3.15,mat='trim')  # gingerbread frieze S
    for i in range(17): s.column(U0-1.8+i*1.15,V0-2.52,2.75,3.15,0.035)
    s.pyramid(0,V0+1.2,1.35,1.2,6.0,7.15)  # stage5: pyramidal dormer cap
    s.steps(Bk,0.82,w=2.2,top=0.55,n=3); s.band(U0,U1,V0,V1,3.35,3.6,mat='trim',off=0.08)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.6m/total 7.0m from nomination dimensions/storeys + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
