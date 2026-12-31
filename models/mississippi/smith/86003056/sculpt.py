#!/usr/bin/env python3
"""Taylorsville Signal Office and Watkins General Store (86003056), 326 Eureka St., Taylorsville.
Evidence: Rectangular frame store 49x22ft, three bays wide, front/rear gables, tin roof, cement-block piers; full-width front porch on wood posts with corrugated-tin shed roof, central double doors flanked by storefront windows with beaded-board panels below, 4/4 sash elsewhere, rear single door flanked by windows, one window each side, painted gable sign 'Watkins Museum / Taylorsville Signal' (lettering not modelled). Photos 1,3,5 exterior viewed.
MATCH: Score 35.0 dist 5.0m margin 8.3 over 320.1m2 neighbour east; 103.7m2 7.9x13.2m fits 22x49ft (6.7x14.9m) allowing porch/ML error. Front north per photo caption (front+east elevations).
Frame: u width 7.9m at 0deg, v depth 13.2m, front facade at +v (unless build() notes otherwise).
Anchor = footprint ring vertex-mean, never NRHP point. No procedural generator;
explicit dimensions from evidence above. Stage-5 fix round addressing independent-judge largest discrepancy; still HELD pending re-judge."""
import math, sys
from pathlib import Path
REF="86003056"; NAME='Taylorsville Signal Office and Watkins General Store'; GERS="90e36700-d7e6-4598-bf93-b4627d50b11d"
ANG=0; EAVE=3.7; TOTAL=5.8; W=7.9; D=13.2
WALL=[0.94, 0.92, 0.87, 1]; ROOF=[0.55, 0.53, 0.5, 1]; ACCENT=[0.25, 0.25, 0.25, 1]; TEXTURE="clapboard"
ANCHOR=(-89.4277335,31.8285885)
FOOTPRINTS=[
 {'gersId': '90e36700-d7e6-4598-bf93-b4627d50b11d', 'version': 1, 'outline': [[-89.427775, 31.828529], [-89.427692, 31.828529], [-89.427692, 31.828648], [-89.427775, 31.828648], [-89.427775, 31.828529]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000f8c264aa605b56c09fc9fe791ad43f40b130444e5f5b56c09fc9fe791ad43f40b130444e5f5b56c054e57b4622d43f40f8c264aa605b56c054e57b4622d43f40f8c264aa605b56c09fc9fe791ad43f40",-89.4277335,31.8285885)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage-5: black sign slab removed (painted lettering not modelled), paired sash + panels.
    s.walls(-W2,W2,-D2,D2,0.35,EAVE)
    s.roof_gable(-W2,W2,-D2,D2,EAVE,TOTAL,axis='v',over=0.35)
    s.win(F,0.5,1.7,0.4,3.15,'door')
    for t in (0.11,0.21,0.79,0.89): s.win(F,t,0.72,1.0,3.15)  # paired 4/4 storefront sash
    for u in (-2.69,2.69):                                   # beaded-board panels below
        s.box(u-1.05,u+1.05,D2+0.02,D2+0.14,0.42,0.95,mat='trim')
    for seg in (Lf,Rt): s.win(seg,0.5,1.1,1.05,3.2)          # side windows enlarged to photo height
    s.win(Bk,0.5,1.05,0.4,2.9,'door')
    for t in (0.18,0.82): s.win(Bk,t,1.0,1.05,3.2)
    s.box(-W2-0.2,W2+0.2,D2,D2+2.1,3.05,3.28,mat='roof')     # porch shed roof
    for u in (-W2+0.25,-1.4,1.4,W2-0.25): s.column(u,D2+1.85,0.35,3.05,0.1)
    s.box(-W2,W2,D2,D2+2.1,0.12,0.35,mat='trim')
    for u in (-W2+0.4,0,W2-0.4):                             # cement-block piers
        for v in (-D2+0.4,0,D2-0.4):
            s.box(u-0.26,u+0.26,v-0.26,v+0.26,0,0.35,mat='trim')
    s.steps(F,0.5,w=2.2,top=0.4,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.7m/total 5.8m from nomination form/photo proportion/footprint; Overture height not relied on.",photo_credit="NRHP nomination Text/Photos PDF (see README evidence label)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
