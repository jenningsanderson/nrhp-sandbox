#!/usr/bin/env python3
"""North Conway 5 and 10 Cent Store (03001282), 2683 Main St., North Conway.
Evidence: text+photos. 2.5-story wood-frame c1840/c1900 Boom Town Front store, gable end to Main St (SW, u=-16), 3x5 bays, narrow clapboard, corner boards/frieze, granite foundation, asphalt gable roof, tall narrow square brick chimney at NE corner of front roof, recessed entry between large plate-glass display windows wrapping NW corner on steel posts, hand-crank awning full width, bracketing under sign band, 2/2 second-story sash, louvered gable panel centered on Boom Town front, 1-story c1940 back ell east/NE with painted steel roof, small square paired casements (4 N, 4 S, 1 E). Photos 1/3/5 viewed: dark brown-gray siding, white trim, sign band.
MATCH confident: 5619eb80-9be7-492d-a5cf-8aca8ee5d866 v1 score 90.0 dist 0.0m area 403.1m2 name=Zeb's General Store evidence=['point-in-footprint', 'dist 0.0m']. Overture 2026-12-16.0. Anchor = primary footprint ring vertex-mean, never NRHP point [-71.12721896999994, 44.05276137300007].
Frame: u at 30deg from east, v 90deg CCW; explicit dimensions in build(), no generator."""
import math, sys
from pathlib import Path
REF="03001282"; NAME="North Conway 5 and 10 Cent Store"; GERS="5619eb80-9be7-492d-a5cf-8aca8ee5d866"
ANG=30; EAVE=7.2; TOTAL=9.0
WALL=[0.42, 0.36, 0.32, 1]; ROOF=[0.3, 0.29, 0.3, 1]; ACCENT=[0.15, 0.17, 0.2, 1]; TEXTURE="clapboard"
ANCHOR=(-71.12721488333334, 44.05273441666666)
FOOTPRINTS=[{'gersId': '5619eb80-9be7-492d-a5cf-8aca8ee5d866', 'version': 1, 'outline': [[-71.1271972, 44.0527765], [-71.1274174, 44.0526912], [-71.1273346, 44.052587], [-71.1270162, 44.0527189], [-71.1271121, 44.0528371], [-71.1272118, 44.0527958], [-71.1271972, 44.0527765]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("010300000001000000070000002389b9ff23c851c0a9bf5e61c10646403f7c4f9b27c851c0bc64d295be0646408da9054026c851c0ee98ba2bbb064640fb438e0821c851c0c8b02f7ebf064640421bca9a22c851c0fb41b85dc3064640942af63c24c851c0de2e4503c20646402389b9ff23c851c0a9bf5e61c1064640",-71.12721488333334,44.05273441666666)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)

    s.walls(-16.0,2.0,-9.0,3.5,0,7.2)  # main block, Boom Town front u=-16 (SW)
    s.roof_gable(-16.0,2.0,-9.0,3.5,7.2,9.0,axis='u',over=0.3)
    s.walls(-16.3,-15.9,-9.2,3.7,7.2,8.8)  # Boom Town false front parapet
    s.walls(2.0,12.6,-2.0,5.5,0,3.4)  # 1-story back ell (NE)
    s.roof_shed_u(2.0,12.6,-2.0,5.5,4.1,3.4,over=0.25)

    F=((-16.0,3.5),(-16.0,-9.0))  # front, t NW->SE
    for t in (0.22,0.5,0.78): s.win(F,t,1.0,4.3,6.5)
    s.win(F,0.5,0.9,7.5,8.5)  # louvered gable panel
    for t in (0.18,0.82): s.win(F,t,3.4,0.7,3.4)  # plate-glass displays
    s.win(F,0.5,1.6,0.4,3.2,'door')  # recessed entry
    N=((-16.0,3.5),(2.0,3.5)); S=((2.0,-9.0),(-16.0,-9.0))
    for t in (0.15,0.35,0.55,0.75,0.92):
        s.win(N,t,0.95,4.3,6.4); s.win(S,t,0.95,4.3,6.4)
    for t in (0.1,0.3): s.win(N,t,2.6,0.7,3.3)  # wrap-around displays NW
    EN=((2.0,5.5),(12.6,5.5)); ES=((12.6,-2.0),(2.0,-2.0)); EE=((12.6,5.5),(12.6,-2.0))
    for t in (0.15,0.38,0.62,0.86):
        s.win(EN,t,0.8,1.3,2.5); s.win(ES,t,0.8,1.3,2.5)
    s.win(EE,0.5,0.8,1.3,2.5)

    s.box(-16.55,-16.0,-9.2,3.7,3.55,4.15,mat='trim')  # sign band (lettering not modelled)
    s.box(-17.1,-16.0,-8.8,3.3,3.35,3.5,mat='accent')  # awning
    s.brackets(((-16.45,3.5),(-16.45,-9.0)),3.55,n=10)
    for v in (-5.6,0.1): s.column(-16.15,v,0.4,3.4,0.09,mat='accent')  # steel posts
    s.band(-16.0,2.0,-9.0,3.5,6.85,7.2,mat='trim',off=0.08)
    s.chimney(0.8,2.4,7.6,10.4,0.75,mat='accent')  # tall brick chimney NE roof corner
    s.band(-16.0,2.0,-9.0,3.5,0,0.55,mat='accent',off=0.05)

    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.2m/total 9.0m (Boom Town parapet 8.8m) from 2.5-story form + photos.",photo_credit="NRHP nomination (see README evidence)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
