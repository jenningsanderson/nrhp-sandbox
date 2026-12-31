#!/usr/bin/env python3
"""Columbia County Courthouse (78000580), Court Sq., Magnolia.
Evidence: 1905 Columbia County Courthouse, Second Renaissance Revival: blond brick, stone detailing, rusticated stone foundation, two apparent storeys separated by cornice, three bays each elevation, north/south inset middle bays with semicircular-arch interior porches and upper galleries, east two-storey pedimented portico (three Roman arches below, Corinthian colonnade + acanthus pediment above), west projecting pedimented centre bay, modillioned/denticulated cornice, interior rotunda (no exterior dome in photos). Section 7 + embedded photos viewed.
MATCH: Score 107.3 point-in-footprint, name-sim 0.69 'Columbia County Circuit Clerk', area 672.4m2, margin 82.3. Definite.
Frame: u at 0deg from east, W=31.4m D=24.6m from footprint bbox; anchor = footprint ring vertex-mean, never NRHP point.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="78000580"; NAME="Columbia County Courthouse"; GERS="d1d6bf29-32be-4bd5-b577-68364b00d805"
ANG=0; EAVE=8.6; TOTAL=11.3; W=31.4; D=24.6
WALL=[0.76, 0.64, 0.47, 1]; ROOF=[0.45, 0.38, 0.33, 1]; ACCENT=[0.18, 0.22, 0.28, 1]; TEXTURE="brick"
ANCHOR=(-93.24090895,33.26712572)
FOOTPRINTS=[{'gersId': 'd1d6bf29-32be-4bd5-b577-68364b00d805', 'version': 2, 'outline': [[-93.2408885, 33.2672067], [-93.2410649, 33.2672086], [-93.2410659, 33.2671456], [-93.2410849, 33.2671459], [-93.2410864, 33.2670534], [-93.2410741, 33.2670533], [-93.2410751, 33.2669895], [-93.2407866, 33.2669863], [-93.2407854, 33.2670628], [-93.2407499, 33.2670624], [-93.2407487, 33.2671372], [-93.240788, 33.2671376], [-93.2407869, 33.2672075], [-93.2408508, 33.2672082], [-93.2408512, 33.2671848], [-93.2408759, 33.267171], [-93.240889, 33.2671765], [-93.2408885, 33.2672067]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000012000000e15e99b76a4f57c0d4e242d433a24040aa6d799b6d4f57c0df1a33e433a24040922bab9f6d4f57c099a2b7d331a24040ce435cef6d4f57c058e13bd631a24040aae0a6f56d4f57c08fa449ce2ea2404069da0fc26d4f57c0fae472cd2ea24040519841c66d4f57c00d7041b62ca240402a14330c694f57c0727d699b2ca24040ac962a07694f57c035fd231d2fa24040fac04472684f57c0e2fec8192fa240407d433c6d684f57c0c3c5408d31a240403b511212694f57c016c49b9031a240408933750d694f57c07adff8da33a24040ca4d79196a4f57c08c1cd8e033a24040f3cc261b6a4f57c081fe8c1c33a240404139c0826a4f57c045b8c9a832a24040d53db2b96a4f57c03fe1ecd632a24040e15e99b76a4f57c0d4e242d433a24040",-93.24090895,33.26712572)
_T0,_th=uv_transform(ANG)
def T(u,v):
    return _T0(u+-0.8,v+-3.12)
W2=W/2; D2=D/2
Nf=((-W2,D2),(W2,D2)); Sf=((W2,-D2),(-W2,-D2)); Ef=((W2,-D2),(W2,D2)); Wf=((-W2,D2),(-W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2-3.2,-D2,D2,0,EAVE)
    s.roof_hip(-W2,W2-3.2,-D2,D2,EAVE,TOTAL,inset=7.5,over=0.4)
    s.walls(W2-3.2,W2,-6.5,6.5,0,4.4)
    for v in (-6.5,-2.2,2.2,6.5):
        s.column(W2-0.45,v,4.4,8.35,0.3)
    s.box(W2-3.4,W2+0.2,-7.0,7.0,8.35,8.85,mat='trim')
    s.roof_gable(W2-3.6,W2+0.25,-7.0,7.0,8.85,10.9,axis='u',over=0.25)
    # Stage 2: openings/features
    for t in (0.22,0.5,0.78):
        s.win(Ef,t,2.3,0.35,3.9,'arch'); s.win(Ef,t,1.5,5.2,7.9)
        s.win(Nf,t,1.6,1.15,3.75); s.win(Nf,t,1.6,5.2,7.95)
        s.win(Sf,t,1.6,1.15,3.75); s.win(Sf,t,1.6,5.2,7.95)
        s.win(Wf,t,1.6,1.15,3.75); s.win(Wf,t,1.6,5.2,7.95)
    s.win(Nf,0.5,2.4,0.3,3.9,'arch'); s.win(Sf,0.5,2.4,0.3,3.9,'arch')
    # Stage 3: materials/refinement
    s.band(-W2,W2-3.2,-D2,D2,4.18,4.48,mat='trim',off=0.1)
    s.band(-W2,W2-3.2,-D2,D2,8.28,8.62,mat='trim',off=0.12)
    s.band(-W2,W2-3.2,-D2,D2,0.0,0.8,mat='accent',off=0.09)
    for u in (-10,-5,0,5,10):
        s.box(u-0.28,u+0.28,D2-0.02,D2+0.16,4.5,8.25,mat='trim')
        s.box(u-0.28,u+0.28,-D2-0.16,-D2+0.02,4.5,8.25,mat='trim')
    s.steps(Ef,0.5,w=3.6,top=0.55,n=4); s.steps(Nf,0.5,w=3.0,top=0.5,n=3); s.steps(Sf,0.5,w=3.0,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.6m/total 11.3m from nomination form, storey count and photo proportion; Overture height not used as sole source.",photo_credit="NRHP nomination Text PDF embedded photos")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
