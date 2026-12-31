#!/usr/bin/env python3
"""Johnson Flying Service Hangar (100004675), 103 S. 3rd St., McCall, Idaho.
Evidence read/viewed: NPS nomination Section 7 + photos (see README).
1932 Johnson Flying Service/Pioneer Hangar: one-story wood/metal gable-roof hangar 85x61 ft on concrete, corrugated-metal roof with narrow eaves/scalloped trim, SW facade full-length metal shed porch on four 6x6 posts over sidewalk, double 10-light entry, nine slider windows SW, NW non-operational three-segment cross-buck plank hangar doors with 6-light windows and track, SE four-segment corrugated hangar doors with storage extension NE, NE board-and-batten blank elevation. Photos viewed: overview, NW gable elevation (red, cross-buck doors), SW facade with PIONEER roof lettering (not modelled).
MATCH: Top candidate score 106.3 point-in, named Sawtooth Flying Service, 520 m2 23.9x21.9 m vs documented 25.9x18.6 m plus porch/storage; decisive. Modelled at documented depth inset, porch/storage demoted.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 47deg.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="100004675"; NAME='Johnson Flying Service Hangar'; GERS="d0c25a98-494d-46ed-8e58-5a93c4e84e94"
ANG=47; EAVE=5.6; TOTAL=8.4; W=24.5; D=18.6
WALL=[0.48, 0.16, 0.13, 1]; ROOF=[0.78, 0.8, 0.8, 1]; ACCENT=[0.9, 0.88, 0.82, 1]; TEXTURE="wood"
ANCHOR=(-116.0961162,44.8955907)
FOOTPRINTS=[
 {'gersId': 'd0c25a98-494d-46ed-8e58-5a93c4e84e94', 'version': 2, 'outline': [[-116.0959518, 44.8955906], [-116.0961735, 44.8957358], [-116.0963628, 44.8955908], [-116.0961411, 44.8954456], [-116.0959518, 44.8955906]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000082bf041324065dc071cd78b6a27246407b4fe5b427065dc09e6d7f78a772464043a3e0ce2a065dc09b4c26b8a27246404b13002d27065dc06eac1ff69d72464082bf041324065dc071cd78b6a2724640",-116.0961162,44.8955907)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
def build():
    s=UVSculptor(PTS,T,_th)
    CY=1.2
    s.walls(-W2,W2,CY-D2,CY+D2,0,EAVE)
    s.roof_gable(-W2,W2,CY-D2,CY+D2,EAVE,TOTAL,axis='u',over=0.45)
    s.walls(W2-5.5,W2,CY+D2,CY+D2+2.6,0,4.4)
    # openings/features
    F=((-W2,CY-D2),(W2,CY-D2))
    s.win(F,0.42,1.9,0.25,2.75,'door')
    for t in (0.10,0.22,0.56,0.68,0.80,0.92): s.win(F,t,1.25,1.55,2.75,'rect')
    NW=((-W2,CY+D2),(-W2,CY-D2)); SE=((W2,CY-D2),(W2,CY+D2))
    for t in (0.20,0.5,0.80):
        s.win(NW,t,4.6,0.25,4.9,'rect'); s.win(NW,t,1.3,3.3,4.45,'rect')
    for t in (0.16,0.39,0.62,0.85):
        s.win(SE,t,3.5,0.25,4.9,'rect'); s.win(SE,t,1.1,3.2,4.3,'rect')
    # refinement
    s.roof_shed_v(-W2,W2,CY-D2-2.7,CY-D2,3.15,4.15,over=0.2)
    for u in (-10.5,-3.5,3.5,10.5): s.column(u,CY-D2-2.45,0,3.15,0.14)
    s.band(-W2,W2,CY-D2,CY+D2,5.35,5.62,mat='accent',off=0.08)
    for t in (0.2,0.5,0.8): s.box(-W2-0.18,-W2+0.05,CY-D2+t*D-2.2,CY-D2+t*D+2.2,4.95,5.2,mat='accent')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.6m/total 8.4m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
