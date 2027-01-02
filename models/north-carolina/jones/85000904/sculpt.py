#!/usr/bin/env python3
"""Lavender, Bryan, House (85000904), Off US 17 South of Trent River Bridge, Pollocksville.
Evidence: cache-shared NPS PDFs are not-digitized placeholders. Substitute: NC HPO
nomination JN0040 Section 7 text read via web extract. c.1825 two-story three-bay hall-and-
parlor Federal frame house, gable roof parallel to road, brick-pier foundation (filled
cinderblock), single concave-shoulder brick chimney with freestanding stack at north gable
end, entire west front sheltered by two-tier engaged porch enclosed at north end/front bay
protecting exterior stair (only access to second story), chamfered porch posts with molded
caps (second story), one-story shed across back, detached kitchen moved/attached to north
end in 1950s. Front asymmetric: entrance with four-light transom flanked by 6/9 sash with
louvered blinds; second story central 6/6 window, panel doors each side. Colours inferred,
no photos viewed.
MATCH: score 25.2, dist 14.8m, area 193.5m2, 2 floors in Overture. Runner-up 22.2/17.8m/
45.7m2 rejected as outbuilding-scale. Footprint is L-shaped and long (21.7m u-span): modelled
as main two-story south block + rear shed + enclosed-end double-tier porch + long one-story
north kitchen/addition wing offset to rear, as footprint dictates; wing extent flagged.
u at 64deg NNE along west front (+v face), north gable +u. Anchor = ring vertex-mean.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="85000904"; NAME="Lavender, Bryan, House"; GERS="99bb6072-d5c9-44fe-9c7d-17129d235e6d"
ANG=64.0; EAVE=6.2; TOTAL=8.4
WALL=[0.92, 0.89, 0.81, 1]; ROOF=[0.38, 0.39, 0.4, 1]; ACCENT=[0.18, 0.24, 0.28, 1]; TEXTURE="wood"
ANCHOR=(-77.2191318875,35.0086435375)
FOOTPRINTS=[
 {'gersId': '99bb6072-d5c9-44fe-9c7d-17129d235e6d', 'version': 2, 'outline': [[-77.2191962, 35.0086375], [-77.2192371, 35.0085672], [-77.2191215, 35.0085222], [-77.2190194, 35.008698], [-77.2191083, 35.0087327], [-77.2191311, 35.0086933], [-77.2191015, 35.0086818], [-77.21914, 35.0086156], [-77.2191962, 35.0086375]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000149a7f4f074e53c075029a081b81414079a40bfb074e53c0bee8e1ba188141406e162f16064e53c01e25654117814140210cf269044e53c033c51c041d8141400fb2d1de054e53c0f17332271e8141405602733e064e53c0df98afdc1c8141404a404cc2054e53c00389377c1c814140b54fc763064e53c0221ee4501a814140149a7f4f074e53c075029a081b814140",-77.2191318875,35.0086435375)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-11.7,-3.2,-4.6,3.1,0.35,EAVE)  # two-story main block (south part of footprint)
    s.roof_gable(-11.7,-3.2,-4.6,3.1,EAVE,TOTAL,axis="u",over=0.35)
    s.walls(-11.7,-3.2,-6.6,-4.6,0.35,2.9)  # one-story rear shed
    s.roof_shed_v(-11.7,-3.2,-6.6,-4.6,2.7,3.5)
    s.box(-11.7,-3.2,3.1,5.0,3.0,3.25,mat='trim')  # double-tier porch decks, west front
    s.box(-11.7,-3.2,3.1,5.0,5.85,6.1,mat='roof')
    s.box(-5.3,-3.2,3.1,5.0,0.35,5.85,mat='wall')  # enclosed porch north end / exterior stair
    s.walls(-3.2,9.8,-6.6,0.4,0.35,3.2)  # attached kitchen / north addition wing (footprint-long)
    s.roof_gable(-3.2,9.8,-6.6,0.4,3.2,4.6,axis="u",over=0.3)
    s.box(-11.85,-3.05,-6.75,5.15,0,0.35,mat='trim')  # brick-pier foundation plinth
    F=((-11.7,3.1),(-3.2,3.1)); Sg=((-11.7,-4.6),(-11.7,3.1)); Ng=((-3.2,3.1),(-3.2,-4.6))
    s.win(F,0.42,1.1,0.35,2.6,'door')  # asymmetric front entrance + transom zone
    for t in (0.14,0.72): s.win(F,t,1.0,1.05,2.95)  # 6/9 sash with blinds
    s.win(F,0.42,0.95,3.7,5.6)  # central 6/6, second story
    for t in (0.14,0.72): s.win(F,t,0.95,3.25,5.5,'door')  # panel doors to porch
    for t in (0.3,0.7): s.win(Sg,t,0.95,1.1,2.9); s.win(Sg,t,0.85,3.8,5.6)
    s.win(Ng,0.5,0.9,3.8,5.6)
    Wf=((-3.2,0.4),(9.8,0.4)); Wr=((9.8,-6.6),(-3.2,-6.6))
    for t in (0.2,0.5,0.8): s.win(Wf,t,0.9,1.0,2.6)
    for t in (0.25,0.55,0.85): s.win(Wr,t,0.9,1.0,2.6)
    s.win(Wf,0.92,1.0,0.35,2.5,'door')
    s.chimney(-3.05,-0.75,5.6,9.1,w=0.95)  # concave-shoulder chimney, north gable (simplified)
    for u in (-11.35,-8.6,-5.85):
        s.column(u,4.85,0.35,3.0,0.12); s.column(u,4.85,3.25,5.85,0.11)  # chamfered porch posts
    s.rail(((-11.7,4.92),(-5.3,4.92)),3.25,4.15,n=11)
    s.band(-11.7,-3.2,-4.6,3.1,5.9,6.2,mat='trim',off=0.09)
    s.steps(((-11.7,5.0),(-3.2,5.0)),0.42,w=2.0,top=0.35,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Main eave 6.2m, ridge 8.4m inferred from documented two stories + gable parallel to road; Overture height 3.10m (2 floors) not used.",photo_credit="NC HPO nomination JN0040 text read via web extract; NPS PDF not digitized, no photos viewed")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
