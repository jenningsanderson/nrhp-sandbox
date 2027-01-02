#!/usr/bin/env python3
"""Brinegar Cabin (72000922), At mi. 238.5, Blue Ridge Pkwy., Whitehead.
Evidence: One-story log house covered with lapped siding on uncoursed fieldstone foundation, gable roof with early wooden shingles; only front (east) opening is central board-and-batten entrance with plain heavy surround; tiny window beside large stone chimney on south end, slightly larger 6/2 sash on north wall, rectangular louvred vent near north gable apex; rear (west) shed addition with smaller stone chimney south side, central rear door flanked by 4/2 sash windows; frame outbuilding NW not modelled. NPS Text+Photos PDFs digitized: Section 7 read, photo 1 viewed (steep wood-shingle roof, massive south stone chimney, horizontal siding, central front door).
MATCH: score 37.8, name-sim 1.00 'Brinegar Cabin', area 59.2 m2; Spring house (8.5 m2) rejected as outbuilding. NRHP point 27.2 m from footprint (locator offset); name+form converge.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 89.3deg, W=8.6m D=6.2m.
No procedural generator; explicit dimensions from evidence above; heights inferred from storey count/form unless noted."""
import math, sys
from pathlib import Path
REF="72000922"; NAME='Brinegar Cabin'; GERS="2cc61498-fcda-4a7a-ab9e-98853fa20c0f"
ANG=89.3; EAVE=2.8; TOTAL=4.9; W=8.6; D=6.2
WALL=[0.42, 0.33, 0.24, 1]; ROOF=[0.48, 0.42, 0.34, 1]; ACCENT=[0.38, 0.34, 0.3, 1]; TEXTURE="wood"
ANCHOR=(-81.14573359,36.41867520)
FOOTPRINTS=[
 {'gersId': '2cc61498-fcda-4a7a-ab9e-98853fa20c0f', 'version': 1, 'outline': [[-81.1456981, 36.4187369], [-81.1457671, 36.4187376], [-81.1457683, 36.4186596], [-81.145754, 36.4186594], [-81.1457542, 36.4186454], [-81.145714, 36.418645], [-81.1457138, 36.4186589], [-81.1456992, 36.4186588], [-81.1456981, 36.4187369]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000b8a51f1e534954c07090b52b993542404cd5873f544954c082cd943199354240c9529044544954c0061445a396354240b7d09508544954c0dd9497a1963542404c906c09544954c078cf262c963542407024d060534954c024d1cb2896354240db64f95f534954c0f4d6659d963542406ac3bc22534954c060178f9c96354240b8a51f1e534954c07090b52b99354240",-81.14573359,36.41867520)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: massing (u N-S 8.6 main block, v E-W; front east at -v, rear shed west at +v within footprint depth)
    s.walls(-4.3,4.3,-3.1,1.1,0,2.8); s.roof_gable(-4.3,4.3,-3.1,1.1,2.8,4.9,axis='u',over=0.35)
    s.walls(-3.6,3.6,1.1,3.1,0,2.3); s.roof_shed_v(-3.6,3.6,1.1,3.1,2.95,2.3,over=0.25)
    # Stage 2: openings
    Bk=((4.3,-3.1),(-4.3,-3.1)); F=((-3.6,3.1),(3.6,3.1))
    s.win(Bk,0.5,1.05,0.15,2.25,'door')                      # sole front opening
    s.win(F,0.5,1.0,0.15,2.1,'door')
    for t in (0.22,0.78): s.win(F,t,0.8,1.0,1.95)            # 4/2 rear sash
    s.win(((-4.3,1.1),(-4.3,-3.1)),0.72,0.55,1.15,1.8)      # tiny window beside south chimney
    s.win(((4.3,-3.1),(4.3,1.1)),0.5,0.85,1.0,2.0)          # 6/2 north window
    s.win(((4.3,-3.1),(4.3,1.1)),0.5,0.7,3.55,4.25)         # north gable louvred vent
    # Stage 3: refinement
    s.chimney(-4.75,-1.0,0,5.9,1.55,mat='accent')            # massive south stone chimney
    s.chimney(-3.9,2.1,0,4.1,1.0,mat='accent')               # smaller shed chimney
    s.band(-4.3,4.3,-3.1,1.1,0,0.45,mat='accent',off=0.07)   # fieldstone foundation
    s.steps(Bk,0.5,w=1.6,top=0.3,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 2.8m/total 4.9m inferred from documented storey count and form; Overture height None not directly used.",photo_credit="see README evidence")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
