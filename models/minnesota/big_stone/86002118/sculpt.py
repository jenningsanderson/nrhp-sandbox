#!/usr/bin/env python3
"""Chicago, Milwaukee, St. Paul and Pacific Depot (86002118), Main and Center Sts., Clinton.
Evidence: c.1885 small woodframe combination depot, one story gabled wood-shingle roof, clapboard, 6/6 sash, freight doors east+west, passenger door west, rectangular bay window west trackside (later enclosed), waiting room north/office middle/freight south, CLINTON sign in photo. Photos viewed. Nearest candidate rejected: named 'Clinton Depot' footprint chosen by name+long narrow plan convergence.
MATCH: GERS 571a5479-d361-4fe3-945d-82e0689a1b04 v2 score 26.4 dist 13.6m area 100.6m2 sources ['OpenStreetMap'] evidence ['dist 13.6m']. awaiting judge; identity_held: score 26.4/dist 13.6m, named footprint chosen over nearer unnamed
Anchor = footprint ring vertex-mean (-96.43721445,45.45971345), never NRHP point [-96.43742268999995, 45.459690032000026].
Frame: u at 15.6deg, modelled bounds u -2.8..2.8 v -9..9 m in footprint frame.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="86002118"; NAME="Chicago, Milwaukee, St. Paul and Pacific Depot"; GERS="571a5479-d361-4fe3-945d-82e0689a1b04"
ANG=15.6; EAVE=3.6; TOTAL=5.8
U0,U1,V0,V1=-2.8,2.8,-9,9
WALL=[0.62, 0.58, 0.5, 1]; ROOF=[0.32, 0.26, 0.2, 1]; ACCENT=[0.25, 0.22, 0.2, 1]; TEXTURE="clapboard"
ANCHOR=(-96.43721445,45.45971345)
FOOTPRINTS=[{'gersId': '571a5479-d361-4fe3-945d-82e0689a1b04', 'version': 2, 'outline': [[-96.4371488, 45.4596418], [-96.4372118, 45.4597986], [-96.4372801, 45.4597851], [-96.4372171, 45.4596283], [-96.4371488, 45.4596418]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000015dff53efa1b58c0f26fe18ad5ba4640389b3347fb1b58c090df36aedaba4640432cac65fc1b58c013d8f73cdaba464020706e5dfb1b58c07568a219d5ba464015dff53efa1b58c0f26fe18ad5ba4640",-96.43721445,45.45971345)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0,U1,V0,V1,0,EAVE); s.roof_gable(U0,U1,V0,V1,EAVE,5.8,axis='v',over=0.45)
    s.walls(U0-1.0,U0,0.8,4.2,0,2.9); s.roof_shed_u(U0-1.0,U0,0.8,4.2,2.7,3.25,over=0.2)
    # Stage 2: openings/features
    W=((U0,V1),(U0,V0)); E=((U1,V0),(U1,V1)); N=((U0,V1),(U1,V1)); S=((U1,V0),(U0,V0))
    for t in (0.12,0.3):
        s.win(W,t,0.95,1.1,2.9)
    s.win(W,0.62,1.05,0.2,2.75,'door'); s.win(W,0.88,1.5,0.2,2.9,'door')
    s.win(( (U0-1.0,4.2),(U0-1.0,0.8)),0.5,1.7,1.15,2.55)
    for t in (0.18,0.45,0.72):
        s.win(E,t,0.95,1.1,2.9)
    s.win(E,0.9,1.5,0.2,2.9,'door')
    s.win(N,0.5,0.95,1.1,2.9); s.win(S,0.5,1.2,0.2,2.7,'door')
    # Stage 3: materials/refinement
    s.box(U0-0.16,U0-0.02,5.2,8.2,3.05,3.55,mat='trim')
    s.chimney(0.6,5.8,4.6,6.6,0.75)
    s.band(U0,U1,V0,V1,3.35,3.6,mat='trim',off=0.05)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.6m/total 5.8m from photo proportion, one-story depot.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
