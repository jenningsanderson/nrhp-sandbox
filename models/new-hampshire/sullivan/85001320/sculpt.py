#!/usr/bin/env python3
"""Scranton House (85001320), Brook Rd., Goshen.
Evidence read/viewed: NPS nomination Section 7 text + Photos PDF. c.1850 1.5-story dwelling 53x43ft 7x3 bays gable, 12/12 sash plain surrounds, central door 3-pane sidelights granite steps, west-end entrance, clapboard over plank, cut granite foundation, exposed chimney east end, rear shed dormer; ell+garage 41x28ft 5x2 recessed 16ft, 3 overhead garage doors. Photo: long south front, garage ell left/west, chimney east.
MATCH: Chosen 596f7584 (4th by score, all 30.0 polygon-overlap in 85-acre parcel; NRHP point is parcel-scale, dist77.5m not building-scale) area379m2 complex outline with south recess matching main+recessed ell/garage; assumptive identity_held. Rejected 69a0abcf 199m2 rectangle (main only, no ell recess), 3479b568 165m2 (barn-scale NW), cbe21d72 181m2 far east separate house.
Frame: u at 0.5deg from east, v=u+90deg; anchor=footprint ring vertex-mean, never NRHP point.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="85001320"; NAME="Scranton House"; GERS="596f7584-0532-47e6-b440-0425dd6806df"
ANG=0.5; EAVE=3.6; TOTAL=7.4
WALL=[0.94, 0.93, 0.9, 1]; ROOF=[0.22, 0.21, 0.2, 1]; ACCENT=[0.14, 0.16, 0.15, 1]; TEXTURE="clapboard"
ANCHOR=(-72.1299491,43.3124613)
FOOTPRINTS=[{'gersId': '596f7584-0532-47e6-b440-0425dd6806df', 'version': 2, 'outline': [[-72.129735, 43.3125518], [-72.1301478, 43.3125204], [-72.1301355, 43.3124487], [-72.1299969, 43.3124577], [-72.1299876, 43.3124375], [-72.1299383, 43.312442], [-72.129926, 43.3124106], [-72.1297257, 43.3124218], [-72.129735, 43.3125518]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000618907944d0852c029a787b201a845405e297057540852c09aaa20ab00a845401c23d923540852c0bf16aa51fea74540358584de510852c01371299dfea74540adb882b7510852c0a245b6f3fda74540dd3fbbe8500852c0cbf27519fea745409b3924b5500852c03df60e12fda74540d8bc056d4d0852c05bc70270fda74540618907944d0852c029a787b201a84540",-72.1299491,43.3124613)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(0.5,16.7,-5.2,7.9,0,3.6); s.roof_gable(0.5,16.7,-5.2,7.9,3.6,7.4,axis='u',over=.4)
    s.walls(-15.5,-3,-0.3,8.2,0,3.0); s.roof_gable(-15.5,-3,-0.3,8.2,3.0,5.6,axis='u',over=.35)
    s.walls(-3,0.5,0,7.6,0,2.9); s.roof_shed_v(-3,0.5,0,7.6,2.9,3.6,over=.2)
    F=((0.5,-5.2),(16.7,-5.2))
    for u in (1.9,4.2,6.5,10.7,13.0,15.3): s.win(F,(u-.5)/16.2,.9,.85,2.6)
    s.win(F,8.1/16.2,1.05,0,2.5,'door')
    for u in (7.75,9.45): s.win(F,(u-.5)/16.2,.35,.7,2.3)
    s.win(((-15.5,-0.3),(-3,-0.3)),.08,.95,0,2.3,'door')
    # Stage 5: west-end entrance on exposed main west wall south of connector, with granite steps
    s.win(((0.5,-5.2),(0.5,7.9)),0.198,1.0,0,2.5,'door'); s.steps(((0.5,-5.2),(0.5,7.9)),0.198,w=1.7,top=.5,n=3)
    # recess read: ell front is 4.9m (16ft) behind main front; corner boards + ell foundation band sharpen the step
    s.box(0.36,0.64,-5.34,-5.06,0,3.6,mat='trim'); s.box(-3.14,-2.86,-0.44,-0.16,0,3.0,mat='trim')
    s.band(-15.5,-3,-0.3,8.2,0,.55,mat='accent',off=.07)
    for u in (-12.8,-9.3,-5.8): s.win(((-15.5,-0.3),(-3,-0.3)),(u+15.5)/12.5,1.8,2.45,2.82)  # garage transoms, regular
    for t in (.2,.45,.7,.92): s.win(((0.5,7.9),(16.7,7.9)),t,.9,.85,2.6)
    for t in (.3,.7): s.win(((16.7,-5.2),(16.7,7.9)),t,.85,.85,2.5)
    s.chimney(16.1,1.35,6.2,8.2,.9,mat='accent')
    s.band(0.5,16.7,-5.2,7.9,0,.6,mat='accent',off=.07)
    s.steps(F,8.1/16.2,w=1.9,top=.5,n=3)
    for u in (-12.8,-9.3,-5.8): s.box(u-1.25,u+1.25,-0.55,-0.3,0,2.35,mat='accent')
    s.dormer(8.6,7.6,'N',4.6,w=2.4,h=1.3,depth=2.2)  # Stage 5: rear shed dormer narrowed (was very wide)
    for u in (1.9,4.2,6.5,10.7,13.0,15.3):
        s.box(u-.72,u-.48,-5.38,-5.2,.85,2.6,mat='accent'); s.box(u+.48,u+.72,-5.38,-5.2,.85,2.6,mat='accent')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"1.5-story, 43ft depth steep gable from photo; eave/ridge estimated; no Overture height used except as noted.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
