#!/usr/bin/env python3
"""Warren Post Office (03001460), 236 S. Main St. (US 63B), Warren.
Evidence: NPS nomination Section 7 read; Photos PDF not digitized (placeholder), nomination photos in Text PDF viewed where noted. 1935-36 one-storey Colonial Revival brick post office, NW corner Main/Church, essentially square plan with basement, flat roof behind brick parapet with concrete cornice/capping, brick quoins, beltcourse. East front: central entrance with semicircular spider-web fanlight, concrete surround/keystone, broad stairs with metal railings, lamps, two 8/8 windows each side, inscription band above cornice (lettering not modelled), cornerstone SE. South: lobby three 8/8 windows, indented workspace four 8/8 with 4-pane transoms, loading-dock wing with open porch/recessed panel and two 6/6 above. West rear: open loading dock with brick columns, metal posts, flat awning, three bays above (two 6/6 + recessed panel), flanking 8/8 windows. South-facade photo viewed.
MATCH: REJECTED point-in candidate 868a38c5 (score 90, 4104 m2 merged block extending 97 m north - not the square-plan post office). Chosen ada3cdee score 27.2, dist 12.8 m south of NRHP point, 475.3 m2, 29.6x17.9 m, east front aligned on Main, south side to Church St, long south elevation matches lobby+workspace+dock bay count. Assumptive nearest defensible <=25 m, identity_held, confidence moderate-high. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0 deg, v perpendicular. No procedural generator; explicit dimensions from evidence."""
import math, sys
from pathlib import Path
REF="03001460"; NAME="Warren Post Office"; GERS="ada3cdee-8103-48e8-ab2d-088cb823994e"
ANG=0; EAVE=5.6; TOTAL=6.0
WALL=[0.55, 0.32, 0.26, 1]; ROOF=[0.3, 0.3, 0.32, 1]; ACCENT=[0.18, 0.22, 0.28, 1]; TEXTURE="brick"
ANCHOR=(-92.06460209,33.61259306)
FOOTPRINTS=[
 {'gersId': 'ada3cdee-8103-48e8-ab2d-088cb823994e', 'version': 2, 'outline': [[-92.0646581, 33.6125122], [-92.0643919, 33.612512], [-92.0643917, 33.612674], [-92.0646472, 33.6126742], [-92.0646473, 33.6126282], [-92.0647112, 33.6126283], [-92.0647113, 33.6125578], [-92.064658, 33.6125578], [-92.0646581, 33.6125122]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000fa3aba5b230457c054b3bdcc66ce4040262834ff1e0457c02b3410cb66ce404091685dfe1e0457c0048e041a6cce4040ca71022e230457c02e0db21b6cce404095d16d2e230457c0becdd1996ace4040d6eb713a240457c0528da89a6ace4040a04bdd3a240457c071f4424b68ce40402fdb4e5b230457c071f4424b68ce4040fa3aba5b230457c054b3bdcc66ce4040",-92.06460209,33.61259306)
T,_th=uv_transform(ANG)
def seg(u0,v0,u1,v1): return ((u0,v0),(u1,v1))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: square-plan block, flat roof behind parapet
    s.walls(-10,19.5,-9,9,0,5.6); s.box(-10,19.5,-9,9,5.6,6.0,mat='roof')
    # Stage 2: openings
    F=seg(19.5,-9,19.5,9); S=seg(19.5,-9,-10,-9); N=seg(-10,9,19.5,9); W=seg(-10,9,-10,-9)
    s.win(F,0.5,1.6,0.6,3.0,'door'); s.win(F,0.5,1.7,3.2,4.1,'arch')
    for t in (0.12,0.3,0.7,0.88): s.win(F,t,1.2,1.4,3.9)
    for t in (0.12,0.24,0.36,0.55,0.66,0.77,0.88): s.win(S,t,1.2,1.4,3.9)
    for t in (0.15,0.3,0.45,0.6,0.75,0.9): s.win(N,t,1.2,1.4,3.9)
    for t in (0.18,0.5,0.82): s.win(W,t,1.2,1.4,3.6)
    s.win(W,0.5,4.5,0.2,2.8,'door')
    # Stage 3: quoins, beltcourse, cornice, inscription band, dock, stairs, lamps
    s.band(-10,19.5,-9,9,0.9,1.15,mat='wall',off=0.09)
    s.band(-10,19.5,-9,9,4.9,5.25,mat='trim',off=0.1)
    for u,v in ((-10,-9),(19.5,-9),(19.5,9),(-10,9)): s.box(u-0.4,u+0.4,v-0.4,v+0.4,0,5.6,mat='wall')
    s.box(19.5,19.65,-5,5,5.3,5.75,mat='trim')
    s.box(-11.8,-10,-4,4,3.0,3.25,mat='roof')
    for v in (-3.5,0,3.5): s.column(-11.5,v,0,3.0,0.14,mat='trim')
    s.steps(F,0.5,w=3.2,top=0.6,n=3)
    for v in (-2.2,2.2): s.box(19.5,19.85,v-0.15,v+0.15,3.4,3.9,mat='accent')
    s.chimney(-2,0,5.6,7.0,0.8)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.6m/total 6.0m inferred from nomination form, storeys and photo proportion; Overture height 5.860014915466309 not used directly.",photo_credit="NRHP nomination Text PDF photos (Photos PDF not digitized)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
