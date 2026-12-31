#!/usr/bin/env python3
"""Cactus Press--Plaza Paint Building (87000613), 30--54 E. Third St., Yuma.
Evidence read/viewed: NPS nomination text (Section 7 / inventory form) + Photos PDF in tranche cache. c.1927 one-story Spanish Colonial Revival poured-concrete commercial building 100x60ft, curvilinear five-bay arched arcade dominating front, stepped parapet with cap row, plaster ornaments at arches and flower pots on parapet, five bays of plate-glass display windows with wood-frame doors and transom row, ten-bay storefront with five entries, flat roof, small rear west addition. Photo: arcade storefronts with signage (lettering not modelled).
MATCH: score>=34 nearest, named Yuma School of Beauty (documented long-term tenant); footprint 39x34m/1034m2 merged with rear parcels vs 100x60ft block, modelled front block at north edge. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 38.8m at 7.9deg, v depth 32.6m, front facade at +v (front N). Modelled main mass u -14.7..21.1, v -4.1..10.2; openings are on modelled walls, not footprint bbox.
Stage-5 fix: Front block resized to documented 100x60 ft (30.48x18.29 m, front-aligned in merged footprint); five documented entries modelled (one per bay beside display window), plaster arch ornaments and parapet flower pots added.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="87000613"; NAME="Cactus Press--Plaza Paint Building"; GERS="7077d84c-399c-4922-b963-957e7ce4581b"
ANG=7.95; EAVE=4.6; TOTAL=5.3; W=38.82; D=32.56
WALL=[0.86, 0.8, 0.7, 1]; ROOF=[0.6, 0.35, 0.27, 1]; ACCENT=[0.36, 0.3, 0.24, 1]; TEXTURE="stucco"
ANCHOR=(-114.61900001,32.72269361)
U0,U1,V0,V1=-12.04,18.44,-8.04,10.25  # modelled main mass (stage-5, documented dims)
FOOTPRINTS=[
 {'gersId': '7077d84c-399c-4922-b963-957e7ce4581b', 'version': 2, 'outline': [[-114.6191125, 32.7224995], [-114.6191116, 32.7224796], [-114.6187583, 32.7225214], [-114.6187713, 32.7227847], [-114.6188727, 32.7227783], [-114.6188705, 32.7227536], [-114.6189551, 32.7227483], [-114.6189537, 32.7227316], [-114.619005, 32.7227284], [-114.6190101, 32.7227863], [-114.6190592, 32.7227832], [-114.619058, 32.7227695], [-114.6191784, 32.7227619], [-114.6191655, 32.7226373], [-114.6191183, 32.7226406], [-114.6191125, 32.7224995]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000010000000de02098a9fa75cc02cf015dd7a5c4040c0a442869fa75cc07a0327367a5c40403aa869bc99a75cc07fd4cb947b5c4040054df0f299a75cc04b468435845c4040c8b83d9c9ba75cc01661d4ff835c4040637d03939ba75cc07b88a130835c4040500cdaf59ca75cc0abde2b04835c40403fcffaef9ca75cc094e41478825c4040dfc325c79da75cc0f9f13c5d825c404032d989dc9da75cc0993ff042845c40406d927aaa9ea75cc0930cef28845c4040f01472a59ea75cc0ec8502b6835c4040ef98709ea0a75cc0bda54176835c4040ef535568a0a75cc0542f09617f5c4040bab65ca29fa75cc083e1b77c7f5c4040de02098a9fa75cc02cf015dd7a5c4040",-114.61900001,32.72269361)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)

    s.walls(U0,U1,V0,V1,0,4.6)  # documented 100x60 ft block
    s.box(U0,U1,V0,V1,4.48,4.6,mat='roof')
    s.band(U0,U1,V0,V1,4.6,5.3,mat='wall',off=0.04)
    for t in (0.1,0.3,0.5,0.7,0.9):  # five bays: display window + entry in each
        s.win(((U0,V1),(U1,V1)),t-0.038,2.0,0.45,3.15,'rect')
        s.win(((U0,V1),(U1,V1)),t+0.045,1.05,0.15,3.0,'door')
        s.win(((U0,V1),(U1,V1)),t,2.6,3.3,3.95,'rect')  # transom row
    for i in range(6):
        u=U0+(U1-U0)*(0.02+0.192*i); s.column(u,V1+1.9,0,3.55,0.24)
        s.box(u-0.28,u+0.28,V1+1.62,V1+2.18,5.05,5.5,mat='trim')  # parapet flower pots
    for t in (0.116,0.308,0.5,0.692,0.884):
        s.win(((U0,V1+1.9),(U1,V1+1.9)),t,2.9,0.5,4.15,'arch')
        u=U0+(U1-U0)*t; s.box(u-0.3,u+0.3,V1+1.95,V1+2.1,4.15,4.6,mat='trim')  # arch ornaments
    s.box(U0-0.2,U1+0.2,V1+1.55,V1+2.15,4.15,5.05,mat='wall')
    s.box((U0+U1)/2-2.6,(U0+U1)/2+2.6,V1+1.55,V1+2.15,5.05,5.65,mat='trim')
    s.box(U0-0.2,U1+0.2,V1,V1+2.15,4.35,4.6,mat='roof')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.6m/total 5.3m from nomination form, story count and photo proportion; Overture height 4.59962797164917 noted not copied.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
