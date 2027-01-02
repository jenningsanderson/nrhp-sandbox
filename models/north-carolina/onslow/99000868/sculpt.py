#!/usr/bin/env python3
"""Yopps Meeting House (99000868), NC 172, jct. with Sneads Ferry Rd., Sneads Ferry.
Evidence: cache-shared NPS PDFs are not-digitized placeholders. Substitute: NC HPO
nomination ON0586 Section 7 text read via web extract. c.1890 one-story rectangular frame
Primitive Baptist meeting house, steep gable-front roof, white plain-edge weatherboarding,
square corner boards with Greek Revival molded caps, curvilinear verge boards, metal roof
(post-1996 replacement), rests on lightwood posts. East front: two entrances, five-panel
doors, triangular louvered transoms, diamond attic vent high centre. North/south sides:
six-over-six sash. Rear west: two four-panel doors flanking small six-over-six pulpit
window. Interior approx 30x44 ft (9.1x13.4m), matching 10.8x14.4m footprint. Side window
count (4/side) inferred; no photos viewed.
MATCH: sole candidate, named 'Yopps Church', score 27.6, dist 25.3m, area 156.4m2.
Borderline vs 25m rule but name + size + sole-candidate convergence is defensible;
identity flagged. u at -62deg toward SE front gable (+u end). Anchor = ring vertex-mean.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="99000868"; NAME="Yopps Meeting House"; GERS="e645a422-d2c5-417a-ad5c-cc967ed60523"
ANG=-62.0; EAVE=3.7; TOTAL=6.9
WALL=[0.94, 0.93, 0.89, 1]; ROOF=[0.62, 0.65, 0.66, 1]; ACCENT=[0.2, 0.24, 0.26, 1]; TEXTURE="wood"
ANCHOR=(-77.404080125,34.558833899999996)
FOOTPRINTS=[
 {'gersId': 'e645a422-d2c5-417a-ad5c-cc967ed60523', 'version': 2, 'outline': [[-77.4040642, 34.558914], [-77.4041688, 34.5588694], [-77.404096, 34.5587538], [-77.4039915, 34.5587984], [-77.4040642, 34.558914]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000001f1730dc5953c066a3737e8a4741401184d0e6dd5953c019de510889474140711c78b5dc5953c003c2983e854741402b172affda5953c05087bab486474140001f1730dc5953c066a3737e8a474140",-77.404080125,34.558833899999996)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-7.2,7.2,-5.4,5.4,0.35,EAVE)  # one-story frame meeting house on posts
    s.roof_gable(-7.2,7.2,-5.4,5.4,EAVE,TOTAL,axis="u",over=0.35)  # steep gable-front, metal
    s.box(-7.35,7.35,-5.55,5.55,0,0.35,mat='trim')  # lightwood-post foundation plinth
    Fr=((7.2,-5.4),(7.2,5.4)); Rr=((-7.2,5.4),(-7.2,-5.4))
    N=((-7.2,5.4),(7.2,5.4)); S=((7.2,-5.4),(-7.2,-5.4))
    for t in (0.32,0.68): s.win(Fr,t,1.05,0.35,2.55,'door')  # twin east entrances
    s.win(Fr,0.5,0.85,4.55,5.55,'disc')  # diamond attic vent (disc approx)
    for seg in (N,S):
        for t in (0.18,0.39,0.61,0.82): s.win(seg,t,0.95,1.25,3.15)  # 6/6 sash, count inferred
    for t in (0.3,0.7): s.win(Rr,t,1.0,0.35,2.45,'door')  # rear doors
    s.win(Rr,0.5,0.75,1.45,2.75)  # pulpit window
    for u in (-7.2,7.2):
        for v in (-5.4,5.4): s.box(u-0.14,u+0.14,v-0.14,v+0.14,0.35,EAVE,mat='trim')  # corner boards
    s.band(-7.2,7.2,-5.4,5.4,3.45,3.7,mat='trim',off=0.09)  # fascia / verge-board line
    for t in (0.32,0.68):
        s.box(7.18,7.34,-5.4+10.8*t-0.55,-5.4+10.8*t+0.55,2.55,3.05,mat='accent')  # triangular transom approx
    s.steps(((7.2,-5.4),(7.2,5.4)),0.5,w=4.6,top=0.35,n=2)  # concrete front steps
    s.steps(((-7.2,5.4),(-7.2,-5.4)),0.5,w=4.2,top=0.35,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.7m, ridge 6.9m inferred from one-story steep gable-front form over 10.8m width; Overture height 3.87m not used as total.",photo_credit="NC HPO nomination ON0586 text read via web extract; NPS PDF not digitized, no photos viewed")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
