#!/usr/bin/env python3
"""Texas County Courthouse (84003439), 319 N. Main St., Guymon.
Evidence read/viewed: NPS nomination Section 7 text + Photos PDF (cache-ok4-4). 1927 four-story Texas County Courthouse 90x84 ft, red matt-face brick running bond, front entrance north with classical pediment/cartouche, fourth-floor jail set back, pediments over second-story windows all elevations, buff stone water table/frieze, vertical pilaster strips separating fenestration floors1-2, triple stationary metal windows (first floor bricked in 1974). Photo: front triple-window bays, setback top floor.
MATCH: point-in candidate rejected: named 'Guymon Community Theatre' 42.8x14.7m wrong building; chosen exact-name 'Texas County Courthouse' score25.0 dist78.3 area602.4, 25.4x26.1m vs nomination 27.4x25.6m; identity_held name-reassigned. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 25.4m at 0deg, v depth 25.9m, centre offset (0,3.0) from anchor; front facade as noted in build().
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="84003439"; NAME='Texas County Courthouse'; GERS="98153aac-1e35-46b2-bc3f-5d3e7d23648c"
ANG=0; EAVE=14.0; TOTAL=16.5; W=25.4; D=25.9; CU=0; CV=3.0
WALL=[0.44,0.17,0.12,1]; ROOF=[0.35, 0.33, 0.31, 1]; ACCENT=[0.82, 0.76, 0.64, 1]; TEXTURE="brick"
ANCHOR=(-101.48110995,36.68142798)
FOOTPRINTS=[
 {'gersId': '98153aac-1e35-46b2-bc3f-5d3e7d23648c', 'version': 1, 'outline': [[-101.4809704, 36.6815737], [-101.481252, 36.6815715], [-101.4812492, 36.6813371], [-101.4811098, 36.6813381], [-101.4811103, 36.6813732], [-101.480968, 36.6813743], [-101.4809704, 36.6815737]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000700000005961238c85e59c028a897ce3d5742409d4830d5cc5e59c05d3123bc3d57424079ce71c9cc5e59c09706d90d365742403f32c280ca5e59c067823c16365742403311db82ca5e59c0792fad3c375742400b9b012ec85e59c0de6ae7453757424005961238c85e59c028a897ce3d574240",-101.48110995,36.68142798)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=CU-W/2,CU+W/2,CV-D/2,CV+D/2
F=((U0,V0),(U1,V0)); Bk=((U1,V1),(U0,V1)); Lf=((U0,V1),(U0,V0)); Rt=((U1,V0),(U1,V1))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.box(U0,U1,V0,V1,EAVE,EAVE+0.4,mat='roof')
    s.walls(U0+2.5,U1-2.5,V0+2.5,V1-2.5,EAVE,TOTAL-0.3)
    s.box(U0+2.2,U1-2.2,V0+2.2,V1-2.2,TOTAL-0.3,TOTAL,mat='roof')
    # Stage 2
    for seg in (Bk,F,Lf,Rt):
     for i in range(5): s.win(seg,(i+0.5)/5,2.2,5.2,8.6); s.win(seg,(i+0.5)/5,2.2,9.6,12.8)
    s.win(Bk,0.5,2.4,0.2,3.8,'door'); s.win(F,0.5,1.6,0.2,3.2,'door')
    for i in range(7): s.win(((U0+2.5,V1-2.5),(U1-2.5,V1-2.5)),(i+0.5)/7,1.1,14.7,16.0)
    # Stage 3
    s.band(U0,U1,V0,V1,0.2,1.4,mat='trim',off=0.09); s.band(U0,U1,V0,V1,12.9,13.7,mat='trim',off=0.09)
    s.box(CU-2.6,CU+2.6,V1,V1+0.5,4.4,5.1,mat='trim'); s.pyramid(CU,V1+0.25,2.6,0.45,5.1,6.0,mat='trim')
    s.steps(Bk,0.5,w=3.4,top=0.5,n=3)
    for i in range(6): s.box(U0+i*W/5-0.22,U0+i*W/5+0.22,V1,V1+0.18,1.4,12.9,mat='accent')
# Stage 5 fix: pediment/cartouche/window pediments/pilasters/buff trim barely read, brick pale
    s.box(CU-3.4,CU+3.4,V1,V1+0.65,4.2,5.3,mat='trim'); s.pyramid(CU,V1+0.32,3.4,0.55,5.3,6.7,mat='trim')
    s.win(((CU-2.2,V1+0.66),(CU+2.2,V1+0.66)),0.5,1.5,4.35,5.15,'disc')
    for i in range(5):
        uu=U0+(i+0.5)*W/5; s.pyramid(uu,V1+0.18,1.35,0.3,8.7,9.45,mat='trim'); s.pyramid(uu,V1+0.18,1.35,0.3,12.9,13.6,mat='trim')
    for i in range(6):
        uu=U0+i*W/5; s.box(uu-0.38,uu+0.38,V1,V1+0.3,1.4,12.9,mat='trim')
    s.band(U0,U1,V0,V1,12.75,13.85,mat='trim',off=0.18); s.band(U0,U1,V0,V1,0.1,1.5,mat='trim',off=0.16)
    for uu in (CU-1.8,CU+1.8): s.column(uu,V1+0.55,0.5,4.2,0.34,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 14.0m/total 16.5m from nomination dimensions/form + photo proportion; Overture height not used as truth.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
