#!/usr/bin/env python3
"""Dunning, Charles H., Log Cabin (93000870), 811 Boulder Dr., Prescott.
Evidence: 1932 Dunning Log Cabin: single-level chinked-log (dark honey/charcoal ponderosa), 850 sq ft basically L-shaped plan with small projecting room, high-pitch gabled roof, three shake-clad gables, prominent granite rock fireplace chimney, multi-pane windows in 2x6 frames, 9-pane front door. Photo p.1 viewed: massive stone chimney, log walls.
MATCH: score 37.9, 2.1m, 176m2 rectangle larger than 850sqft plan (terrace/deck merged); L sub-blocks modelled inside outline. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 90deg from east; openings placed on modelled sub-block walls, never bbox.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="93000870"; NAME='Dunning, Charles H., Log Cabin'; GERS="798eaaab-7ae0-4ce2-9411-cc21ed0f5589"
ANG=90; EAVE=2.8; TOTAL=5.5
WALL=[0.4, 0.26, 0.15, 1]; ROOF=[0.42, 0.4, 0.38, 1]; ACCENT=[0.18, 0.14, 0.1, 1]; TEXTURE="clapboard"  # log courses; shake/granite grey roof
ANCHOR=(-112.4837535,34.5277655)
FOOTPRINTS=[{'gersId': '798eaaab-7ae0-4ce2-9411-cc21ed0f5589', 'version': 2, 'outline': [[-112.483799, 34.52767], [-112.483708, 34.52767], [-112.483708, 34.527861], [-112.483799, 34.527861], [-112.483799, 34.52767]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000009ab51490f61e5cc0488ac8b08a43414011346612f51e5cc0488ac8b08a43414011346612f51e5cc0bcea01f3904341409ab51490f61e5cc0bcea01f3904341409ab51490f61e5cc0488ac8b08a434140",-112.4837535,34.5277655)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage-5 fix: shrunk from 21.2x8.4m sprawl over terrace-merged footprint
    # to ~71m2 (850sqft=79m2 incl. walls) L cabin centred in footprint:
    # main 9x5.6 + wing 4.6x3.6 + small projecting room. Unevidenced screened
    # porch removed. Log walls: clapboard texture = horizontal log courses,
    # dark honey/charcoal; shake-clad gables in roof material; granite
    # chimney/foundation in grey roof/trim palette, not wall colour.
    s.walls(-6.8,2.2,-2.9,2.7,0,EAVE); s.roof_gable(-6.8,2.2,-2.9,2.7,EAVE,TOTAL,axis='u',over=0.45,gable='roof')
    s.walls(2.2,6.8,-0.9,2.7,0,EAVE); s.roof_gable(2.2,6.8,-0.9,2.7,EAVE,TOTAL-0.2,axis='v',over=0.45,gable='roof')
    s.walls(-4.2,-0.2,-4.0,-2.9,0,EAVE-0.25); s.roof_gable(-4.2,-0.2,-4.0,-2.9,EAVE-0.25,TOTAL-0.9,axis='v',over=0.35,gable='roof')
    for (a,b,c,d) in [(-6.8,2.2,-2.9,2.7),(2.2,6.8,-0.9,2.7),(-4.2,-0.2,-4.0,-2.9)]:
        s.band(a,b,c,d,0,0.45,mat='trim',off=0.09)   # granite foundation
    # corner log-end stacks (alternating protruding ends) on main corners
    for (cu,cv) in [(-6.8,-2.9),(-6.8,2.7),(6.8,2.7),(6.8,-0.9)]:
        for i in range(6):
            z=0.45+i*0.4; s.box(cu-0.17,cu+0.17,cv-0.17,cv+0.17,z,z+0.2,mat='accent')
    F=((-6.8,-2.9),(-4.2,-2.9)); F2=((-0.2,-2.9),(2.2,-2.9)); PF=((-4.2,-4.0),(-0.2,-4.0))
    Bk=((6.8,2.7),(-6.8,2.7)); E=((6.8,-0.9),(6.8,2.7)); W=((-6.8,2.7),(-6.8,-2.9)); SE=((2.2,-0.9),(6.8,-0.9))
    s.win(F2,0.45,1.0,0.1,2.3,'door')                    # 9-pane front door
    s.win(F,0.5,0.9,0.95,2.3); s.win(PF,0.5,0.9,0.95,2.2); s.win(SE,0.5,0.9,0.95,2.3)
    for t in (0.18,0.42,0.66,0.88): s.win(Bk,t,0.9,0.95,2.3)   # multi-pane, 2x6 frames
    s.win(E,0.5,0.9,0.95,2.3); s.win(W,0.5,0.9,0.95,2.3); s.win(W,0.5,0.6,3.5,4.3)
    s.steps(F2,0.45,w=1.5,top=0.3,n=2)
    # prominent granite rock fireplace chimney at L junction, coursed bands
    s.chimney(2.25,-0.95,0,6.5,1.55,mat='roof')
    for z in (1.1,2.2,3.3,4.4,5.5):
        s.box(2.25-0.82,2.25+0.82,-0.95-0.82,-0.95+0.82,z,z+0.13,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 2.8m/total 5.5m from nomination stories/dimensions + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
