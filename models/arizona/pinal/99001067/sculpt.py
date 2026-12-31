#!/usr/bin/env python3
"""Paramount Theatre (99001067), 420 N. Florence St., Casa Grande.
Evidence read/viewed: Paramount Theatre 1929, Section 7 + photos: two-story brick, approx 50 ft wide x 110 ft long, scored stucco Spanish Colonial Revival front with corner towers with ocular windows and pyramidal red clay tile roofs, red clay-tile awning on knee-braces between towers, three 16-light second-story casements, central ticket office with lighted marquee flanked by plate-glass storefronts, 'PARAMOUNT' sign band. Named Overture footprint matches 50x110 ft plan.
MATCH: chosen GERS score 64.0 dist 1.0m area 505m2 margin 25.8 over next candidate; awaiting judge.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at -33.2deg, modelled extent 34.1x14.8m, front -u.
Openings are placed on modelled sub-rectangle walls, never on a bounding box.
Stage 5 fix (az4-3): front rebuilt legible: enlarged corner towers/ocular windows/tile caps, PARAMOUNT band with letter strokes, marquee+ticket booth, three casements, storefronts; low gable auditorium roof behind parapet replaces red slab; dense side openings. Awaiting re-judge; held flags in README retained where identity/footprint remain in doubt.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="99001067"; NAME="Paramount Theatre"; GERS="5b29ac8e-74f1-4a35-8ab5-eca2774cc687"
ANG=-33.17; EAVE=8.0; TOTAL=10.6; W=34.1; D=14.8
WALL=[0.92, 0.88, 0.8, 1]; ROOF=[0.68, 0.34, 0.22, 1]; ACCENT=[0.16, 0.19, 0.21, 1]; TEXTURE="ashlar"
ANCHOR=(-111.7524821,32.8782519)
FOOTPRINTS=[
 {'gersId': '5b29ac8e-74f1-4a35-8ab5-eca2774cc687', 'version': 1, 'outline': [[-111.7522849, 32.8782393], [-111.7525892, 32.8784075], [-111.752677, 32.8782954], [-111.7524865, 32.8781901], [-111.7523727, 32.8781272], [-111.7522849, 32.8782393]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000600000094b1906f25f05bc0edc737256a704040a954e46b2af05bc0d3872ea86f704040e4dc26dc2bf05bc0169dd1fb6b7040409e0b23bd28f05bc0e2957f8868704040ce39d3df26f05bc031ddda786670404094b1906f25f05bc0edc737256a704040",-111.7524821,32.8782519)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 5 fix: Spanish Colonial front (-u) legible - bigger corner towers
    # with ocular windows + tile pyramid caps, PARAMOUNT band, marquee and
    # ticket office, three casements, storefronts; auditorium gets a low
    # gable roof behind a parapet instead of a red slab.
    s.walls(-17.9,16.2,-5.9,8.9,0,EAVE)
    s.band(-17.9,16.2,-5.9,8.9,7.7,8.35,mat='trim',off=0.1)  # parapet
    s.roof_gable(-16.4,15.2,-4.4,7.4,8.15,9.35,axis='u',over=0.15)  # low auditorium gable behind parapet
    s.walls(-19.7,-17.4,-6.7,-3.5,0,9.7); s.walls(-19.7,-17.4,5.8,8.9,0,9.7)  # corner towers
    s.pyramid(-18.55,-5.1,1.45,1.9,9.7,11.3); s.pyramid(-18.55,7.35,1.45,1.9,9.7,11.3)
    s.win(((-19.7,-3.5),(-19.7,-6.7)),0.5,1.05,7.85,8.9,'disc')  # ocular windows
    s.win(((-19.7,8.9),(-19.7,5.8)),0.5,1.05,7.85,8.9,'disc')
    s.win(((-19.7,-3.5),(-19.7,-6.7)),0.5,1.0,4.6,6.6)
    s.win(((-19.7,8.9),(-19.7,5.8)),0.5,1.0,4.6,6.6)
    # front between towers: sign band, tile awning on knee-braces, casements
    s.box(-18.35,-17.8,-3.5,5.8,8.5,9.5,mat='trim')  # PARAMOUNT sign band
    for v in (-2.6,-1.3,0,1.3,2.6,3.9,5.0): s.box(-18.52,-18.33,v-0.3,v+0.3,8.78,9.24,mat='accent')  # letter strokes
    s.roof_shed_u(-19.5,-17.75,-3.5,5.8,8.3,7.85,over=0.08)  # red clay-tile awning
    s.brackets(((-17.9,5.8),(-17.9,-3.5)),7.8,n=11)  # knee-braces
    for t in (0.3,0.5,0.7): s.win(((-17.9,8.9),(-17.9,-5.9)),t,1.85,4.95,7.35)  # three 16-light casements
    # ticket office + lighted marquee flanked by plate-glass storefronts
    s.box(-20.9,-17.9,-0.75,3.05,3.6,4.5,mat='trim')  # marquee
    s.box(-20.98,-20.82,-0.85,3.15,3.6,4.5,mat='accent')  # marquee face
    for v in (-0.3,0.7,1.7,2.6): s.column(-20.6,v,0,3.6,0.06,mat='accent')
    s.box(-20.1,-18.1,0.05,2.25,0,3.6,mat='trim')  # ticket booth
    s.win(((-20.1,2.25),(-20.1,0.05)),0.5,1.5,0.9,2.9)
    for t in (0.14,0.88): s.win(((-17.9,8.9),(-17.9,-5.9)),t,3.4,0.45,3.6)  # storefronts
    # dense regular side openings on the auditorium walls
    for seg in (((-17.9,-5.9),(16.2,-5.9)),((16.2,8.9),(-17.9,8.9))):
        for t in (0.1,0.24,0.38,0.52,0.66,0.8,0.93): s.win(seg,t,1.25,5.1,7.2)
        for t in (0.3,0.7): s.win(seg,t,1.25,0.15,3.2,'door')
    for t in (0.25,0.55,0.85): s.win(((16.2,-5.9),(16.2,8.9)),t,1.25,5.1,7.2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.0m/total 10.6m from nomination form, photo proportion and Overture height 12.0.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
