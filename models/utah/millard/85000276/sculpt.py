#!/usr/bin/env python3
"""Meadow Tithing Granary (Off U.S. 91, Meadow).
Evidence: 1.5-story frame square tithing granary, gable roof, exposed balloon frame 'inside out' horizontal siding, door centered east gable end with loft door above, gable ends horizontal boards; moved to NW corner of lot, skewed orientation. NPS Text Sec.7 + Photos viewed.
MATCH: REASSIGNED: top 7fe2acb8 252.5m2 19x19m rejected as lot/merged trace; chosen 8b41f435 (28.0m, 116.9m2) nearer square granary scale, still larger than building. Identity held.
Frame u east, v north; anchor = footprint ring vertex-mean, never the NRHP point.
No procedural generator; explicit dimensions from evidence above. Unseen
elevations follow documented bay rhythm; inference labelled in README."""
import math, sys
from pathlib import Path
REF="85000276"; NAME='Meadow Tithing Granary'; GERS="8b41f435-a2ff-4031-9f6d-1dfa1416c0e5"
ANG=0; EAVE=3.6; TOTAL=6.2
WALL=[0.58, 0.48, 0.36, 1]; ROOF=[0.32, 0.3, 0.28, 1]; ACCENT=[0.45, 0.3, 0.22, 1]; TEXTURE="clapboard"
ANCHOR=(-112.41248615, 38.8869548)
FOOTPRINTS=[
 {'gersId': '8b41f435-a2ff-4031-9f6d-1dfa1416c0e5', 'version': 5, 'outline': [[-112.4125317, 38.8870218], [-112.4125317, 38.8868878], [-112.4124406, 38.8868878], [-112.4124406, 38.8870218], [-112.4125317, 38.8870218]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000000d045ceb661a5cc066eb2aee897143400d045ceb661a5cc0561c188a85714340ba22426d651a5cc0561c188a85714340ba22426d651a5cc066eb2aee897143400d045ceb661a5cc066eb2aee89714340",-112.41248615,38.8869548)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    a,b,c,d=-3.9,3.9,-7.4,7.4  # footprint bbox in u/v metres about anchor
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)

    s.walls(a+0.5,b-0.5,c+3,d-3,0,3.6); s.roof_gable(a+0.5,b-0.5,c+3,d-3,3.6,6.2,axis='u',over=0.45)
    # identity: openings/features

    W(((b-0.5,c+3),(b-0.5,d-3)),[.5],1.15,0,2.6,'door'); W(((b-0.5,c+3),(b-0.5,d-3)),[.5],0.95,3.9,5.1)
    W(((a+0.5,d-3),(a+0.5,c+3)),[.5],0.9,1.4,2.8)
    for seg in [((a+0.5,d-3),(b-0.5,d-3)),((b-0.5,c+3),(a+0.5,c+3))]: W(seg,[.5],0.85,1.6,2.9)
    # materials/refinement

    s.band(a+0.5,b-0.5,c+3,d-3,3.35,3.65,off=0.12)
    for u in (a+1.2,b-1.2): s.box(u-0.18,u+0.18,c+2.85,c+3.2,0,3.6,mat='accent')
    s.steps(((b-0.5,c+3),(b-0.5,d-3)),0.5,w=1.5,top=0.45,n=3)
    # Stage 5: weathered boards, exposed balloon framing, solid loft door (rect, above)
    for h in (0.8,1.6,2.4,3.2): s.band(a+0.5,b-0.5,c+3,d-3,h,h+0.14,mat='accent',off=0.09)
    for u in (a+0.9,a+2.4,0,b-2.4,b-0.9):
        s.box(u-0.13,u+0.13,c+2.82,c+3.18,0,3.6,mat='accent'); s.box(u-0.13,u+0.13,d-3.18,d-2.82,0,3.6,mat='accent')
    for v in (c+3.6,0,d-3.6):
        s.box(b-0.68,b-0.32,v-0.13,v+0.13,0,3.6,mat='accent'); s.box(a+0.32,a+0.68,v-0.13,v+0.13,0,3.6,mat='accent')
    s.box(b-0.62,b-0.3,-0.62,0.62,3.85,5.15,mat='accent')  # solid loft door panel
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 3.6m, ridge 6.2 from photos; Overture ML 3.2 approx eave.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
