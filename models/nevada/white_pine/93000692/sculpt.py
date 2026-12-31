#!/usr/bin/env python3
"""Capital Theater (460 Aultman St., Ely).
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache tranche2-1).
1916/1929 Capital Theater tall rectangular brick faces N, Spanish Colonial Revival facade: lower third 3 businesses square piers plate glass, concrete band, upper central enriched classical stone door motifs stacked scalloped parapet stone coping, stone vases niches cartouche, recessed side panels blind arcading flat parapets, perpendicular signs (Photo 1).
MATCH: ASSUMPTIVE <=25m: d828336d 93.6m2 at 22.2m fragment/front portion only vs tall theater plan; facade modelled on fragment, fit low. Chosen GERS d828336d-d959-4b49-ae8c-e313dc411599 v2, 93.6 m2,
dist 22.2 m, score 17.8, sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['dist 22.2m'].
Anchor = footprint ring vertex-mean (-114.8943893, 39.247991174999996), never NRHP point.
Frame u at -79 deg (footprint long axis), front -v. Heights eave 10.5 /
total 12.3 m from text/photos/Overture height 3.1840455532073975.
No procedural generator; explicit dimensions from evidence above. Unseen
elevations follow documented bay rhythm; sign lettering not modelled. Stage-5 fix applied 2026-12-30 per JUDGE.md; pending independent re-judge."""
import math, sys
from pathlib import Path
REF="93000692"; NAME="Capital Theater"; GERS="d828336d-d959-4b49-ae8c-e313dc411599"
ANG=-79; EAVE=10.5; TOTAL=12.3
WALL=[0.60, 0.34, 0.25, 1]; ROOF=[0.34, 0.30, 0.27, 1]; ACCENT=[0.24, 0.30, 0.34, 1]; TEXTURE="brick"
ANCHOR=(-114.8943893, 39.247991174999996)
FOOTPRINTS=[
 {'gersId': 'd828336d-d959-4b49-ae8c-e313dc411599', 'version': 2, 'outline': [[-114.8944468, 39.2480374], [-114.8944213, 39.247932], [-114.8943323, 39.2479449], [-114.8943568, 39.2480504], [-114.8944468, 39.2480374]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000c280ca9d3eb95cc0aa9784b0bf9f43402216d6323eb95cc0e1d05b3cbc9f43406a108bbd3cb95cc0e15a92a8bc9f434022bd4d243db95cc03ee1911dc09f4340c280ca9d3eb95cc0aa9784b0bf9f4340",-114.8943893,39.247991174999996)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def fr(v,u,w,a,b,k='rect',m='accent'): s.win(((30,v),(-30,v)),(30-u)/60,w,a,b,k,m)
    def bk(v,u,w,a,b,k='rect',m='accent'): s.win(((-30,v),(30,v)),(u+30)/60,w,a,b,k,m)
    def lf(u,v,w,a,b,k='rect',m='accent'): s.win(((u,-30),(u,30)),(v+30)/60,w,a,b,k,m)
    def rt(u,v,w,a,b,k='rect',m='accent'): s.win(((u,30),(u,-30)),(30-v)/60,w,a,b,k,m)

    # Stage-5: rematch search in cached Overture (2026-12-16) found only this
    # fragment + abutting east neighbour sharing the party wall; retained and
    # labelled FACADE-ONLY. Invented window grid removed; north facade modelled.
    s.box(-6.05,6.05,-4.05,4.05,0,0.35,mat='trim')
    s.walls(-5.9,5.9,-3.9,3.9,0.35,10.50)  # fragment volume, blank party walls
    s.box(-5.9,5.9,-3.9,3.9,10.50,10.85,mat='roof')
    s.band(-5.9,5.9,-3.9,3.9,10.18,10.50,mat='trim',off=0.09)
    for v in (-2.6,0,2.6): lf(-5.92,v,2.05,0.4,3.25)  # 3 businesses, plate glass
    for v in (-3.85,-1.3,1.3,3.85): s.box(-6.22,-5.88,v-0.28,v+0.28,0.35,3.45,mat='wall')  # square piers
    s.box(-6.28,-5.86,-4.0,4.0,3.45,3.92,mat='trim')  # concrete band, lower/upper divide
    s.box(-6.30,-5.86,-1.65,1.65,3.92,10.50,mat='wall')  # central enriched section
    lf(-6.32,0,1.25,4.65,6.75,'arch',m='trim'); lf(-6.32,0,1.25,7.55,9.55,'arch',m='trim')  # stacked stone door motifs
    for v in (-1.12,1.12):  # stone vases in niches
        lf(-6.32,v,0.62,6.85,7.85,'arch',m='roof'); s.cyl(-6.42,v,0.20,6.95,7.62,mat='trim',seg=10)
    lf(-6.32,0,0.85,9.72,10.42,'disc',m='trim')  # cartouche below parapet apex
    for v in (-2.72,2.72):  # recessed side panels, blind arcading
        s.box(-6.08,-5.88,v-0.95,v+0.95,4.15,9.85,mat='wall')
        lf(-6.10,v,1.05,5.1,8.9,'arch',m='wall'); lf(-6.10,v,0.8,4.35,5.0,'arch',m='wall')
    for hw,a,b in [(1.85,10.50,11.25),(1.35,11.25,11.85),(0.80,11.85,12.30)]:  # stacked scalloped parapet
        s.box(-6.32,-5.84,-hw,hw,a,b,mat='wall'); s.box(-6.38,-5.80,-hw,hw,b-0.14,b,mat='trim')
    for v in (-2.72,2.72): s.box(-6.10,-5.84,v-1.18,v+1.18,10.50,10.95,mat='wall')  # flat side parapets
    rt(5.92,-1.8,1.0,4.6,6.4); rt(5.92,1.8,1.0,4.6,6.4); rt(5.92,0,1.4,0.4,2.9,'door')  # plain rear
    s.box(-6.55,-6.28,-0.14,0.14,4.4,8.6,mat='accent')  # perpendicular sign (no lettering)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 10.5/total 12.3 m from Section 7/photos; Overture height 3.1840455532073975. Match: ASSUMPTIVE <=25m: d828336d 93.6m2 at 22.2m fragment/front portion only vs tall theater plan; facade modelled on fragment, fit low",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
