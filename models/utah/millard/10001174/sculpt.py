#!/usr/bin/env python3
"""Fillmore American Legion Hall (80 S Main St, Fillmore).
Evidence: 1924-25 one-story Rustic log American Legion Hall, T footprint: large elliptical-octagon meeting hall front (east) segments 21/27ft, smaller rear hall west, full-width wrapping porch round log supports concrete deck, hipped shake roof belcast eaves exposed rafters, pedimented hip entrance, cobblestone chimneys NW/SW. NPS Text Sec.7 viewed; Photos not digitized.
MATCH: REASSIGNED: top 77e787bb 199.8m2 7x29m strip rejected as porch/edge trace; chosen 06e3551f (18.1m, 316.9m2) east octagon block + west rear wing exactly T-plan of Sec.7. Identity held.
Frame u east, v north; anchor = footprint ring vertex-mean, never the NRHP point.
No procedural generator; explicit dimensions from evidence above. Unseen
elevations follow documented bay rhythm; inference labelled in README."""
import math, sys
from pathlib import Path
REF="10001174"; NAME='Fillmore American Legion Hall'; GERS="06e3551f-2ed8-4b58-8213-c38d582a5559"
ANG=0; EAVE=4.2; TOTAL=7.0
WALL=[0.34, 0.23, 0.14, 1]; ROOF=[0.32, 0.3, 0.28, 1]; ACCENT=[0.45, 0.4, 0.34, 1]; TEXTURE="clapboard"
ANCHOR=(-112.3248325, 38.96933683333334)
FOOTPRINTS=[
 {'gersId': '06e3551f-2ed8-4b58-8213-c38d582a5559', 'version': 2, 'outline': [[-112.324672, 38.969259], [-112.324671, 38.9694], [-112.324939, 38.969402], [-112.32494, 38.96935], [-112.324886, 38.96935], [-112.324887, 38.96926], [-112.324672, 38.969259]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000537b116dc7145cc0452dcdad107c43406abddf68c7145cc0075f984c157c43407a8cf2cccb145cc0a8565f5d157c4340624a24d1cb145cc055302aa9137c4340693ba6eeca145cc055302aa9137c434051f9d7f2ca145cc015a930b6107c4340537b116dc7145cc0452dcdad107c4340",-112.3248325,38.96933683333334)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    a,b,c,d=-9.3,14.0,-8.6,7.2  # footprint bbox in u/v metres about anchor
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)

    s.prism([(b-16,c+3),(b-12,c),(b-4,c),(b,c+3),(b,d-3),(b-4,d),(b-12,d),(b-16,d-3)],0,4.2)
    s.roof_hip(b-16,b,c,d,4.2,7.0,4.5,over=0.6)
    s.walls(a,b-14,c+2,d-2,0,3.8); s.roof_hip(a,b-14,c+2,d-2,3.8,5.8,2.6,over=0.45)
    # identity: openings/features

    W(((b,c+3),(b,d-3)),[.5],1.8,0,3.1,'door'); W(((b,c+3),(b,d-3)),[.16,.84],1.1,1.3,3.4)
    for seg in [((b-4,d),(b-12,d)),((b-12,c),(b-4,c))]: W(seg,[.3,.7],1.1,1.3,3.4)
    W(((a,c+2),(a,d-2)),[.5],1.5,1.2,3.3)
    for seg in [((a,d-2),(b-14,d-2)),((b-14,c+2),(a,c+2))]: W(seg,[.35,.7],1.05,1.3,3.3)
    # materials/refinement

    s.roof_hip(b-1.2,b+2.2,c+1,d-1,3.2,4.1,1.2,over=0.3)
    for v in (c+1.8,0,d-1.8): s.column(b+1.6,v,0,3.2,0.22)
    s.box(b-1,b+2.1,c+1.2,d-1.2,0,0.35,mat='trim')
    s.chimney(b-13,d-2.2,3.8,7.5,1.15,mat='accent'); s.chimney(b-13,c+2.2,3.8,7.5,1.15,mat='accent')
    s.roof_gable(b-1,b+2.4,-2.2,2.2,4.0,5.2,axis='u',over=0.25)
    s.steps(((b,c+3),(b,d-3)),0.5,w=2.2,top=0.4,n=3)
    # Stage 5: dark log walls + horizontal log banding, round-log porch, rafters, cobble chimneys
    for h in (0.9,1.7,2.5,3.3): s.band(b-16,b,c,d,h,h+0.18,mat='accent',off=0.1)
    for v in (c+2.2,c+5.5,0,d-5.5,d-2.2): s.column(b+1.75,v,0,3.25,0.24)
    s.box(b-0.6,b+2.2,c+1,d-1,0,0.32,mat='trim'); s.brackets(((b+1.9,c+1.4),(b+1.9,d-1.4)),3.55,n=12)
    W(((b,c+3),(b,d-3)),[.32,.68],1.0,1.3,3.4)
    for seg in [((b-4,d),(b-12,d)),((b-12,c),(b-4,c))]: W(seg,[.5],1.05,1.3,3.4)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 4.2m, hip ridge 7.0 from Sec.7 proportions; Overture ML 3.7 approx eave.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
