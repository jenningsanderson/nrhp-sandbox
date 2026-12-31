#!/usr/bin/env python3
"""Kavanaugh and Shea Building (84000707), 403 College Ave., Alva.
Evidence: Section 7 read; Photos PDF viewed (from east, altered storefront). 1901 two-storey commercial Kavanaugh and Shea (Tanner) Building sharing bank's frieze style/level, semi-elliptical arched upper windows, pilaster strips, small stone crenellation above roofline frieze, contrasting stone upper sills, street level glass with marble-veneer frame (recent alteration). Exact-name OSM footprint 102m north rejected as wrong block (by Hotel Bell/Flynn row); address order places 403 between 401 and 405 in merged block.
MATCH: point in/at west edge of 4269m2 merged College Ave block shared by 401/403/405-407/409 College; modelled as west-front sub-block in address order S-to-N, merged rear mass excluded, identity_held duplicate GERS. score 90 point-in merged; named candidate rejected, see evidence. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0deg, u -10.0..12.0m, v -8.0..2.0m (F=+v face, Bk=-v, Lf=-u, Rt=+u).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="84000707"; NAME='Kavanaugh and Shea Building'; GERS="661f43fa-f10b-4a88-8f2f-1873d9891c19"
ANG=0; EAVE=7.8; TOTAL=8.6
U0=-10.0; U1=12.0; V0=-8.0; V1=2.0
WALL=[0.48, 0.26, 0.18, 1]; ROOF=[0.32, 0.3, 0.29, 1]; ACCENT=[0.15, 0.19, 0.24, 1]; TEXTURE="brick"
ANCHOR=(-98.66736982,36.80434422)
FOOTPRINTS=[{'gersId': '661f43fa-f10b-4a88-8f2f-1873d9891c19', 'version': 4, 'outline': [[-98.6674884, 36.8040297], [-98.6674879, 36.8038915], [-98.6669702, 36.8038926], [-98.6669733, 36.8047731], [-98.6674802, 36.804772], [-98.6674796, 36.8045852], [-98.6673508, 36.8045854], [-98.667351, 36.8046271], [-98.667288, 36.8046272], [-98.6672878, 36.8045671], [-98.6674849, 36.8045666], [-98.6674839, 36.8042939], [-98.6673847, 36.8042941], [-98.6673845, 36.8042361], [-98.6674837, 36.8042359], [-98.6674832, 36.8040942], [-98.6673974, 36.8040943], [-98.6673972, 36.8040299], [-98.6674884, 36.8040297]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000013000000661d4421b8aa58c0a041f971ea664240723e2b1fb8aa58c02504abeae5664240051ac7a3afaa58c08a3fe5f3e566424088b3c7b0afaa58c0ab9910ce02674240906edffeb7aa58c0465ed6c402674240d12f5bfcb7aa58c03d6cd8a5fc664240673d21e0b5aa58c067eb85a7fc664240fcfcf7e0b5aa58c0d7fc5305fe664240d940bad8b4aa58c06cbc2a06fe6642404481e3d7b4aa58c002f8020efc664240ba049612b8aa58c01a3ad109fc664240d146640eb8aa58c0a76f3e1af36642407316516eb6aa58c0d1eeeb1bf3664240de567a6db6aa58c09ce16135f16642403d878d0db8aa58c07362b433f166424049a8740bb8aa58c09ff3098fec664240de9b95a3b6aa58c034b3e08fec66424049dcbea2b6aa58c0cac0a673ea664240661d4421b8aa58c0a041f971ea664240",-98.66736982,36.80434422)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V1),(U0,V0)); Rt=((U1,V0),(U1,V1))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.box(U0,U1,V0,V1,EAVE,EAVE+0.25,mat='roof')  # flat roof
    
    # Stage 2: openings/features
    # Stage 5 fix: arched upper windows, pilasters, stone sills on west front
    for i in range(6):
        t=(i+0.5)/6; s.win(Lf,t,0.95,4.65,7.25,'arch')
        s.win(Lf,t,1.3,4.42,4.62,mat='trim')  # contrasting stone sill
    for i in range(7):
        v=V0+i*(V1-V0)/6; s.box(U0-0.2,U0,v-0.17,v+0.17,4.3,7.8,mat='wall')
    s.win(Lf,0.5,1.4,0.1,3.55,'door')
    for seg in (F,Bk):
        for t in (0.25,0.55,0.85):
            s.win(seg,t,1.1,4.65,7.1,'arch'); s.win(seg,t,1.5,0.5,3.4)
    # Stage 3: materials/refinement
    for t in (0.16,0.38,0.62,0.84): s.win(Lf,t,2.3,0.4,3.5)  # marble-framed storefront
    s.band(U0,U1,V0,V1,7.8,8.5,mat='wall',off=0.09)
    for v in range(-7,3,2): s.box(U0-0.22,U0,v-0.4,v+0.4,8.5,9.05,mat='trim')  # stone crenellation
    for t in (0.15,0.38,0.62,0.85): s.win(Rt,t,1.0,4.65,7.1,'arch'); s.win(Rt,t,1.5,0.5,3.4)  # rear windows (stage5)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.8m/total 8.6m from nomination form + photo proportion.",photo_credit="NRHP nomination Text/Photos PDF (cache-ok4-3)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
