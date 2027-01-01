#!/usr/bin/env python3
"""Erickson, Hilda, House (247 W. Main St., Grantsville).
Evidence: 1915 one-story frame/brick Arts & Crafts bungalow, stucco tan, brown brick piers/half walls + east chimney corbelling, low-pitched roof small front gable attic vent, perpendicular rear gable, full-width north porch concrete steps/deck, symmetrical facade fixed windows flanking door, rear extension recessed west. NPS Text Sec.7 + Photos viewed.
MATCH: REASSIGNED by size: candidates ebf5e381 (8.5m,110m2) vs 946a8272 (8.9m,172m2) near-tie; chosen 110m2 converges with 1,124 sq ft main floor (104m2), larger rejected as neighbour/addition mass. Identity held.
Frame u east, v north; anchor = footprint ring vertex-mean, never the NRHP point.
No procedural generator; explicit dimensions from evidence above. Unseen
elevations follow documented bay rhythm; inference labelled in README."""
import math, sys
from pathlib import Path
REF="05001626"; NAME='Erickson, Hilda, House'; GERS="ebf5e381-4d91-408d-b6d1-dca38824c212"
ANG=0; EAVE=3.4; TOTAL=5.6
WALL=[0.8, 0.72, 0.58, 1]; ROOF=[0.32, 0.3, 0.28, 1]; ACCENT=[0.5, 0.3, 0.2, 1]; TEXTURE="stucco"
ANCHOR=(-112.47184911666666, 40.5996658)
FOOTPRINTS=[
 {'gersId': 'ebf5e381-4d91-408d-b6d1-dca38824c212', 'version': 4, 'outline': [[-112.4718374, 40.5997039], [-112.4719193, 40.5997015], [-112.4719143, 40.5996015], [-112.4717913, 40.5996051], [-112.4717957, 40.599692], [-112.4718367, 40.5996908], [-112.4718374, 40.5997039]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000e6817e95321e5cc04fe4ee18c34c44407af601ed331e5cc05beecc04c34c4440f14009d8331e5cc0f790f0bdbf4c4440640223d4311e5cc0e58123dcbf4c44402e7997e6311e5cc01fd61bb5c24c44405de38e92321e5cc025db0aabc24c4440e6817e95321e5cc04fe4ee18c34c4440",-112.47184911666666,40.5996658)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    a,b,c,d=-5.9,4.9,-7.1,4.2  # footprint bbox in u/v metres about anchor
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)

    s.walls(a,b,c+2.5,d-2,0,3.4); s.roof_gable(a,b,c+2.5,d-2,3.4,5.6,axis='u',over=0.6)
    s.walls(a+1,b-2,c,c+3,0,3.1); s.roof_gable(a+1,b-2,c,c+3,3.1,4.9,axis='v',over=0.45)
    # identity: openings/features

    W(((a,d-2),(b,d-2)),[.5],1.15,0.3,2.9,'door'); W(((a,d-2),(b,d-2)),[.2,.8],1.5,1.1,2.9)
    for seg in [((b,c+2.5),(b,d-2)),((a,d-2),(a,c+2.5)),((a+1,c),(b-2,c))]:
        W(seg,[.3,.7],1.0,1.1,2.9)
    # materials/refinement

    s.roof_hip(a-0.3,b+0.3,d-2.2,d+0.4,3.1,4.0,1.1,over=0.3)
    for u in (a+0.5,0,b-0.5): s.box(u-0.26,u+0.26,d-0.35,d+0.15,0,3.1,mat='accent')
    s.box(a,b,d-2,d+0.3,0,0.35,mat='trim')
    s.chimney(b-0.4,0,2.6,6.0,0.9,mat='accent')
    s.dormer(0,d-2,'N',3.8,w=1.6,h=1.4,depth=1.3)
    s.steps(((a,d-2),(b,d-2)),0.5,w=2.0,top=0.4,n=3)
    # Stage 5: slim brick piers/half-walls, porch deck/steps, symmetrical windows, gable vent
    s.box(a+0.4,b-0.4,d-0.55,d+0.15,0,1.05,mat='accent')
    s.box(a-0.25,b+0.25,d-2.1,d+0.55,0,0.38,mat='trim')
    W(((a,d-2),(b,d-2)),[.36,.64],1.05,1.1,2.9)
    for seg in [((b,c+2.5),(b,d-2)),((a,d-2),(a,c+2.5))]: W(seg,[.5],0.95,1.1,2.9)
    W(((a+1,c),(b-2,c)),[.5],0.95,1.1,2.9)
    s.box(-0.55,0.55,d-2.25,d-1.85,4.35,5.15,mat='accent')  # front gable vent
    s.band(b-1.1,b+0.25,-0.75,0.75,5.15,5.5,mat='accent',off=0.12)  # chimney corbelling
    s.steps(((a,d-2),(b,d-2)),0.5,w=2.4,top=0.42,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 3.4m, ridge 5.6 from photos; Overture ML 4.4 approx total.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
