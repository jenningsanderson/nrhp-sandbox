#!/usr/bin/env python3
"""Santa Fe Depot (90002203), Jct.of Abner Norman Dr. and Comanche St., Norman.
Evidence: Santa Fe Depot Norman 1909: one-story brick Mission Revival, cross-gabled flat clay tile roof metal ridge, straight-edge false fronts Santa Fe logo discs, projecting east entry portal, arched telegraph window west, porte-cochere semi-elliptical arches stepped parapet, baggage wing double doors diamond panes, limestone beltcourse/keystones, brick end chimney. Photos viewed.
MATCH: Score 39.4 dist 0.6m margin 39.4, 313m2 named Norman Amtrak. Identity confidence high. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 34.9m at -63.8deg, v depth 11.5m, front facade at +v.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="90002203"; NAME='Santa Fe Depot'; GERS="9cb35539-63db-4d2f-8a18-4cfc9b9efb41"
ANG=-63.77; EAVE=4.8; TOTAL=7.2; W=34.94; D=11.51
WALL=[0.52, 0.26, 0.2, 1]; ROOF=[0.62, 0.32, 0.22, 1]; ACCENT=[0.72, 0.68, 0.6, 1]; TEXTURE="brick"
ANCHOR=(-97.44289639,35.21990943)
FOOTPRINTS=[{'gersId': '9cb35539-63db-4d2f-8a18-4cfc9b9efb41', 'version': 1, 'outline': [[-97.4429477, 35.2200492], [-97.4430071, 35.2200255], [-97.4429758, 35.2199732], [-97.4429986, 35.2199641], [-97.4429135, 35.2198219], [-97.4428873, 35.2198323], [-97.4428342, 35.2197436], [-97.4427689, 35.2197697], [-97.4428221, 35.2198586], [-97.4427997, 35.2198675], [-97.4428851, 35.2200101], [-97.4429167, 35.2199975], [-97.4429477, 35.2200492]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d000000a9554f41595c58c067c17a922a9c41405599733a5a5c58c09d64abcb299c4140d87a2bb7595c58c08cfff114289c41401fcbcc165a5c58c0a4e59bc8279c41403e5dddb1585c58c0e8b8bf1f239c41401454f943585c58c05f8dfd76239c414038a34165575c58c0aec0eb8e209c4140e64b5e53565c58c06c13dd69219c41408c5c8132575c58c0475f9c53249c41406e8b8dd4565c58c005fa449e249c4140af18bf3a585c58c015257c4a299c41408b5649bf585c58c0d3d9c9e0289c4140a9554f41595c58c067c17a922a9c4140",-97.44289639,35.21990943)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_gable(-W2,W2,-D2,D2,EAVE,TOTAL,axis='u',over=0.4)
    s.box(-2.6,2.6,D2-0.5,D2+1.4,0,6.2,mat='wall')
    s.roof_gable(-2.6,2.6,D2-0.5,D2+1.4,6.2,7.6,axis='v',over=0.25)
    # Stage 2: openings/features
    for t in (0.071, 0.214, 0.357, 0.5, 0.643, 0.786, 0.929):
        if abs(t-0.5)>0.08 or 1.2>3.5: s.win(F,t,0.95,1.2,3.8,'arch')
    for t in (0.125, 0.375, 0.625, 0.875):
        s.win(Lf,t,1.0,1.2,3.8,'arch'); s.win(Rt,t,1.0,1.2,3.8,'arch')
    for t in (0.083, 0.25, 0.417, 0.583, 0.75, 0.917): s.win(Bk,t,1.0,1.2,3.8,'arch')
    s.win(F,0.5,1.7,0.15,2.85,'door')
    # Stage 3: materials/refinement
    s.win(F,0.5,0.9,6.35,7.15,'disc')
    s.band(-W2,W2,-D2,D2,1.05,1.3,mat='trim',off=0.09)
    s.chimney(W2-1.0,0,5.4,8.0,0.8)
    for u in (W2*0.55,W2*0.85): s.column(u,D2+1.5,0,3.6,0.18)
    s.box(W2*0.42,W2,D2,D2+1.8,3.6,3.95,mat='wall')
    s.band(-W2,W2,-D2,D2,0,0.45,mat='trim',off=0.07)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.8m/total 7.2m from nomination form, story count and photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
