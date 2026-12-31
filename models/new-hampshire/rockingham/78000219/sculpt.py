#!/usr/bin/env python3
"""Sandown Old Meetinghouse (78000219), Fremont Rd., Sandown.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (text+photos, cache-rockingham-5).
1773 two-story meetinghouse, uncoursed stone foundation, feathered clapboards, gable roof modillioned cornice returns, each elevation five bays, three doors, 16/12 sash molded casings cap-molded heads; south front paired ten-panel doors fluted pilasters triangular pediment dated 1773, west road entry double eight-panel doors transom pediment, east similar door, rear round-headed pulpit window between stories. Photo: white, west gable + south front, tall sash, pedimented doors, no tower/steeple.
MATCH: confident: top 034bcf97 score90.0 point-in-footprint dist0 area191.0, rectangular 14.5x13.3m; margin huge.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 0deg.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="78000219"; NAME="Sandown Old Meetinghouse"; GERS="034bcf97-031d-4dbd-a858-cc0328c7c076"
ANG=0; EAVE=6.8; TOTAL=10.6
WALL=[0.94, 0.92, 0.87, 1]; ROOF=[0.3, 0.29, 0.28, 1]; ACCENT=[0.3, 0.28, 0.25, 1]; TEXTURE="clapboard"
ANCHOR=(-71.185700400,42.932829150)
FOOTPRINTS=[
 {'gersId': '034bcf97-031d-4dbd-a858-cc0328c7c076', 'version': 2, 'outline': [[-71.1857895, 42.9327689], [-71.1856115, 42.9327688], [-71.1856113, 42.9328894], [-71.1857893, 42.9328895], [-71.1857895, 42.9327689]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000002c9ca4f9e3cb51c0ea1ca8f864774540bc900e0fe1cb51c0555dd1f76477454028d1370ee1cb51c07de47beb6877454097dccdf8e3cb51c012a452ec687745402c9ca4f9e3cb51c0ea1ca8f864774540",-71.185700400,42.932829150)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-7.3,7.3,-6.7,6.7,0,6.8); s.roof_gable(-7.3,7.3,-6.7,6.7,6.8,10.6,axis='u',over=0.35)
    F=((-7.3,-6.7),(7.3,-6.7)); Bk=((7.3,6.7),(-7.3,6.7)); Lf=((-7.3,6.7),(-7.3,-6.7)); Rt=((7.3,-6.7),(7.3,6.7))
    for t in (0.12,0.31,0.69,0.88):
        s.win(F,t,0.95,1.1,3.3); s.win(F,t,0.95,4.3,6.4)
    s.win(F,0.5,1.5,0.6,3.3,'door')
    for seg in (Lf,Rt):
        for t in (0.16,0.84): s.win(seg,t,0.9,1.1,3.3); s.win(seg,t,0.9,4.3,6.4)
        s.win(seg,0.5,1.4,0.6,3.3,'door'); s.win(seg,0.5,0.7,7.8,9.3)
    for t in (0.12,0.31,0.69,0.88): s.win(Bk,t,0.95,1.1,3.3); s.win(Bk,t,0.95,4.3,6.4)
    s.win(Bk,0.5,1.0,3.2,5.2,'arch')
    s.band(-7.3,7.3,-6.7,6.7,6.4,6.8,mat='trim',off=0.12); s.band(-7.3,7.3,-6.7,6.7,0,0.6,mat='accent',off=0.07)
    for seg,t in ((F,0.5),(Lf,0.5),(Rt,0.5)):
        a,b=seg; cu=a[0]+(b[0]-a[0])*t; cv=a[1]+(b[1]-a[1])*t
        s.box(cu-1.1,cu+1.1,cv-0.25,cv+0.25,3.45,3.75,mat='trim')
    s.steps(F,0.5,w=2.0,top=0.6,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.8m/total 10.6m from nomination form/storeys + photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
