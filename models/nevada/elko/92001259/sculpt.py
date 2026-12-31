#!/usr/bin/env python3
"""Elko County Courthouse (1911, William H. Weeks), 571 Idaho St, Elko.
Evidence: NPS Text Section 7 + Photo 1 viewed (looking west). Two-story
Neo-Classical, faces southeast on Idaho St, nine-bay symmetrical, raised
masonry foundation, brick walls (yellow, painted) to flat roof with shallow
central dome, cornice/full entablature with ornate balustrade, monumental
pedimented portico on four Tuscan columns with stylized Doric capitals,
coursed terra-cotta quoins, windows with terra-cotta surrounds + key blocks,
centre-hall plan. Three-story brick jail addition at rear joined by enclosed
walkway — separate mass, not in chosen footprint, not modelled.
Match: 7e455314 'Elko County Courthouse' point-in, 897.1 m2, 36.1x24.7 m,
score 115. Frame u=NE along front, v=NW; front/portico -v.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="92001259"; NAME="Elko County Courthouse"; GERS="7e455314-1a51-4436-bc04-1116ce7a48a2"
ANG=48; EAVE=9.6; TOTAL=11.8
WALL=[0.82, 0.72, 0.54, 1]; ROOF=[0.42, 0.4, 0.37, 1]; ACCENT=[0.36, 0.3, 0.22, 1]; TEXTURE="ashlar"
ANCHOR=(-115.762854575, 40.8333867)
FOOTPRINTS=[
 {'gersId': '7e455314-1a51-4436-bc04-1116ce7a48a2', 'version': 1, 'outline': [[-115.7628231, 40.8335824], [-115.7631072, 40.8333383], [-115.762886, 40.833191], [-115.762602, 40.8334351], [-115.7628231, 40.8335824]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000089c8fa17d2f05cc0b642fdd3b26a4440e5d594bfd6f05cc08b8054d4aa6a4440e124cd1fd3f05cc02829b000a66a44404f779e78cef05cc054eb5800ae6a444089c8fa17d2f05cc0b642fdd3b26a4440",-115.762854575,40.8333867)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(p,q,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win((p,q),t,w,h0,h1,kind)
    s.box(-18.3,18.3,-12.6,12.6,0,1.1,mat='accent')  # raised masonry foundation
    s.walls(-18,18,-12.35,12.35,1.1,9.6)
    s.box(-18,18,-12.35,12.35,9.35,9.75,mat='roof')  # flat roof
    s.walls(-6.5,6.5,-15.2,-12.35,1.1,8.6,sides='EW')  # portico cheeks
    s.roof_gable(-6.5,6.5,-15.4,-12.2,8.6,10.3,axis='v',over=0.35)  # pedimented portico
    W((-18,-12.35),(18,-12.35),[0.06,0.17,0.28,0.39,0.61,0.72,0.83,0.94],1.35,2.2,5.0)  # nine-bay front, first floor (centre=entry)
    W((-18,-12.35),(18,-12.35),[0.5],2.0,1.2,4.9,'door')
    W((-18,-12.35),(18,-12.35),[0.06,0.17,0.28,0.39,0.5,0.61,0.72,0.83,0.94],1.35,6.1,8.6)  # second floor
    W((18,-12.35),(18,12.35),[0.18,0.38,0.62,0.82],1.35,2.2,5.0); W((18,-12.35),(18,12.35),[0.18,0.38,0.62,0.82],1.35,6.1,8.6)
    W((-18,12.35),(-18,-12.35),[0.18,0.38,0.62,0.82],1.35,2.2,5.0); W((-18,12.35),(-18,-12.35),[0.18,0.38,0.62,0.82],1.35,6.1,8.6)
    W((18,12.35),(-18,12.35),[0.15,0.32,0.5,0.68,0.85],1.35,2.2,5.0); W((18,12.35),(-18,12.35),[0.15,0.32,0.5,0.68,0.85],1.35,6.1,8.6)  # rear
    for u in (-5.4,-1.8,1.8,5.4): s.column(u,-15.0,1.1,8.6,0.42)  # four Tuscan portico columns
    s.box(-6.7,6.7,-15.5,-12.1,8.25,8.65,mat='trim')  # portico entablature
    s.band(-18,18,-12.35,12.35,5.35,5.7,mat='trim',off=0.08)  # string course
    s.band(-18,18,-12.35,12.35,9.05,9.6,mat='trim',off=0.22)  # full entablature/cornice
    s.rail(((-18,-12.35),(18,-12.35)),9.75,10.55,n=36); s.rail(((18,12.35),(-18,12.35)),9.75,10.55,n=36)  # roof balustrade
    s.rail(((18,-12.35),(18,12.35)),9.75,10.55,n=24); s.rail(((-18,12.35),(-18,-12.35)),9.75,10.55,n=24)
    s.cyl(0,0,6.2,9.7,10.5,mat='trim',seg=20); s.cone(0,0,6.6,10.5,11.8,mat='roof',seg=20)  # shallow central dome
    for u,v in ((-18,-12.35),(18,-12.35),(-18,12.35),(18,12.35)): s.box(u-0.45,u+0.45,v-0.45,v+0.45,1.1,9.6,mat='trim')  # quoins approx
    s.steps(((-6.5,-15.2),(6.5,-15.2)),0.5,w=7.0,top=1.1,n=6)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave/entablature 9.6 m, dome top 11.8 m from Photo 1 proportion two-story courthouse; no Overture height.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
