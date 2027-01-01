#!/usr/bin/env python3
"""Webster County Courthouse (80001262), Courthouse Sq., Preston.
Evidence: 1915 Neoclassical brick courthouse, stone trim, projecting tetrastyle entrance with full entablature/pediment, hipped roof with belvedere, interior molded chimneys, first-floor rectangular windows striped flat stone/brick lintels, second-story round-arched windows emphasized keystones/voussoirs, denticulated cornice. Photos PDF is 1-page not-digitized placeholder; text-only evidence, bay count inferred from footprint width.
MATCH: score130 point-in-footprint name-sim1.00, margin111.7, area472m2; footprint shows projecting entrance bay. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 180deg, footprint u -13.4..13.3m v -13.1..6.7m.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="80001262"; NAME='Webster County Courthouse'; GERS="7bfac1ab-79fb-4961-83d5-86c60b48c493"
ANG=180; EAVE=8.5; TOTAL=13.6; W=26.6; D=19.8
U0=-13.36; U1=13.26; V0=-13.13; V1=6.68
WALL=[0.52, 0.3, 0.22, 1]; ROOF=[0.3, 0.3, 0.32, 1]; ACCENT=[0.88, 0.85, 0.78, 1]; TEXTURE="brick"
ANCHOR=(-84.53707604,32.06635371)
FOOTPRINTS=[
 {'gersId': '7bfac1ab-79fb-4961-83d5-86c60b48c493', 'version': 2, 'outline': [[-84.5369344, 32.0664705], [-84.5372151, 32.0664725], [-84.5372166, 32.0663245], [-84.5371422, 32.066324], [-84.5371425, 32.0662943], [-84.537011, 32.0662933], [-84.5370107, 32.0663256], [-84.5369358, 32.066325], [-84.5369344, 32.0664705]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000090000003c061a225d2255c00bd3f71a82084040b65a71bb612255c0accabe2b8208404092f7bbc1612255c037363b527d0840404c93ad89602255c04f78094e7d084040abb2ef8a602255c0a334e5547c084040e8a562635e2255c0d2b8814c7c084040888620625e2255c09c71755b7d0840404d43f9275d2255c01ff46c567d0840403c061a225d2255c00bd3f71a82084040",-84.53707604,32.06635371)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: main block, entrance projection, belvedere
    s.walls(-13,13,-13,3,0,8.5); s.roof_hip(-13,13,-13,3,8.5,11.2,5.0,over=0.5)
    s.walls(-6,6,3,6.5,0,8.5); s.roof_gable(-6.6,6.6,2.8,7.0,8.5,10.4,axis='v',over=0.25)
    for u in (-5,-1.7,1.7,5): s.column(u,6.7,0.6,8.3,0.34)
    s.walls(-2.2,2.2,-7.5,-3.5,10.6,12.4); s.pyramid(0,-5.5,2.7,2.5,12.4,13.6)
    # Stage 2: openings
    F=((-13,3),(13,3)); P=((-6,6.5),(6,6.5)); Bk=((13,-13),(-13,-13))
    s.win(P,0.5,1.8,0.5,3.8,'door')
    for t in (0.12,0.3,0.7,0.88): s.win(P,t,1.15,1.2,3.9); s.win(P,t,1.15,4.9,7.6,'arch')
    for t in (0.07,0.18,0.82,0.93): s.win(F,t,1.15,1.2,3.9); s.win(F,t,1.15,4.9,7.6,'arch')
    for seg in (((-13,3),(-13,-13)),((13,-13),(13,3)),Bk):
        for t in (0.2,0.4,0.6,0.8): s.win(seg,t,1.15,1.2,3.9); s.win(seg,t,1.15,4.9,7.6,'arch')
    Bf=((-2.2,-3.5),(2.2,-3.5))
    for t in (0.3,0.7): s.win(Bf,t,0.8,10.9,12.1,'arch')
    # Stage 3: refinement
    s.band(-13,13,-13,3,8.05,8.5,mat='trim',off=0.12); s.band(-13,13,-13,3,4.25,4.5,mat='trim',off=0.08)
    s.box(-6.6,6.6,6.35,7.05,7.9,8.45,mat='trim')
    s.chimney(-8,-8,9.6,11.6,0.85); s.chimney(8,-8,9.6,11.6,0.85)
    s.steps(P,0.5,w=3.6,top=0.6,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.5m/total 13.6m from nomination form, photo proportion and footprint scale; Overture ML height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
