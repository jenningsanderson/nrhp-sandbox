#!/usr/bin/env python3
"""Murray Courthouse (78001098), Main St., Murray, Idaho.
Evidence read/viewed: Two-story clapboard courthouse, gable roof of corrugated galvanized iron, Italianate pedimented frames on facade second-story openings, bracketed cornice between stories, first-story storefront imitating cast iron in wood, second-story doorway (balcony removed before 1900), 2x2 double-hung sash, boarded side doorways, small one-story board-and-batten rear addition, brick vault on east side, front porch removed. Photo: narrow gable front with storefront, long side with regular sash both floors, weathered horizontal siding.
MATCH: Chosen nearest candidate score 30.8, dist 9.2 m, area 97.2 m2, 12.2x8.0 m, consistent with two-story rectangular courthouse; assumptive (score below 34, Main St. address). Rejected larger 298.5 m2 and Spragpole 440.4 m2 blocks as wrong/merged neighbours.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 76 deg, W=12.2m D=8.0m (documented/footprint dimensions above).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="78001098"; NAME='Murray Courthouse'; GERS="d8b241b3-36ca-4df4-8f73-416a297fb883"
ANG=76; EAVE=6.2; TOTAL=8.8; W=12.2; D=8.0
WALL=[0.52, 0.44, 0.36, 1]; ROOF=[0.6, 0.6, 0.58, 1]; ACCENT=[0.5, 0.24, 0.18, 1]; TEXTURE="clapboard"
ANCHOR=(-115.85659896,47.62693798)
FOOTPRINTS=[
 {'gersId': 'd8b241b3-36ca-4df4-8f73-416a297fb883', 'version': 1, 'outline': [[-115.8565424, 47.6269742], [-115.8566458, 47.6269908], [-115.8566839, 47.6268837], [-115.8565803, 47.626867], [-115.8565424, 47.6269742]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import P, UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000cae83697d1f65cc0c737cab040d047405ed0e748d3f65cc04a720a3c41d047409f60b5e8d3f65cc09ff29eb93dd0474077b92d36d2f65cc087f8872d3dd04740cae83697d1f65cc0c737cab040d04740",-115.85659896,47.62693798)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
def build():
    s=UVSculptor(PTS,T,_th); s.B.c=tuple(T(0,0))
    # Stage-5: main block inset so rear addition + east brick vault sit
    # INSIDE the 12.2x8.0m outline; pedimented facade frames.
    U0,U1,V0,V1=-6.1,3.4,-4.0,2.7
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_gable(U0,U1,V0,V1,EAVE,TOTAL,axis='u',over=0.35)
    s.walls(U1,U1+2.6,-2.4,2.4,0,2.6)  # rear board-and-batten addition, inside outline
    for v in (-1.8,-0.9,0,0.9,1.8): s.box(U1+2.55,U1+2.68,v-0.07,v+0.07,0,2.6,mat='accent')  # battens
    s.B.roof_quad('roof',(s.T(U1,-2.55),3.25),(s.T(U1,2.55),3.25),(s.T(U1+2.75,2.55),2.62),(s.T(U1+2.75,-2.55),2.62))  # addition shed roof
    for v in (-2.4,2.4): s.B.g.triangle('wall',P(s.T(U1,v),3.25),P(s.T(U1+2.6,v),2.65),P(s.T(U1,v),2.65))
    s.box(-1.4,1.4,V1,3.95,0,2.85,mat='accent')  # east brick vault, inside outline
    s.box(-1.55,1.55,V1-0.1,4.0,2.85,3.05,mat='roof')
    s.win(((1.4,2.7),(1.4,3.95)),0.5,0.85,0.15,2.3,'door')
    s.win(((U0,V0),(U0,V1)),0.28,1.7,0.25,2.8,mat='roof')
    s.win(((U0,V0),(U0,V1)),0.68,1.15,0.2,2.85,'door')
    for t in (0.28,0.68): s.win(((U0,V0),(U0,V1)),t,0.95,3.7,5.7,mat='roof')
    s.win(((U0,V0),(U0,V1)),0.5,1.0,3.55,5.75,'door')
    for t in (0.28,0.5,0.68):  # Italianate pedimented frames, facade only
     s.B.poly(s.T(U0,V0),s.T(U0,V1),t,1.3,[(-.5,5.82),(.5,5.82),(0,6.14)],'trim',0.1)
     s.B.poly(s.T(U0,V0),s.T(U0,V1),t,1.3,[(-.5,5.7),(.5,5.7),(.5,5.84),(-.5,5.84)],'trim',0.1)
    for t in (0.14,0.32,0.5,0.68,0.86): s.win(((U0,V0),(U1,V0)),t,0.9,3.7,5.7,mat='roof')  # five side upper sash
    for t in (0.22,0.78): s.win(((U0,V0),(U1,V0)),t,0.95,0.95,2.7,mat='roof')
    for t in (0.42,0.62): s.win(((U0,V0),(U1,V0)),t,0.95,0.15,2.6,mat='accent')  # boarded side doorways
    for t in (0.3,0.65): s.win(((U1,V1),(U0,V1)),t,0.9,3.7,5.7,mat='roof')
    s.band(U0,U1,V0,V1,3.15,3.45,mat='trim')
    s.brackets(((U0-0.1,V0),(U0-0.1,V1)),3.15,n=7)
    s.brackets(((U0,V0-0.1),(U1,V0-0.1)),3.15,n=9)
    s.band(U0,U1,V0,V1,0.0,0.35,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.2m/total 8.8m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
