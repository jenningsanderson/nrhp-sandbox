#!/usr/bin/env python3
"""Gran Evangelical Lutheran Church (88000593), CR 92 and CH 20, Bagley vic.
Evidence: NPS nomination Section 7 + Photos PDF viewed (looking north).
1897 rectangular log church, hand-sawn squared logs chinked with cement,
dovetail corners, rubble fieldstone foundation, exterior rubble fieldstone
chimney on east elevation (rebuilt 1937), wood-shingle gable roof, north
principal facade double wood door with boarded transom, boarded window
openings other elevations, about 20ft (E-W) x 25ft (N-S).
MATCH (identity held): sole candidate 80.1m SE of NRHP point (road-junction
point), score 0.0, ML footprint 75.2m2 axis-aligned 7.6x9.8m = church plan
proportions inflated ~1.27x; no other building candidate nearby. Modelled
at documented 6.1x7.6m centred in footprint; footprint judged too-big.
Frame: u east, v north (front +v); W=6.1 D=7.6.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="88000593"; NAME="Gran Evangelical Lutheran Church"; GERS="9c1ad620-630c-43df-8c84-81b12f574b29"
ANG=0.0; EAVE=2.9; TOTAL=5.1; W=6.1; D=7.6; CU=0.0; CV=0.0
WALL=[0.42, 0.33, 0.24, 1]; ROOF=[0.36, 0.32, 0.27, 1]; ACCENT=[0.3, 0.24, 0.18, 1]; TEXTURE="clapboard"
ANCHOR=(-95.4842645, 47.5427425)
FOOTPRINTS=[
 {'gersId': '9c1ad620-630c-43df-8c84-81b12f574b29', 'version': 4, 'outline': [[-95.484315, 47.542698], [-95.484214, 47.542698], [-95.484214, 47.542787], [-95.484315, 47.542787], [-95.484315, 47.542698]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000957d5704ffde57c064cdc82077c54740fb90b75cfdde57c064cdc82077c54740fb90b75cfdde57c0d3d85e0b7ac54740957d5704ffde57c0d3d85e0b7ac54740957d5704ffde57c064cdc82077c54740",-95.4842645,47.5427425)
_T0,_th=uv_transform(ANG)
T=lambda u,v:_T0(u+CU,v+CV)  # model centre offset from anchor (merged footprints)
W2=W/2; D2=D/2
# segments about model centre; F=+v face, Bk=-v, Lf=-u, Rt=+u
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2))
Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.walls(-W2-0.12,W2+0.12,-D2-0.12,D2+0.12,0,0.55,mat='accent')  # fieldstone foundation
    s.roof_gable(-W2,W2,-D2,D2,EAVE,TOTAL,axis='v',over=0.45)  # ridge N-S, gables N/S
    # Stage 2: openings/features
    s.win(F,0.5,1.7,0.1,2.35,'door')  # north double door
    s.win(F,0.5,1.7,2.4,2.8)  # boarded transom
    s.win(Bk,0.5,1.9,1.15,2.25)  # boarded south gable window (photo)
    for seg in (Lf,Rt):
        for t in (0.3,0.72):
            s.win(seg,t,0.95,1.15,2.25)  # boarded side windows
    # Stage 3: materials/refinement
    s.box(W2+0.05,W2+0.85,-0.55,0.55,0,5.35,mat='accent')  # east fieldstone chimney
    s.box(W2-0.02,W2+0.92,-0.62,0.62,5.2,5.5,mat='trim')
    for u in (-W2,W2):
        for v in (-D2,D2):
            s.box(u-0.16,u+0.16,v-0.16,v+0.16,0,EAVE,mat='accent')  # dovetail corner posts
    s.steps(F,0.5,w=1.9,top=0.3,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 2.9m/ridge 5.1m from photo proportion vs 6.1m gable width; no Overture height.",photo_credit="NRHP nomination Photos/Text PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
