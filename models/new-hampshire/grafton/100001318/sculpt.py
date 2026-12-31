#!/usr/bin/env python3
"""Enfield Center Town House (100001318), 1044 NH 4A, Enfield.
Evidence: 1845 Greek Revival 1.5-story front-gable town house 40x60 ft, clapboard, corrugated metal roof, pedimented facade E to NH 4A, corner pilasters/frieze/water table, central nine-panel door flanked 20/20 sash, two 12/12 attic windows, dark-green shutters, sides four 20/20 sash, rear 20x6 ft shed privy addition, brick chimney rear S slope. Text + facade drawing viewed; Photos PDF not digitized.
MATCH: Confident: 3b975b27 score 53.5, 0.8 m, 279.5 m2, OSM name 'Town House'; footprint 19.8x14.4 m somewhat larger than 60x40 ft + rear shed, modelled inside it.
Anchor = footprint ring vertex-mean (-72.1105714, 43.590898075), never NRHP point [-72.11049999999994, 43.591000000000065].
Frame: u at 29 deg from east. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="100001318"; NAME="Enfield Center Town House"; GERS="3b975b27-a91e-4fcd-a132-ce5d1b0b98e2"
ANG=29; EAVE=4.3; TOTAL=8.0
WALL=[0.94, 0.93, 0.9, 1]; ROOF=[0.45, 0.46, 0.48, 1]; ACCENT=[0.16, 0.28, 0.2, 1]; TEXTURE="clapboard"
ANCHOR=(-72.1105714, 43.590898075)
FOOTPRINTS=[
 {'gersId': '3b975b27-a91e-4fcd-a132-ce5d1b0b98e2', 'version': 1, 'outline': [[-72.11051, 43.5909978], [-72.1107211, 43.5909108], [-72.1106328, 43.5907984], [-72.1104217, 43.5908853], [-72.11051, 43.5909978]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000062f88898120752c00481dfd0a5cb45408adef30d160752c0366d10f7a2cb45405b77989b140752c0ba432f489fcb454033912d26110752c0f4972721a2cb454062f88898120752c00481dfd0a5cb4540",-72.1105714,43.590898075)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-8.0,9.9,-7.2,7.2,0,4.3)  # front gable +u (E-ish)
    s.roof_gable(-8.0,9.9,-7.2,7.2,4.3,8.0,axis='u',over=0.35)
    s.walls(-9.9,-8.0,-3.0,3.0,0,2.7)  # rear shed privy addition
    s.roof_shed_u(-9.9,-8.0,-3.0,3.0,2.4,3.1,over=0.2)
    s.chimney(-6.0,-2.5,5.5,8.3,w=0.75)

    F=((9.9,-7.2),(9.9,7.2)); Bk=((-8.0,7.2),(-8.0,-7.2)); N=((-8.0,7.2),(9.9,7.2)); S=((9.9,-7.2),(-8.0,-7.2))
    s.win(F,0.5,1.5,0.25,3.1,'door')
    for t in (0.2,0.8): s.win(F,t,1.35,1.1,3.5); s.win(F,t,1.1,4.9,6.5)  # 20/20 + attic 12/12
    for seg in (N,S):
        for t in (0.18,0.4,0.62,0.84): s.win(seg,t,1.25,1.1,3.5)
    for t in (0.18,0.82): s.win(Bk,t,1.25,1.1,3.5)

    s.band(-8.0,9.9,-7.2,7.2,3.95,4.3,mat='trim',off=0.1)  # frieze
    s.band(-8.0,9.9,-7.2,7.2,0,0.45,mat='trim',off=0.07)  # water table / foundation
    for v in (-7.2,7.2): s.box(9.62,10.05,v-0.28,v+0.28,0,4.3,mat='trim')  # corner pilasters
    for v in (-5.15,-3.45,3.45,5.15): s.box(9.92,10.04,v-0.32,v+0.32,1.1,3.5,mat='accent')  # green shutters
    s.box(9.9,10.08,-1.5,1.5,4.35,4.75,mat='trim')  # placard band under attic windows (lettering not modelled)
    s.steps(((9.9,-7.2),(9.9,7.2)),0.5,w=2.0,top=0.35,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.3m/total 8.0m from nomination form/photo proportion; no Overture height used.",photo_credit="NRHP nomination (see README evidence)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
