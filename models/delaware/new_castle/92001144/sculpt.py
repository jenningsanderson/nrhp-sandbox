#!/usr/bin/env python3
"""Cloud, Abner, House (14 Ravine Rd., Brandywine Hundred, Wilmington).
Evidence: NPS Text Section 7 + Photos viewed (cache-NC33). 'L-shape stone, vernacular Federal style dwelling' ca.1822: two-story side-gable double-pile main section, two-story original kitchen wing on north endwall with facade recessed (depth little more than half main), one-story 20th-c. modern kitchen wing beyond; screened shed porch in recess. Uncoursed fieldstone, wood-shingle gables, interior brick chimneys at south endwall and kitchen ridge, box cornice. Main facade 3 bays: 9/9 first, 9/6 second, side-hall 8-panel door with semicircular fanlight + gabled hood on Doric columns. Photo p.1 facade viewed (main left, kitchen centre, modern right). Contributing outbuilding/shed not modelled.
MATCH: Top candidate chosen: exact name 'Abner Cloud House', point-in-footprint. Footprint rectangle includes screened porch in the recess; main/kitchen split at u=-2 and modern wing at u=3.9 inferred from photo proportions (labelled). Anchor = footprint ring vertex-mean, unverified.
Frame u at 39 deg from east, v 90 deg CCW; no procedural generator;
explicit dimensions from evidence above. Unseen elevations follow the
documented bay rhythm; inferred splits are labelled in the docstring/README.
"""
import math, sys
from pathlib import Path
REF="92001144"; NAME="Cloud, Abner, House"; GERS="ba389a63-0802-405d-acc5-e067ac545882"
ANG=39; EAVE=6.2; TOTAL=9.8
WALL=[0.62, 0.6, 0.55, 1]; ROOF=[0.42, 0.36, 0.3, 1]; ACCENT=[0.16, 0.18, 0.2, 1]; TEXTURE="ashlar"
ANCHOR=(-75.47976455, 39.814951433333334)
FOOTPRINTS=[
 {'gersId': 'ba389a63-0802-405d-acc5-e067ac545882', 'version': 2, 'outline': [[-75.4796885, 39.8149857], [-75.4797409, 39.815035], [-75.4799107, 39.8149288], [-75.4798315, 39.8148541], [-75.4796944, 39.8149398], [-75.4797213, 39.8149652], [-75.4796885, 39.8149857]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("010300000001000000070000001bf16437b3de52c0951a907351e843406e032d13b4de52c0350c1f1153e8434008605edbb6de52c0c54840964fe84340cd052e8fb5de52c079419f234de84340c2042450b3de52c0b99a86f24fe8434074acf7c0b3de52c066b098c750e843401bf16437b3de52c0951a907351e84340",-75.47976455,39.814951433333334)
T,_th=uv_transform(ANG)

def massing(s):
    s.walls(-11.3,-2.0,-4.8,5.9,0,6.2); s.roof_gable(-11.3,-2.0,-4.8,5.9,6.2,9.0,axis="u",over=0.4)  # main
    s.walls(-2.0,3.9,-1.1,5.9,0,5.6); s.roof_gable(-2.0,3.9,-1.1,5.9,5.6,8.0,axis="u",over=0.4)  # kitchen wing, facade recessed
    s.walls(3.9,7.4,-1.1,5.9,0,3.2,mat='trim'); s.roof_gable(3.9,7.4,-1.1,5.9,3.2,5.3,axis="u",over=0.35)  # modern stucco wing
    s.roof_shed_v(-2.0,3.9,-4.8,-1.1,2.85,3.45,over=0.15)  # screened porch in recess
def openings(s):
    W=lambda p,q,ts,w,h0,h1,k="rect": [s.win((p,q),t,w,h0,h1,k) for t in ts]
    W((-2.0,-4.8),(-11.3,-4.8),[0.5,0.8],1.05,1.0,3.1); W((-2.0,-4.8),(-11.3,-4.8),[0.2,0.5,0.8],1.0,3.9,5.7)
    s.win(((-2.0,-4.8),(-11.3,-4.8)),0.2,1.25,0.15,3.3,"arch")  # side-hall door + fanlight
    W((3.9,-1.1),(-2.0,-1.1),[0.28],1.0,1.0,3.0); s.win(((3.9,-1.1),(-2.0,-1.1)),0.72,1.15,0.15,3.0,"door")
    W((3.9,-1.1),(-2.0,-1.1),[0.28,0.72],1.0,3.8,5.3)
    W((7.4,-1.1),(3.9,-1.1),[0.35,0.7],1.1,1.0,2.7)
    W((-11.3,5.9),(-2.0,5.9),[0.25],1.0,1.0,3.1); W((-11.3,5.9),(-2.0,5.9),[0.25,0.62],0.95,3.9,5.7)
    s.win(((-11.3,5.9),(-2.0,5.9)),0.85,1.2,0.15,3.0,"door")  # rear entry
    W((-2.0,5.9),(3.9,5.9),[0.28,0.72],1.0,1.0,3.0); W((-2.0,5.9),(3.9,5.9),[0.28,0.72],1.0,3.8,5.3)
    W((3.9,5.9),(7.4,5.9),[0.3],1.0,1.0,2.7); s.win(((3.9,5.9),(7.4,5.9)),0.72,1.1,0.15,2.7,"door")
    for v in (-3.2,4.3):  # south endwall corners + attic
        s.win(((-11.3,5.9),(-11.3,-4.8)),(5.9-v)/10.7,1.0,1.0,3.1); s.win(((-11.3,5.9),(-11.3,-4.8)),(5.9-v)/10.7,0.95,3.9,5.7)
    s.win(((-11.3,5.9),(-11.3,-4.8)),0.5,0.85,6.6,8.0)
    W((7.4,-1.1),(7.4,5.9),[0.35,0.55,0.8],0.95,1.0,2.7)  # modern north endwall
def refine(s):
    s.band(-11.3,-2.0,-4.8,5.9,5.95,6.2,mat='trim',off=0.09); s.band(-2.0,3.9,-1.1,5.9,5.35,5.6,mat='trim',off=0.09)
    for u in (-1.7,0.9,3.6): s.column(u,-4.55,0,2.85,0.09)  # porch posts
    s.roof_gable(-5.4,-3.2,-5.9,-4.7,3.45,4.25,axis="v",over=0.12)  # door hood
    s.column(-5.15,-5.65,0,3.45,0.1); s.column(-3.45,-5.65,0,3.45,0.1)
    s.roof_gable(-5.2,-3.0,5.8,7.0,3.3,4.15,axis="v",over=0.12)  # rear portico
    for u in (-5.0,-3.2): s.column(u,6.75,0,3.3,0.09)
    s.chimney(-10.4,0.55,7.0,9.8,w=0.95,mat='wall'); s.chimney(2.9,2.4,6.2,8.8,w=0.9,mat='wall')

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Main eave 6.2/ridge 9.0, kitchen eave 5.6/ridge 8.0, chimneys 9.8 m from 9.5-ft first-floor ceilings (text) + photo; Overture height 5.71 m below ridge.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
