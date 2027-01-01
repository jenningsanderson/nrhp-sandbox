#!/usr/bin/env python3
"""Stockton School (18 N Johnson St., Stockton).
Evidence: Colonial Revival 1.5-story brick school, raised concrete basement, hipped roof N-S ridge + hipped central projecting bays west/east, overhang exposed rafters, rusticated brick quoins, symmetrical west facade window bands multi-pane steel sash continuous sills, Roman-arched entrance inscribed block, smaller basement windows. NPS Text Sec.7 + embedded photos viewed.
MATCH: Point-in-footprint score 90, 370.8m2; strong match.
Frame u east, v north; anchor = footprint ring vertex-mean, never the NRHP point.
No procedural generator; explicit dimensions from evidence above. Unseen
elevations follow documented bay rhythm; inference labelled in README."""
import math, sys
from pathlib import Path
REF="100003269"; NAME='Stockton School'; GERS="3df5b9ad-041b-4654-aaaf-f18f5b9461e9"
ANG=0; EAVE=5.8; TOTAL=8.8
WALL=[0.6, 0.29, 0.21, 1]; ROOF=[0.32, 0.3, 0.28, 1]; ACCENT=[0.88, 0.86, 0.8, 1]; TEXTURE="brick"
ANCHOR=(-112.35993926666667, 40.45152365)
FOOTPRINTS=[
 {'gersId': '3df5b9ad-041b-4654-aaaf-f18f5b9461e9', 'version': 5, 'outline': [[-112.3599697, 40.45156], [-112.3600078, 40.451572], [-112.3600748, 40.4514509], [-112.3598688, 40.451386], [-112.3597737, 40.45156], [-112.3599408, 40.451613], [-112.3599697, 40.45156]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000700000042435abe09175cc04417d4b7cc39444084d3275e0a175cc008e57d1ccd39444048872c770b175cc0f89fa124c939444073b6251708175cc0a6ef3504c739444080dd448806175cc04417d4b7cc394440c01f234509175cc067b96c74ce39444042435abe09175cc04417d4b7cc394440",-112.35993926666667,40.45152365)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    a,b,c,d=-11.5,14.0,-15.2,9.9  # footprint bbox in u/v metres about anchor
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)

    s.box(a+3,b-3,c+2,d-2,0,1.5,mat='trim'); s.walls(a+3,b-3,c+2,d-2,1.5,5.8)
    s.roof_hip(a+3,b-3,c+2,d-2,5.8,8.8,4.2,over=0.65)
    s.walls(a,a+3.5,c+7,d-7,0,5.8); s.roof_hip(a,a+3.5,c+7,d-7,5.8,7.8,1.8,over=0.5)
    s.walls(b-3.5,b,c+7,d-7,0,5.8); s.roof_hip(b-3.5,b,c+7,d-7,5.8,7.8,1.8,over=0.5)
    # identity: openings/features

    W(((a,c+7),(a,d-7)),[.5],1.9,0.6,4.2,'arch')
    for seg in [((a+3,c+2),(a+3,d-2)),((b-3,d-2),(b-3,c+2))]:
        W(seg,[.12,.26,.74,.88],1.7,2.6,5.2); W(seg,[.14,.3,.7,.86],1.1,0.35,1.3)
    for seg in [((a+3,d-2),(b-3,d-2)),((b-3,c+2),(a+3,c+2))]:
        W(seg,[.28,.5,.72],1.6,2.6,5.2)
    # materials/refinement

    s.band(a+3,b-3,c+2,d-2,5.45,5.8,off=0.18); s.band(a+3,b-3,c+2,d-2,2.35,2.6,off=0.1)
    for u,v in [(a+3.3,c+2.3),(a+3.3,d-2.3),(b-3.3,c+2.3),(b-3.3,d-2.3)]: s.box(u-0.4,u+0.4,v-0.4,v+0.4,1.5,5.8,mat='trim')
    s.brackets(((a+2.7,c+2),(a+2.7,d-2)),5.55,n=12)
    s.steps(((a,c+7),(a,d-7)),0.5,w=2.6,top=0.9,n=5)
    # Stage 5: continuous-sill steel-sash bands, arched inscribed entrance, quoins, rafters
    for seg in [((a+3,c+2),(a+3,d-2)),((b-3,d-2),(b-3,c+2))]:
        W(seg,[.19,.4,.6,.81],1.55,2.6,5.2); W(seg,[.22,.5,.78],1.0,0.35,1.3)
        s.seg((seg[0][0],seg[0][1]),(seg[1][0],seg[1][1]),2.32,2.6,'trim',0.14)
    for seg in [((a+3,d-2),(b-3,d-2)),((b-3,c+2),(a+3,c+2))]: W(seg,[.39,.61],1.5,2.6,5.2)
    W(((a,c+7),(a,d-7)),[.5],2.05,0.5,4.45,'arch'); s.box(a-0.35,a+0.15,-1.35,1.35,4.45,5.05,mat='trim')
    for u,v in [(a+3.25,c+2.25),(a+3.25,d-2.25),(b-3.25,c+2.25),(b-3.25,d-2.25)]:
        for h in (1.7,3.1,4.5): s.box(u-0.42,u+0.42,v-0.42,v+0.42,h,h+0.8,mat='trim')
    s.brackets(((b-2.7,c+2.3),(b-2.7,d-2.3)),5.55,n=12)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 5.8m incl raised basement, ridge 8.8 from photos; Overture ML 5.1 approx eave.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
