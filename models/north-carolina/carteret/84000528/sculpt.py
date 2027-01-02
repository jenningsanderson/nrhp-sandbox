#!/usr/bin/env python3
"""Carteret County Home (84000528), NC 101, Beaufort.
Evidence: 1914 (enlarged 1917) county poorhouse: long frame building, yellow-pine weatherboarding, one-story gable-front wings with two-story center section (hall-and-parlor plan, entrance hall/stair), dormitory rooms extending either side (20 small rooms, each door+window to porch), full-length connecting porch (~300 ft documented for full building), nine brick chimneys documented full length, infirmary extension off center section. NPS PDFs not digitized; web nomination summaries (Wikipedia/NC register summary/local history) used, cited. Footprint piece is only part of full-length building — see match.
MATCH: score 35.3, dist 4.7 m, area 160.3 m2 irregular piece 17.7x11.2 m; 22.3 m2 candidate at 6.3 m (score 33.7) rejected as shed/outbuilding by size, next real candidates 269.9/345.2 m2 at 15.8/17.0 m south are further building segments. Chosen piece modelled as center section + adjacent dormitory wings; full ~300 ft porch/nine chimneys exceed this footprint piece, identity/footprint held.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 14.5deg, W=17.7m D=9.0m.
No procedural generator; explicit dimensions from evidence above; heights inferred from storey count/form unless noted."""
import math, sys
from pathlib import Path
REF="84000528"; NAME='Carteret County Home'; GERS="b86acde9-1379-4421-830d-d1a079787ca1"
ANG=14.5; EAVE=3.5; TOTAL=8.2; W=17.7; D=9.0
WALL=[0.86, 0.8, 0.66, 1]; ROOF=[0.4, 0.36, 0.32, 1]; ACCENT=[0.52, 0.3, 0.24, 1]; TEXTURE="wood"
ANCHOR=(-76.64887225,34.72860045)
FOOTPRINTS=[
 {'gersId': 'b86acde9-1379-4421-830d-d1a079787ca1', 'version': 4, 'outline': [[-76.6488512, 34.7285698], [-76.6488466, 34.7285553], [-76.6487649, 34.7285728], [-76.6487893, 34.72865], [-76.6488898, 34.7286286], [-76.6488964, 34.7286492], [-76.6489831, 34.7286307], [-76.6489567, 34.7285472], [-76.6488512, 34.7285698]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000090000001afe2ec7862953c038ed73c6415d4140bbc7e3b3862953c0ea69d14c415d4140bc12375d852953c0a9609edf415d4140aa5f8ec3852953c07e1d3867445d4140506d1569872953c013f7b3b3435d41407f1fc484872953c0d7208260445d4140078a69f0882953c048ae51c5435d414049c1ae81882953c0d3cbde08415d41401afe2ec7862953c038ed73c6415d4140",-76.64887225,34.72860045)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: massing within footprint piece (u ENE long axis, front SSE at -v): 2-story center, 1-story wings
    s.walls(-8.85,-3.2,-4.5,4.5,0,3.5); s.roof_gable(-8.85,-3.2,-4.5,4.5,3.5,5.6,axis='u',over=0.35)
    s.walls(3.2,8.85,-4.5,4.5,0,3.5); s.roof_gable(3.2,8.85,-4.5,4.5,3.5,5.6,axis='u',over=0.35)
    s.walls(-3.2,3.2,-4.8,4.8,0,6.4); s.roof_gable(-3.2,3.2,-4.8,4.8,6.4,8.2,axis='v',over=0.35)
    # Stage 2: openings — dormitory door/window rhythm along porch
    Bk=((8.85,-4.5),(-8.85,-4.5)); F=((-8.85,4.5),(8.85,4.5))
    for u in (-7.6,-5.4,5.4,7.6):
        s.win(Bk,(8.85-u)/17.7,1.0,0.3,2.6,'door'); s.win(F,(u+8.85)/17.7,0.95,1.0,2.7)
    for u in (-6.5,6.5): s.win(Bk,(8.85-u)/17.7,0.9,1.0,2.7)
    s.win(Bk,0.5,1.4,0.3,2.9,'door')
    for t in (0.38,0.5,0.62): s.win(((-3.2,-4.8),(3.2,-4.8)),t,0.95,4.3,6.0)
    s.win(((-3.2,-4.8),(3.2,-4.8)),0.5,0.8,6.7,7.6)  # center gable window
    # Stage 3: refinement — full-length porch (within piece), chimneys (5 of 9 documented)
    s.box(-8.85,8.85,-6.6,-4.5,2.95,3.18,mat='roof'); s.box(-8.85,8.85,-6.6,-4.5,0.12,0.34,mat='trim')
    for u in (-8.5,-6.4,-4.3,-2.1,0,2.1,4.3,6.4,8.5): s.column(u,-6.4,0.34,2.95,0.10,mat='trim')
    for u in (-7.5,-4.6,4.6,7.5): s.chimney(u,0,4.2,6.6,0.75,mat='accent')
    s.chimney(0,1.5,6.4,9.0,0.85,mat='accent')
    s.steps(Bk,0.5,w=2.4,top=0.34,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.5m/total 8.2m inferred from documented storey count and form; Overture height 3.8718526363372803 not directly used.",photo_credit="see README evidence")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
