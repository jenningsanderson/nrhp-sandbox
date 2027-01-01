#!/usr/bin/env python3
"""Sculpt Keystone Hotel (97000594), 219 and 223 4th St., Castle Rock.
Evidence (text+photos): Both primary facades have a uniformly coursed rhyolite ashlar exterior finish highlighted with a contrasting stone parapet cap, stringcourse that is continuous with the sills of the second story windows, and segmental relieving arches over second story windows. It is comprised of three storefront bays facing Fourth Street with a single recessed entry that leads upstairs to the upper floor residential apartments. The overall height of the first floor is approximately 13 feet;' the upper floor is rr J rr FOURTH STREET approximately 11 feet. The rear of the building has three small single-story, shed-roof additions that serve ancillary functions for the commercial space. Each storefront is capped with a sheet metal secondary cornice. The corner storefront exhibits minor distinction in detail from the other two storefronts.
MATCH: score 37.8 dist 2.2m area 577m2 margin 8.7; chosen GERS d74688e4-c1a5-4ee5-aefb-a7c1ee5932be v2. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 26.1m at 89.9deg, v depth 22.1m, front facade at +v (street side inference where not documented).
Form: 2-story flat roof, stone; hotel storefronts, parapet. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='97000594'; NAME='Keystone Hotel'; GERS='d74688e4-c1a5-4ee5-aefb-a7c1ee5932be'
ANG=89.9; EAVE=7.7; TOTAL=8.4; W=26.1; D=22.1
WALL=[0.6, 0.5, 0.4, 1]; ROOF=[0.32, 0.3, 0.3, 1]; ACCENT=[0.92,0.90,0.84,1]; TEXTURE='stone'
ANCHOR=(-104.86031552727272,39.37359545454546)
FOOTPRINTS=[{"gersId":'d74688e4-c1a5-4ee5-aefb-a7c1ee5932be',"version":2,"outline":[[-104.8601456, 39.373431], [-104.8601451, 39.3736787], [-104.8602687, 39.3736789], [-104.8602688, 39.3736671], [-104.8603172, 39.3736672], [-104.8603172, 39.3736343], [-104.8603827, 39.3736344], [-104.8603828, 39.3735919], [-104.8604141, 39.373592], [-104.8604142, 39.3735432], [-104.8604144, 39.3734313], [-104.8601456, 39.373431]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000c000000177321a00c375ac002284696ccaf43402394089e0c375ac01cdb21b4d4af4340701173a40e375ac0465acfb5d4af43403a71dea40e375ac0ab0bd352d4af4340ec8bdf6f0f375ac040cba953d4af4340ec8bdf6f0f375ac0f994ad3fd3af4340d4a2998210375ac08e548440d3af43409e02058310375ac0774600dcd1af43401b214d0611375ac00c06d7dcd1af4340e580b80611375ac054d27943d0af43407a408f0711375ac0c166ca98ccaf4340177321a00c375ac002284696ccaf4340',-104.86031552727272,39.37359545454546)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.prism([(-W2,-D2),(W2,-D2),(W2,D2),(-W2,D2)],EAVE,TOTAL,mat='roof',cap='roof')  # parapet/flat roof
    # Stage 2: openings/features
    s.win(F,0.062,1.05,0.9,2.8,'arch')
    s.win(Bk,0.062,1.0,0.9,2.8,'arch')
    s.win(F,0.188,1.05,0.9,2.8,'arch')
    s.win(Bk,0.188,1.0,0.9,2.8,'arch')
    s.win(F,0.312,1.05,0.9,2.8,'arch')
    s.win(Bk,0.312,1.0,0.9,2.8,'arch')
    s.win(F,0.438,1.5,0.12,2.75,'door')
    s.win(Bk,0.438,1.0,0.9,2.8,'arch')
    s.win(F,0.562,1.5,0.12,2.75,'door')
    s.win(Bk,0.562,1.0,0.9,2.8,'arch')
    s.win(F,0.688,1.05,0.9,2.8,'arch')
    s.win(Bk,0.688,1.0,0.9,2.8,'arch')
    s.win(F,0.812,1.05,0.9,2.8,'arch')
    s.win(Bk,0.812,1.0,0.9,2.8,'arch')
    s.win(F,0.938,1.05,0.9,2.8,'arch')
    s.win(Bk,0.938,1.0,0.9,2.8,'arch')
    s.win(Lf,0.083,1.0,0.9,2.8,'arch'); s.win(Rt,0.083,1.0,0.9,2.8,'arch')
    s.win(Lf,0.25,1.0,0.9,2.8,'arch'); s.win(Rt,0.25,1.0,0.9,2.8,'arch')
    s.win(Lf,0.417,1.0,0.9,2.8,'arch'); s.win(Rt,0.417,1.0,0.9,2.8,'arch')
    s.win(Lf,0.583,1.0,0.9,2.8,'arch'); s.win(Rt,0.583,1.0,0.9,2.8,'arch')
    s.win(Lf,0.75,1.0,0.9,2.8,'arch'); s.win(Rt,0.75,1.0,0.9,2.8,'arch')
    s.win(Lf,0.917,1.0,0.9,2.8,'arch'); s.win(Rt,0.917,1.0,0.9,2.8,'arch')
    s.win(F,0.062,1.05,4.5,6.4,'arch')
    s.win(Bk,0.062,1.0,4.5,6.4,'arch')
    s.win(F,0.188,1.05,4.5,6.4,'arch')
    s.win(Bk,0.188,1.0,4.5,6.4,'arch')
    s.win(F,0.312,1.05,4.5,6.4,'arch')
    s.win(Bk,0.312,1.0,4.5,6.4,'arch')
    s.win(F,0.438,1.05,4.5,6.4,'arch')
    s.win(Bk,0.438,1.0,4.5,6.4,'arch')
    s.win(F,0.562,1.05,4.5,6.4,'arch')
    s.win(Bk,0.562,1.0,4.5,6.4,'arch')
    s.win(F,0.688,1.05,4.5,6.4,'arch')
    s.win(Bk,0.688,1.0,4.5,6.4,'arch')
    s.win(F,0.812,1.05,4.5,6.4,'arch')
    s.win(Bk,0.812,1.0,4.5,6.4,'arch')
    s.win(F,0.938,1.05,4.5,6.4,'arch')
    s.win(Bk,0.938,1.0,4.5,6.4,'arch')
    s.win(Lf,0.083,1.0,4.5,6.4,'arch'); s.win(Rt,0.083,1.0,4.5,6.4,'arch')
    s.win(Lf,0.25,1.0,4.5,6.4,'arch'); s.win(Rt,0.25,1.0,4.5,6.4,'arch')
    s.win(Lf,0.417,1.0,4.5,6.4,'arch'); s.win(Rt,0.417,1.0,4.5,6.4,'arch')
    s.win(Lf,0.583,1.0,4.5,6.4,'arch'); s.win(Rt,0.583,1.0,4.5,6.4,'arch')
    s.win(Lf,0.75,1.0,4.5,6.4,'arch'); s.win(Rt,0.75,1.0,4.5,6.4,'arch')
    s.win(Lf,0.917,1.0,4.5,6.4,'arch'); s.win(Rt,0.917,1.0,4.5,6.4,'arch')
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,EAVE-0.45,EAVE,mat='trim',off=0.09)  # cornice/eave band
    s.band(-W2,W2,-D2,D2,0.0,0.55,mat='trim',off=0.07)  # foundation/watertable
    s.band(-W2,W2,-D2,D2,3.95,4.2,mat='trim',off=0.05)  # stringcourse
    s.steps(F,0.5,w=2.3,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.7m/total 8.4m from nomination stories/form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
