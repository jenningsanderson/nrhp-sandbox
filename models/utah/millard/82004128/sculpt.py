#!/usr/bin/env python3
"""Quarnberg, Peter, House (Off UT 63, Scipio).
Evidence: 1900 1.5-story irregular yellow brick Queen Anne, stone foundation, multi-gable roof, cross gable E-W, small one-story south wing + hip wing west, NE entrance porch + south porch, square east bay hip cap, diamond shingles pediment, dark red brick quoins/shouldered arches/panels, paired windows. NPS Text Sec.7 + Photos viewed.
MATCH: REASSIGNED: top add8abf6 33.4m2 and 82.7m2 candidates rejected as outbuilding/partial; chosen 7406f177 (55.2m east, 148.6m2 12x13m) at published 105 W 100 South coords 39.24333,-112.10556, size/plan convergence. Identity held.
Frame u east, v north; anchor = footprint ring vertex-mean, never the NRHP point.
No procedural generator; explicit dimensions from evidence above. Unseen
elevations follow documented bay rhythm; inference labelled in README."""
import math, sys
from pathlib import Path
REF="82004128"; NAME='Quarnberg, Peter, House'; GERS="7406f177-1fbb-4bb1-be05-a4806926c97d"
ANG=0; EAVE=5.2; TOTAL=8.4
WALL=[0.82, 0.62, 0.34, 1]; ROOF=[0.32, 0.3, 0.28, 1]; ACCENT=[0.55, 0.2, 0.14, 1]; TEXTURE="brick"
ANCHOR=(-112.1056733, 39.24310665)
FOOTPRINTS=[
 {'gersId': '7406f177-1fbb-4bb1-be05-a4806926c97d', 'version': 2, 'outline': [[-112.105743, 39.2431629], [-112.1057376, 39.2430467], [-112.1056036, 39.2430504], [-112.105609, 39.2431666], [-112.105743, 39.2431629]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000fbb1497ec4065cc0de8c3ff61f9f4340487da367c4065cc04bf37d271c9f4340c0159a35c2065cc0cea387461c9f4340734a404cc2065cc0613d4915209f4340fbb1497ec4065cc0de8c3ff61f9f4340",-112.1056733,39.24310665)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    a,b,c,d=-6.0,6.0,-6.6,6.6  # footprint bbox in u/v metres about anchor
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)

    s.box(a,b,c,d,0,0.6,mat='trim'); s.walls(a+1,b-2.5,c+2.5,d,0.6,5.2)
    s.roof_gable(a+1,b-2.5,c+2.5,d,5.2,8.4,axis='v',over=0.5)
    s.walls(a+1,b-1,c,c+4.5,0.6,5.0); s.roof_gable(a+1,b-1,c,c+4.5,5.0,7.6,axis='u',over=0.45)
    s.walls(b-2.5,b,c+4,c+7.5,0.6,4.4); s.roof_hip(b-2.5,b,c+4,c+7.5,4.4,6.0,1.4,over=0.35)
    # identity: openings/features

    W(((a+1,d),(b-2.5,d)),[.3,.65],1.05,1.3,3.8); W(((a+1,d),(b-2.5,d)),[.5],1.15,0.6,3.4,'door')
    for seg in [((b-1,c),(b-1,c+4.5)),((a+1,c+4.5),(a+1,c))]:
        W(seg,[.3,.7],1.0,1.3,3.8); W(seg,[.3,.7],1.0,4.1,5.9)
    W(((b,c+4),(b,c+7.5)),[.5],1.6,1.3,3.8); W(((b-2.5,c+2.5),(b-2.5,d)),[.35,.75],1.0,4.1,5.9)
    W(((a+1,c),(b-1,c)),[.3,.7],1.0,1.3,3.8)
    # materials/refinement

    for u,v in [(a+1.2,d-0.2),(b-2.7,d-0.2),(b-1.2,c+0.2)]:
        for h in (0.8,2.0,3.2,4.4): s.box(u-0.3,u+0.3,v-0.3,v+0.3,h,h+0.65,mat='accent')
    s.roof_hip(b-3,b+0.4,d-3.4,d-0.2,3.3,4.2,1.0,over=0.3)
    for v in (d-3.1,d-1.8,d-0.5): s.column(b-0.1,v,0.6,3.3,0.12)
    s.roof_hip(a+0.6,b-0.6,c-0.3,c+1.8,3.1,3.9,0.9,over=0.3)
    for u in (a+1.2,0,b-1.4): s.column(u,c+0.2,0.6,3.1,0.11)
    s.chimney(0,c+4.5,7.2,8.8,0.8,mat='accent'); s.chimney(-2,c+1,6.8,8.2,0.8,mat='accent')
    s.steps(((a+1,d),(b-2.5,d)),0.5,w=1.7,top=0.6,n=3)
    # Stage 5: warm yellow brick, thin red quoins (above), enlarged east bay, paired windows
    s.walls(b-2.7,b+0.25,c+3.8,c+7.7,0.6,4.55); s.roof_hip(b-2.7,b+0.25,c+3.8,c+7.7,4.55,6.25,1.45,over=0.35)
    W(((b+0.25,c+3.8),(b+0.25,c+7.7)),[.3,.7],0.95,1.3,3.9)
    W(((a+1,d),(b-2.5,d)),[.16,.84],0.95,1.3,3.8); W(((a+1,c),(b-1,c)),[.5],1.0,1.3,3.8)
    s.band(a+1,b-2.5,c+2.5,d,3.85,4.12,mat='accent',off=0.12)
    s.rail(((b-0.1,d-3.1),(b-0.1,d-0.5)),0.6,1.5,n=7)
    W(((a+1,c+2.5),(b-2.5,c+2.5)),[.5],0.8,5.5,6.7,'disc')  # diamond-shingle pediment marker
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 5.2m, ridge 8.4 from photos; Overture ML 3.4 rejected.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
