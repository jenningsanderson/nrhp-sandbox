#!/usr/bin/env python3
"""Anderson--Clark Farmstead (378 W. Clark St., Grantsville).
Evidence: 1941 red brick Minimal Traditional/Colonial Revival Clark house ~2,700 sq ft main floor full basement, symmetrical south facade simple gable cornice returns, paneled door Federal pediment surround, flanking tripartite picture windows brick hoods, 1/1 side windows, basement glass-block wells. Farmstead outbuildings (barns/shelters/granary) NOT modelled. NPS Text Sec.7 + Photos viewed.
MATCH: Score 38.9 margin, 1.1m, 165.6m2; strong match for main house.
Frame u east, v north; anchor = footprint ring vertex-mean, never the NRHP point.
No procedural generator; explicit dimensions from evidence above. Unseen
elevations follow documented bay rhythm; inference labelled in README."""
import math, sys
from pathlib import Path
REF="05001627"; NAME='Anderson--Clark Farmstead'; GERS="5b4919ef-1d45-47e6-bb3d-dd03d5b323a3"
ANG=0; EAVE=4.2; TOTAL=6.8
WALL=[0.6, 0.26, 0.18, 1]; ROOF=[0.32, 0.3, 0.28, 1]; ACCENT=[0.88, 0.86, 0.8, 1]; TEXTURE="brick"
ANCHOR=(-112.47771085, 40.60263796666667)
FOOTPRINTS=[
 {'gersId': '5b4919ef-1d45-47e6-bb3d-dd03d5b323a3', 'version': 5, 'outline': [[-112.4776338, 40.6027079], [-112.4777979, 40.602708], [-112.4777978, 40.6025859], [-112.4777009, 40.602586], [-112.4777008, 40.60262], [-112.4776339, 40.60262], [-112.4776338, 40.6027079]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000b69d5b8d911e5cc03ac54f88254d44403da6a43d941e5cc0cf842689254d44407346393d941e5cc0efc3e688214d444044b1cba6921e5cc08483bd89214d4440795160a6921e5cc030f5f3a6224d444080fdc68d911e5cc030f5f3a6224d4440b69d5b8d911e5cc03ac54f88254d4440",-112.47771085,40.60263796666667)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    a,b,c,d=-7.4,6.5,-5.8,7.7  # footprint bbox in u/v metres about anchor
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)

    s.box(a,b,c,d,0,0.9,mat='trim'); s.walls(a,b,c,d,0.9,4.2)
    s.roof_gable(a,b,c,d,4.2,6.8,axis='v',over=0.55)
    # identity: openings/features

    W(((a,c),(b,c)),[.5],1.25,0.9,3.5,'door'); W(((a,c),(b,c)),[.18,.82],2.0,1.6,3.6)
    for seg in [((b,c),(b,d)),((a,d),(a,c)),((b,d),(a,d))]:
        W(seg,[.3,.7],1.05,1.6,3.6); W(seg,[.3,.7],0.9,0.25,0.8)
    # materials/refinement

    s.band(a,b,c,d,3.9,4.2,off=0.16)
    s.roof_gable(-1.3,1.3,c-1.4,c+0.2,3.7,4.6,axis='v',over=0.25)
    for u in (-1.1,1.1): s.column(u,c-1.1,0.9,3.7,0.12)
    s.chimney(b-2.2,0,4.4,7.5,0.85,mat='accent')
    s.steps(((a,c),(b,c)),0.5,w=2.0,top=0.9,n=4)
    # Stage 5: front gable emphasis, Federal pediment, tripartite windows/hoods, glass-block wells
    s.box(a-0.3,b+0.3,c-0.3,c+0.25,4.15,4.65,mat='trim'); s.box(a-0.3,b+0.3,d-0.25,d+0.3,4.15,4.65,mat='trim')
    W(((a,c),(b,c)),[.18,.82],2.25,1.5,3.7); s.seg((a+0.7,c-0.1),(b-0.7,c-0.1),3.72,4.02,'accent',0.1)
    s.roof_gable(-1.55,1.55,c-1.65,c+0.25,3.85,4.85,axis='v',over=0.25)
    for u in (-1.3,1.3): s.column(u,c-1.35,0.9,3.85,0.13)
    W(((a,c),(b,c)),[.5],1.35,0.9,3.6,'door')
    for seg in [((b,c),(b,d)),((a,d),(a,c)),((b,d),(a,d))]:
        W(seg,[.5],1.0,1.6,3.6); W(seg,[.5],0.85,0.22,0.82)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 4.2m, ridge 6.8 from photos; Overture ML 5.1 approx.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
