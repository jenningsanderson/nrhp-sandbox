#!/usr/bin/env python3
"""Herman's, Roy T., Garage and Service Station (93001212), NM 122, 150 yds. W of I-40 exit, Thoreau.
Evidence: 1935 Standard Oil station moved to Thoreau, one-story hipped/flat roofs, metal plate/stucco walls white enamel red/blue stripes, large fixed windows flanking commercial door, broad hipped canopy over service lane to pump island on two metal poles, roof sign, late-1940s pumps. Photo viewed.
MATCH: reassigned by name: 'Herman's Garage' candidate 149.5m from point; nearest 'Red Mountain Market and Deli' (15.6m) and 'Johnnie's Inn' rejected as different businesses; 165m2 incl. canopy vs 35x25ft building. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 11m at 180deg, v depth 9m, front facade at +v, centre offset (1.0,0.7).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="93001212"; NAME="Herman's, Roy T., Garage and Service Station"; GERS="8d372dd0-35a1-474c-bced-64aa24554d87"
ANG=180; EAVE=3.6; TOTAL=5.6; W=11; D=9; CU=1.0; CV=0.7
WALL=[0.95, 0.93, 0.88, 1]; ROOF=[0.3, 0.33, 0.36, 1]; ACCENT=[0.55, 0.16, 0.12, 1]; TEXTURE='stucco'
ANCHOR=(-108.22622307,35.39775606)
FOOTPRINTS=[
 {'gersId': '8d372dd0-35a1-474c-bced-64aa24554d87', 'version': 1, 'outline': [[-108.2261415, 35.3978184], [-108.2262911, 35.3978432], [-108.2263084, 35.3977739], [-108.2262448, 35.3977633], [-108.2262599, 35.3976782], [-108.226199, 35.3976696], [-108.2261811, 35.3977528], [-108.2261588, 35.3977491], [-108.2261415, 35.3978184]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('010300000001000000090000002db1321a790e5bc09fdf9cb6ebb241400e78aa8d7b0e5bc0ce77a686ecb24140d8333ad67b0e5bc0e7d95141eab24140f73878cb7a0e5bc0478666e8e9b241405cb9cd0a7b0e5bc084aa871ee7b24140d3d85e0b7a0e5bc0844e63d6e6b241404bde4ac0790e5bc03bf25190e9b24140f76cc262790e5bc0b8414871e9b241402db1321a790e5bc09fdf9cb6ebb24140',-108.22622307,35.39775606)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=CU-W/2,CU+W/2,CV-D/2,CV+D/2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    # Stage 5 fix round (judge HELD): broad hipped canopy with fascia on two poles replacing flat slab, dark fixed windows (solid red fixed; red confined to stripe/pumps/sign letters), pumps with faces/globes, roof sign panel+bars
    s=UVSculptor(PTS,T,_th)
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_hip(U0,U1,V0,V1,EAVE,TOTAL,2.9,over=0.45)
    # large fixed windows (dark glass via roof mat) flanking commercial door; red stripe thin
    for t in (0.2,0.8): s.win(F,t,2.9,0.55,3.05,'rect',mat='roof')
    s.win(F,0.5,1.7,0.12,3.0,'door')
    s.band(U0,U1,V0,V1,3.08,3.34,mat='accent',off=0.07)  # red enamel stripe
    s.band(U0,U1,V0,V1,2.86,3.02,mat='roof',off=0.06)  # blue-grey stripe
    for seg in (Lf,Rt): s.win(seg,0.45,1.5,0.9,2.7,'rect',mat='roof')
    # broad HIPPED canopy over service lane on two poles, fascia stripe
    s.roof_hip(U0-0.8,U1+0.8,V1-0.3,V1+5.6,3.55,4.75,2.6,over=0.25,mat='trim')
    s.box(U0-0.95,U1+0.95,V1+5.35,V1+5.65,3.18,3.58,mat='accent')
    for u in (CU-3.4,CU+3.4): s.column(u,V1+4.9,0,3.55,0.11,mat='roof')
    # late-1940s pumps: body, face, globe
    for u in (CU-1.7,CU+1.7):
        s.box(u-0.34,u+0.34,V1+4.15,V1+4.75,0,1.45,mat='accent')
        s.box(u-0.26,u+0.26,V1+4.72,V1+4.82,0.72,1.32,mat='trim')
        s.cyl(u,V1+4.45,0.24,1.45,1.92,mat='trim',seg=10)
    # roof sign: panel + letter bars on supports, visible above hip
    s.box(CU-3.3,CU+3.3,CV-0.15,CV+0.15,5.95,7.05,mat='trim')
    for i in range(7): s.box(CU-2.75+i*0.92-0.3,CU-2.75+i*0.92+0.3,CV+0.15,CV+0.24,6.28,6.78,mat='accent')
    for u in (CU-2.6,CU+2.6): s.box(u-0.08,u+0.08,CV-0.08,CV+0.08,5.1,5.95,mat='roof')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.6m/total 5.6m from nomination form + photo proportion; Overture height not relied on.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
