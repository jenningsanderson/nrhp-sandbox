#!/usr/bin/env python3
"""Brookfield Town Hall (85001189), NH 109, Brookfield.
Evidence read/viewed: NPS nomination Section 7 (OCR text) + Photos PDF page 1 rendered/viewed. Wooden frame town hall SW side Route 109, tall one-story gable main block NE gable end to road, three-story tower centre road facade half projecting, lower one-story gable rear wing (former Churchill school); granite foundation, pedimented box cornice main gable, clapboard cornerboards, shingled pediment gable and tower second story (hexagonal/sawtooth courses flared), asphalt roof, tall brick chimney SE slope; tower entry seven-panel door granite steps bulletin boards TOWN HALL sign decorative pediment, 17/17 side sash, paired semicircular arched second-story windows, open belfry segmental arches with bell, pyramidal flared roof knob/weathervane; main facade 12/12 side windows, long sides five 12/12 each, rear wing 6/6 windows. Photo 1 viewed: tower/belfry/pyramid, gable main, rear wing right.
MATCH: assumptive identity_held reassignment: REJECTED top 47da87aa named Brookfield Town Office (different building, 25.9m); chosen b40a2ed7 named Brookfield Town House 268m2 at 44.2m, name+main/rear-wing shape convergence with Section 7. Chosen b40a2ed7-d3e9-45e1-9f7d-3c5340e741b6 v2 score 20.7 dist 44.2m area 268m2 sources ['OpenStreetMap', 'Microsoft ML Buildings']. Anchor = footprint ring vertex-mean, never NRHP point [-71.06718559899997, 43.56038326500004].
Frame: u at -33.4deg, front toward +v unless noted in build comments.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="85001189"; NAME="Brookfield Town Hall"; GERS="b40a2ed7-d3e9-45e1-9f7d-3c5340e741b6"
ANG=-33.4; EAVE=5.5; TOTAL=15.0
WALL=[0.93, 0.92, 0.87, 1]; ROOF=[0.34, 0.32, 0.31, 1]; ACCENT=[0.45, 0.42, 0.38, 1]; TEXTURE="clapboard"
ANCHOR=(-71.06701938333333,43.55987293333334)
FOOTPRINTS=[
 {'gersId': 'b40a2ed7-d3e9-45e1-9f7d-3c5340e741b6', 'version': 2, 'outline': [[-71.0668697, 43.5599443], [-71.067001, 43.5600067], [-71.0671722, 43.5598175], [-71.0670881, 43.5597776], [-71.0670163, 43.559857], [-71.066969, 43.5598345], [-71.0668697, 43.5599443]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000f9a5d99747c451c0720a3c41acc7454028f38fbe49c451c03c05af4caec74540d38ca08c4cc451c03f1d8f19a8c74540dadce22b4bc451c04584dacaa6c745402233bcfe49c451c0e5b7e864a9c745402236583849c451c015562aa8a8c74540f9a5d99747c451c0720a3c41acc74540",-71.06701938333333,43.55987293333334)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)

    # Stage 1: main u -6.9..5.7 v -1.3..13.2 (front +v NE); rear wing
    # u -6.9..1.2 v -11.9..-1.3; tower u -2.4..1.2 v 11.4..15.0 projecting.
    s.walls(-6.9,5.7,-1.3,13.2,0,5.5); s.roof_gable(-6.9,5.7,-1.3,13.2,5.5,9.5,axis="v",over=0.4)
    s.walls(-6.9,1.2,-11.9,-1.3,0,4.2); s.roof_gable(-6.9,1.2,-11.9,-1.3,4.2,7.0,axis="v",over=0.3)
    s.walls(-2.4,1.2,11.4,15.0,0,9.0)
    s.walls(-2.4,1.2,11.4,15.0,9.0,12.0)  # belfry stage
    s.pyramid(-0.6,13.2,2.15,2.15,12.0,15.0)
    # STAGE2 openings/features
    s.win(((-2.4,15.0),(1.2,15.0)),0.5,1.25,0.4,3.0,'door')
    s.win(((-2.4,15.0),(1.2,15.0)),0.38,0.75,6.0,8.4,'arch'); s.win(((-2.4,15.0),(1.2,15.0)),0.62,0.75,6.0,8.4,'arch')
    for seg in (((-2.4,15.0),(1.2,15.0)),((1.2,15.0),(1.2,11.4)),((-2.4,11.4),(-2.4,15.0))):
        s.win(seg,0.36,0.85,9.5,11.7,'arch'); s.win(seg,0.64,0.85,9.5,11.7,'arch')
    s.win(((-2.4,11.4),(-2.4,15.0)),0.5,1.1,1.2,3.6); s.win(((1.2,15.0),(1.2,11.4)),0.5,1.1,1.2,3.6)
    for u in (-4.9,3.7): s.win(((u,13.2),(u+0.1,13.2)),0.5,1.25,1.3,3.9)
    for t in (0.14,0.32,0.5,0.68,0.86):
        s.win(((5.7,-1.3),(5.7,13.2)),t,1.25,1.3,3.9)
        s.win(((-6.9,13.2),(-6.9,-1.3)),t,1.25,1.3,3.9)
    for t in (0.25,0.5,0.75):
        s.win(((1.2,-11.9),(1.2,-1.3)),t,1.05,1.1,3.2)
        s.win(((-6.9,-1.3),(-6.9,-11.9)),t,1.05,1.1,3.2)
    s.win(((-6.9,-11.9),(1.2,-11.9)),0.35,1.05,1.1,3.2); s.win(((-6.9,-11.9),(1.2,-11.9)),0.65,1.05,1.1,3.2)
    s.win(((3.7,-1.3),(3.8,-1.3)),0.5,1.25,1.3,3.9)
    # STAGE3 refinement: cornices, shingle-stage band, pediment boards, bell, chimney, steps
    s.band(-6.9,5.7,-1.3,13.2,5.15,5.5,mat='trim',off=0.13)
    s.band(-2.4,1.2,11.4,15.0,5.15,5.55,mat='trim',off=0.14)
    s.band(-2.4,1.2,11.4,15.0,8.65,9.0,mat='trim',off=0.14)
    s.band(-2.4,1.2,11.4,15.0,11.65,12.0,mat='trim',off=0.16)
    s.box(-2.0,0.8,15.0,15.12,3.15,4.7,mat='trim')  # decorative entry pediment board
    s.cyl(-0.6,13.2,0.55,9.9,11.3,mat='accent',seg=12)  # bell
    s.cone(-0.6,13.2,0.16,15.0,16.1,mat='accent',seg=8)  # knob/weathervane
    s.chimney(3.4,6.0,7.2,10.6,w=1.0,mat='accent')
    s.steps(((-2.4,15.0),(1.2,15.0)),0.5,w=2.2,top=0.45,n=4)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.5m/total 15.0m from nomination form, stated dimensions where given, and photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
