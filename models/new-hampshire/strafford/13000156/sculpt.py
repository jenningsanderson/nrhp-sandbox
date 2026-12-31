#!/usr/bin/env python3
"""Woodbury Mill (13000156), 1 Dover St., Dover.
Evidence read/viewed: NPS nomination Section 7 + photos. 1885 shoe factory, five stories red brick, granite foundation, rectangular 29 bays wide x 5 deep, segmental-arched windows between brick piers (12/12 sash, ground floor infilled/boarded in photo), low-pitched rubber-membrane roof, deep overhanging eaves with wide-set wooden brackets over brick corbelling, central firewall projecting ~4 ft above roof, square cupola removed, entries flanking party wall on Dover St facade, 1885 date block on Park St (west) elevation, tall square brick boiler chimneystack ~10 ft above roof at rear ell (ell itself outside footprint). Photo in Text PDF viewed; Photos PDF not digitized.
MATCH: Top candidate score 35.3, dist 4.7 m, area 1115.5 m2, OSM+ML; 73.4x15.3 m rectangle = main block only (boiler ell/additions not in footprint, chimney placed at rear edge). Confident. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 4.8 deg from east (footprint axes, see build dimensions).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="13000156"; NAME="Woodbury Mill"; GERS="d612cfd9-a2c6-47cb-a696-e2e74e00c2df"
ANG=4.8; EAVE=17.0; TOTAL=21.5
WALL=[0.58, 0.32, 0.25, 1]; ROOF=[0.35, 0.34, 0.33, 1]; ACCENT=[0.75, 0.38, 0.28, 1]; TEXTURE="brick"
ANCHOR=(-70.874010975,43.202127675)
FOOTPRINTS=[
 {'gersId': 'd612cfd9-a2c6-47cb-a696-e2e74e00c2df', 'version': 2, 'outline': [[-70.8744696, 43.2021691], [-70.8744536, 43.202031], [-70.8735524, 43.2020862], [-70.8735683, 43.2022244], [-70.8744696, 43.2021691]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000002856574ff7b751c0816154ade0994540a5773b0cf7b751c09be3dc26dc994540e8555348e8b751c088fce9f5dd994540a1d4038be8b751c0033a387de29945402856574ff7b751c0816154ade0994540",-70.874010975,43.202127675)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-36.7,36.7,-7.7,7.7,0,17.0)
    s.roof_gable(-36.7,36.7,-7.7,7.7,17.0,18.6,axis='u',over=0.6)
    s.box(-0.4,0.4,-7.7,7.7,17.0,19.2,mat='wall')  # central firewall above roof
    s.chimney(0,6.8,0,21.5,1.6)  # boiler stack at rear (ell outside footprint)

    S=((36.7,-7.7),(-36.7,-7.7)); N=((-36.7,7.7),(36.7,7.7))
    W=((-36.7,7.7),(-36.7,-7.7)); E=((36.7,-7.7),(36.7,7.7))
    for seg in (S,N):
        for i in range(29):
            for y in (0.9,4.3,7.7,11.1,14.5):
                s.win(seg,(i+0.5)/29,1.3,y,y+2.2,'arch')
    for seg in (W,E):
        for i in range(5):
            for y in (0.9,4.3,7.7,11.1,14.5):
                s.win(seg,(i+0.5)/5,1.3,y,y+2.2,'arch')
    s.win(S,0.485,1.4,3.4,6.2,'door'); s.win(S,0.515,1.4,3.4,6.2,'door')  # entries flanking party wall

    s.band(-36.7,36.7,-7.7,7.7,16.2,17.0,mat='trim',off=0.12)  # corbelling under eaves
    s.brackets(S,16.2,n=29); s.brackets(N,16.2,n=29)  # wide-set wooden eave brackets
    s.band(-36.7,36.7,-7.7,7.7,0,0.9,mat='trim',off=0.06)  # granite foundation
    s.box(-37.0,-36.7,-0.7,0.7,10.2,11.2,mat='trim')  # 1885 date block, west elevation
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 17.0 = five mill floors; ridge 18.6 low pitch; total 21.5 = boiler stack ~10 ft above roof.",photo_credit="NRHP nomination photos (Text PDF embedded / Photos PDF)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
