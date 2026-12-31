#!/usr/bin/env python3
"""Gorton, Caleb, House (83000168), Warwick, Kent County, RI.
Evidence: ca.1790 Federal, rectangular 2.5-story gable-roofed timber-framed, brick central chimney (45-degree plan, twists parallel above roof), fieldstone foundation, rear ell (kitchen/laundry/garage, later northward extension), aluminum siding over intact frames, five-bay east facade, central Greek Revival entrance with paneled pilasters/entablature. Photo ph-1 facing west: 5 bays both floors, dark window trim, sidelights, centre chimney behind ridge.
Match: Chosen 28ba70d6 score 36.8 dist 3.2m area 99.7m2; notched outline = main block east (11m facade) + rear ell west/north, converging with text plan; margin over 222f1975 (20.3, 19.7m, 137.6m2 west neighbour) and d349d167 (18.2, 21.8m north). Score >=34 with margin; identity accepted, anchor unverified.
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 82 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement (candidate)."""
import sys
from pathlib import Path
REF="83000168"; NAME="Gorton, Caleb, House"; GERS="28ba70d6-4077-41cc-a623-87ed02aa5e5a"
ANG=82; EAVE=6.2; TOTAL=9.0
WALL=[0.9, 0.88, 0.84]; ROOF=[0.3, 0.28, 0.27]; ACCENT=[0.14, 0.14, 0.14]; TEXTURE="clapboard"
ANCHOR=(-71.46412490, 41.70860205)
FOOTPRINTS=[
 {'gersId': '28ba70d6-4077-41cc-a623-87ed02aa5e5a', 'version': 4, 'outline': [[-71.4640517, 41.7086557], [-71.4642017, 41.7086401], [-71.4641919, 41.7085871], [-71.4641366, 41.7085928], [-71.4641311, 41.7085634], [-71.4640364, 41.7085732], [-71.4640517, 41.7086557]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000cec9e605b3dd51c0dfcfdf3ab5da4440d90f0c7bb5dd51c02c1103b8b4da44405c64f151b5dd51c00a6f6afbb2da44401b78ff69b4dd51c02d173b2bb3da44409ee3ed52b4dd51c040129b34b2da4440d489bac5b2dd51c03969d086b2da4440cec9e605b3dd51c0dfcfdf3ab5da4440",-71.46412490,41.70860205)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # stage-1 massing: main block u -4.3..6.7 (facade east v=-6), rear ell west v 0.8..6.9
    s.walls(-4.3,6.7,-6.2,0.8,0,6.2); s.roof_gable(-4.3,6.7,-6.2,0.8,6.2,9.0,axis="u")
    s.walls(-2.4,3.3,0.8,6.7,0,3.6); s.roof_gable(-2.4,3.3,0.8,6.7,3.6,5.4,axis="v")
    # STAGE2
    for u in (-3.2,-1.0,3.4,5.6):
        s.win(((-4.3,-6.2),(6.7,-6.2)),(u+4.3)/11.0,0.95,1.0,3.1); s.win(((-4.3,-6.2),(6.7,-6.2)),(u+4.3)/11.0,0.95,3.9,5.9)
    s.win(((-4.3,-6.2),(6.7,-6.2)),0.5,0.95,3.9,5.9); s.win(((-4.3,-6.2),(6.7,-6.2)),0.5,1.25,0.15,2.85,"door")
    for u in (0.35,2.05): s.win(((-4.3,-6.2),(6.7,-6.2)),(u+4.3)/11.0,0.42,0.9,2.7)
    for v in (-4.2,-1.2):
        s.win(((6.7,-6.2),(6.7,0.8)),(v+6.2)/7.0,0.9,1.0,3.0); s.win(((6.7,-6.2),(6.7,0.8)),(v+6.2)/7.0,0.9,3.9,5.8)
        s.win(((-4.3,0.8),(-4.3,-6.2)),(v+6.2)/7.0,0.9,3.9,5.8)
    for u in (-1.2,1.6): s.win(((-2.4,6.7),(3.3,6.7)),(u+2.4)/5.7,0.9,0.9,2.6)
    s.win(((3.3,0.8),(3.3,6.7)),0.5,2.4,0.15,2.7,"door")  # garage in ell
    s.chimney(1.2,-2.7,7.8,10.1,w=1.25,mat="accent")
    s.steps(((-4.3,-6.2),(6.7,-6.2)),0.5,w=1.9,top=0.4,n=3)
    # STAGE3
    s.band(-4.3,6.7,-6.2,0.8,5.95,6.22,mat="trim",off=0.09); s.band(-4.3,6.7,-6.2,0.8,0,0.55,mat="accent",off=0.07)
    for u in (0.15,2.25): s.box(u-0.14,u+0.14,-6.42,-6.18,0.15,3.15,mat="trim")
    s.box(-0.05,2.45,-6.55,-6.15,3.15,3.5,mat="trim")  # Greek Revival entablature
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.2m/ridge 9.0m from 2.5 stories + photo; Overture h6.76 ML under-read.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
