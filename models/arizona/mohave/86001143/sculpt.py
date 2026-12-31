#!/usr/bin/env python3
"""House at 105 Spring St. (86001143), 105 Spring St., Kingman.
Evidence: c.1911 Bungalow rusticated concrete-block house 30x40ft 1 story, medium gable asphalt shingles open bracketed eaves clapboard gables, single+triplet 4-arch/1-lite double-hung wood original, central single door flanked by single+triplet windows, gable-roof bracketed porch concrete floor stone columns/foundation, rear porch enclosed. Form+photo read/viewed.
MATCH: Chosen 223m2 score34.9 dist5.1m named Historic Cohenour House; area larger than 30x40ft (porch/addition) and 127m2 rival at 22.4m noted, identity_held. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 14.3m at -5.6deg, v depth 16.3m, front facade at +v unless noted in stage-3 comments.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="86001143"; NAME="House at 105 Spring St."; GERS="dde46680-eba5-4985-b25b-bd6e6b152a1b"
ANG=-5.6; EAVE=4.1; TOTAL=6.7; W=14.3; D=16.3
WALL=[0.66, 0.6, 0.53, 1]; ROOF=[0.46, 0.43, 0.4, 1]; ACCENT=[0.34, 0.29, 0.24, 1]; TEXTURE="ashlar"
ANCHOR=(-114.05760571,35.19235784)
FOOTPRINTS=[
 {'gersId': 'dde46680-eba5-4985-b25b-bd6e6b152a1b', 'version': 2, 'outline': [[-114.057687, 35.1923378], [-114.0576633, 35.1923359], [-114.0576658, 35.192315], [-114.0575569, 35.1923062], [-114.0575543, 35.1923272], [-114.0575309, 35.1923253], [-114.0575157, 35.1924514], [-114.0576718, 35.1924639], [-114.057687, 35.1923378]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000e199d024b1835cc06d6468869e9841407ceb68c1b0835cc0622c78769e9841404046e5cbb0835cc0dfc325c79d9841402fca2203af835cc0b5e8537d9d984140a10f3bf8ae835cc0cd107d2d9e9841409b801596ae835cc0c1d88c1d9e9841406ba05456ae835cc0e3885a3fa2984140b1b90fe5b0835cc08f1436a8a2984140e199d024b1835cc06d6468869e984140",-114.05760571,35.19235784)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-4.55,D2),(4.55,D2)); Bk=((4.55,-4.2),(-4.55,-4.2)); Lf=((-4.55,-4.2),(-4.55,D2)); Rt=((4.55,D2),(4.55,-4.2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-4.55,4.55,-4.2,D2,0,EAVE)  # documented 30x40ft core (9.1x12.3m)
    s.roof_gable(-4.55,4.55,-4.2,D2,EAVE,TOTAL,axis='u',over=0.45)
    # Stage 2: openings/features (on modelled walls)
    s.win(F,0.2,1.15,1.05,2.95,'rect')
    s.win(F,0.8,1.15,1.05,2.95,'rect')
    s.win(F,0.5,1.15,0.25,2.45,'door')
    s.win(Lf,0.25,1.15,1.05,2.95,'rect')
    s.win(Lf,0.5,1.15,1.05,2.95,'rect')
    s.win(Lf,0.75,1.15,1.05,2.95,'rect')
    s.win(Rt,0.25,1.15,1.05,2.95,'rect')
    s.win(Rt,0.5,1.15,1.05,2.95,'rect')
    s.win(Rt,0.75,1.15,1.05,2.95,'rect')
    s.win(Bk,0.33,1.15,1.05,2.95,'rect')
    s.win(Bk,0.67,1.15,1.05,2.95,'rect')
    # Stage 3: materials/refinement + documented features
    s.box(-3.4,3.4,D2,D2+2.1,0,0.4,mat='trim'); s.roof_gable(-3.4,3.4,D2-0.2,D2+2.2,3.35,4.55,axis='v',over=0.2)  # gable porch
    for u in (-3.1,3.1): s.column(u,D2+1.95,0.4,3.35,0.18,mat='accent')  # stone columns
    s.win(F,0.31,1.25,1.05,2.95); s.win(F,0.69,1.25,1.05,2.95)  # triplet windows flanking door
    s.steps(F,0.5,w=2.0,top=0.4,n=2)
    s.chimney(3.4,0,5.2,7.1,0.65)
    # Stage 5 fix: documented 30x40 core; remainder rear enclosed porch, low
    s.walls(-W2,W2,-D2,-4.2,0,2.7,mat='wall')  # rear enclosed porch/addition
    s.roof_shed_v(-W2,W2,-D2,-4.2,2.7,3.2,over=0.15)
    s.brackets(F,4.05,n=9)  # bracketed eaves
    for h in (1.2,2.0,2.8,3.6): s.band(-4.55,4.55,-4.2,D2,h,h+0.14,mat='accent',off=0.05)  # rusticated block coursing
    s.win(F,0.5,1.25,0.4,2.85,'door')
    for t in (0.18,0.82): s.win(F,t,0.8,1.05,2.9)  # single windows flanking triplets
    for u in (-3.1,3.1): s.box(u-0.28,u+0.28,D2+1.68,D2+2.22,0.4,3.35,mat='accent')  # stone porch columns enlarged
    for sx in (-1,1): s.box(sx*3.1-0.45,sx*3.1+0.45,D2+1.15,D2+1.45,2.85,3.35,mat='trim')  # porch brackets
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.1m/total 6.7m from nomination form stories + photo proportion; Overture height 5.456157684326172 not relied on.",photo_credit="NRHP nomination Photos PDF / inventory form")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
