#!/usr/bin/env python3
"""First Congregational Church (01000210), Orwell, Addison County, VT.
Evidence: 1842 Greek Revival brick church, 4x3-bay rectangle, distyle-in-antis front with two fluted Doric columns, large pediment, full Tuscan entablature, marble-capped pilasters (Sec.7).
Evidence: Slate low-pitch gable roof, high rubble stone basement, four tall stained-glass windows each side in recessed wells with marble lintels.
Evidence: Two-stage belfry set back from gable: clock stage, Ionic-column stage with louvered openings, consoles to octagonal copper dome and arrow weathervane; four brick chimneys.
Match: confident (named First Congregational Church, score 37.8, 27.2m). Chosen 1493e2f9-ef3b-4350-bb10-954cd61ff180 score 37.8 dist 27.2m.
Footprint problem: none; footprint rectangle is church incl. portico zone
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at -83.7 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement (candidate)."""
import sys
from pathlib import Path
REF="01000210"; NAME='First Congregational Church'; GERS="1493e2f9-ef3b-4350-bb10-954cd61ff180"
ANG=-83.7; EAVE=7.4; TOTAL=17.8
WALL=[0.64, 0.31, 0.21]; ROOF=[0.34, 0.38, 0.42]; ACCENT=[0.34, 0.54, 0.50]; TEXTURE="brick"
ANCHOR=(-73.3007348, 43.804203900000005)
FOOTPRINTS=[
 {'gersId': '1493e2f9-ef3b-4350-bb10-954cd61ff180', 'version': 1, 'outline': [[-73.3006458, 43.8043101], [-73.3008537, 43.8042936], [-73.3008238, 43.8040977], [-73.3006159, 43.8041142], [-73.3006458, 43.8043101]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000081abe1c73d5352c0d7ab23a2f3e645405c98e02f415352c0e930ba17f3e64540f1b677b2405352c0f82466acece6454016ca784a3d5352c0e69fcf36ede6454081abe1c73d5352c0d7ab23a2f3e64540",-73.3007348,43.804203900000005)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # massing/footprint lock
    s.walls(-10.9,10.9,-8.4,8.4,0,7.4)
    s.roof_gable(-10.9,10.9,-8.4,8.4,7.4,10.6,axis='u')
    # identity/openings
    W(((-10.9,-8.4),(10.9,-8.4)),[0.125, 0.375, 0.625, 0.875],1.50,1.15,6.65,'arch')
    W(((10.9,8.4),(-10.9,8.4)),[0.125, 0.375, 0.625, 0.875],1.22,1.4,6.4,'arch')
    s.win(((10.9,-8.4),(10.9,8.4)),0.5,1.35,0.2,2.9,'door')
    for v in (-3.2,3.2): s.column(11.7,v,0.5,7.4,r=0.56)
    s.box(10.8,12.4,-8.5,8.5,7.3,8.15,mat='trim'); s.pyramid(11.6,0,0.85,8.5,8.15,10.55,mat='wall')
    s.box(6.8,10.2,-1.9,1.9,10.0,13.0,mat='wall'); s.box(7.1,9.9,-1.6,1.6,13.0,15.2,mat='wall')
    for v in (-1.6,1.6):
        for u in (7.1,9.9): s.column(u,v,13.0,15.2,r=0.24)
    s.win(((10.2,-1.9),(10.2,1.9)),0.5,1.5,11.0,12.5,'disc')
    for seg in [((9.9,-1.6),(9.9,1.6)),((7.1,1.6),(7.1,-1.6)),((7.1,-1.6),(9.9,-1.6)),((9.9,1.6),(7.1,1.6))]: s.win(seg,0.5,1.35,13.35,14.9,'arch')
    s.band(6.9,10.1,-1.8,1.8,12.75,13.05,mat='trim',off=0.10); s.cyl(8.5,0,1.35,15.2,16.7,mat='accent',seg=8); s.cone(8.5,0,0.55,16.7,17.8,mat='accent',seg=8)
    for t in (0.18,0.82): s.win(((10.9,-8.4),(10.9,8.4)),t,1.1,0.3,2.9,'door')
    # materials/refinement + stage-5 fix round (judge-addison-a HELD)
    for u in (-9.5,9.5):
        for v in (-6.5,6.5): s.chimney(u,v,8.4,11.2,w=0.62,mat='wall')
    s.band(-10.9,10.9,-8.4,8.4,6.9,7.4,mat='trim',off=0.14); s.band(-10.9,10.9,-8.4,8.4,0,1.1,mat='trim',off=0.08)
    s.steps(((10.9,-8.4),(10.9,8.4)),0.5,w=5.0,top=0.6,n=3)
    for v in (-8.2,8.2): s.box(10.75,11.15,v-0.35,v+0.35,0,7.4,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.4m/ridge 10.6m/belfry dome 16.5m from photos; Overture height 13.0m.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
