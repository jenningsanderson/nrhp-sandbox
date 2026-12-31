#!/usr/bin/env python3
"""Crossett Post Office (02001673), 125 Main St., Crossett, Ashley County, Arkansas.
Evidence: 1939-40 WPA one-story light-green stucco (full basement), International/Art Deco with Greek Revival references; square main block + rear T loading dock; west front: granite steps, limestone abutments with lamp posts, red-marble doorway surround, 65-pane tinted glass grid around entry, frieze lettering, pediment with copper ornament and flanking copper cornices, limestone base coping; large windows with limestone sills/marble accents on sides; south basement entry; east loading dock; metal gable roof on main section, flat built-up roof at rear. Section 7 read; photo pages in Text PDF viewed (Photos PDF is placeholder).
MATCH: score 39.3, dist 0.7 m, area 377.5 m2, margin 22.8 over next candidate; outline = square main block west + narrow east dock strip, matching nomination plan. Identity confident.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 0 deg from east.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="02001673"; NAME="Crossett Post Office"; GERS="9263ee62-eb61-4927-a527-182844c7a16f"
ANG=0; EAVE=4.6; TOTAL=6.4
WALL=[0.62, 0.72, 0.62, 1]; ROOF=[0.45, 0.52, 0.5, 1]; ACCENT=[0.45, 0.18, 0.16, 1]; TEXTURE="stucco"
ANCHOR=(-91.96109778,33.13412704)
FOOTPRINTS=[
 {'gersId': '9263ee62-eb61-4927-a527-182844c7a16f', 'version': 4, 'outline': [[-91.9612839, 33.1342171], [-91.9612804, 33.1340476], [-91.9610861, 33.1340504], [-91.9610873, 33.1341099], [-91.9610403, 33.1341106], [-91.9610403, 33.1341083], [-91.9609866, 33.1341091], [-91.9609874, 33.1341495], [-91.961092, 33.134148], [-91.9610935, 33.1342199], [-91.9612839, 33.1342171]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b000000f72ae8ac85fd56c03088a3062e9140404b123a9e85fd56c0bc0dc57828914040f908466f82fd56c0030242902891404076864e7482fd56c0f04861832a914040d5a82caf81fd56c0028640892a914040d5a82caf81fd56c0a34ff5752a9140403bb9f0cd80fd56c04a4cab7c2a9140408eb74bd180fd56c02ba391cf2b9140409f1c058882fd56c07369fcc22b9140407cb94f8e82fd56c0777c201e2e914040f72ae8ac85fd56c03088a3062e914040",-91.96109778,33.13412704)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing (main square west, dock T east)
    s.walls(-17.2,0.6,-8.7,10.2,0,4.6)
    s.roof_gable(-17.2,0.6,-8.7,10.2,4.6,6.4,axis='u',over=0.25)
    s.walls(0.6,10.4,-2.0,2.5,0,3.6)
    s.box(0.4,10.6,-2.2,2.7,3.6,3.85,mat='roof')  # flat built-up rear roof
    # STAGE2 openings/features
    W=((-17.2,10.2),(-17.2,-8.7)); Sf=((0.6,-8.7),(-17.2,-8.7)); Nf=((-17.2,10.2),(0.6,10.2)); Ef=((10.4,-2.0),(10.4,2.5))
    s.win(W,0.5,1.6,0.35,3.1,'door')  # red-marble doorway, glass door
    for t in (0.30,0.70): s.win(W,t,3.4,0.9,4.0)  # tinted glass grid panels
    for t in (0.14,0.86): s.win(W,t,1.4,1.1,3.6)
    for t in (0.2,0.45,0.7,0.9): s.win(Sf,t,1.8,1.1,3.7); s.win(Nf,t,1.8,1.1,3.7)
    s.win(Sf,0.08,1.4,0.1,2.2,'door')  # south basement entry
    s.win(Ef,0.5,1.4,0.3,2.6,'door')  # dock/back door
    # STAGE3 materials/refinement
    s.band(-17.2,0.6,-8.7,10.2,0,0.55,mat='trim',off=0.08)  # limestone base coping
    s.band(-17.2,0.6,-8.7,10.2,4.25,4.6,mat='trim',off=0.09)  # copper cornice/frieze
    s.box(-17.65,-17.1,-3.6,5.1,4.6,5.15,mat='trim')  # pediment block (lettering not modelled)
    s.pyramid(-17.35,0.75,0.35,4.3,5.15,5.75,mat='accent')  # pediment cap/copper ornament read
    s.steps(W,0.5,w=3.0,top=0.4,n=3)
    for v in (-1.6,3.1):
        s.box(-18.3,-17.6,v-0.45,v+0.45,0,0.95,mat='trim')  # limestone abutments
        s.column(-17.95,v,0.95,2.7,0.07,mat='accent')  # lamp posts
    s.box(8.6,11.2,-2.4,2.9,0,0.8,mat='trim')  # loading dock platform
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.6m/total 6.4m from nomination form/photo proportion (see README gaps).",photo_credit="NRHP nomination Text PDF photo pages / secondary as noted")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
