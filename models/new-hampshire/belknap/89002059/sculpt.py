#!/usr/bin/env python3
"""First Baptist Church of Gilmanton (89002059), Province Rd./NH 107, .25 mi. N of Stage Rd., Gilmanton.
Evidence: NPS nomination Text Section 7 read + Photos PDF (see README for photo-view note). 1842 Greek Revival wooden church, SW gable front to Province Rd, rectangular post-and-beam main block, flush-boarded pediment, 4 pilasters/3 bays: central tall 20/20 sash, side doors with short 7/7 windows above, board landing; 3 tall 20/20 windows each lateral facade; rear gable 6/6 attic window; brick chimneys each roof slope near NE end; two-stage square belfry astride SW ridge, flush boarding, corner+flanking pilasters, rectangular louvers, pedimented cornice each side, low-pitched gable cap. Photo 1 viewed. Horsesheds are second contributing building, not in chosen footprint, not modelled.
MATCH: confident: top score 90 point-in-footprint, area 205.2m2; ML outline squarish 14.5x14.7m so main block modelled 12x14.7m inside it. GERS 2f17c0ea-6554-434a-9504-7f1c02eb1107 v4 score 90.0 dist 0.0m area 205.2m2 sources ['Microsoft ML Buildings']. Anchor=footprint ring vertex-mean, never NRHP point [-71.35351989599997, 43.38106612900003].
Frame u at -32deg. No procedural generator; explicit dimensions from evidence."""
import math, sys
from pathlib import Path
REF="89002059"; NAME="First Baptist Church of Gilmanton"; GERS="2f17c0ea-6554-434a-9504-7f1c02eb1107"
ANG=-32; EAVE=5.2; TOTAL=13.5
WALL=[0.93, 0.92, 0.88, 1]; ROOF=[0.28, 0.28, 0.3, 1]; ACCENT=[0.16, 0.19, 0.22, 1]; TEXTURE="clapboard"
ANCHOR=(-71.35351281666667,43.381011916666665)
FOOTPRINTS=[{'gersId': '2f17c0ea-6554-434a-9504-7f1c02eb1107', 'version': 4, 'outline': [[-71.3535377, 43.3809673], [-71.3535305, 43.3809757], [-71.3534687, 43.3809477], [-71.3533795, 43.3810516], [-71.3535321, 43.3811207], [-71.3536284, 43.3810085], [-71.3535377, 43.3809673]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000ccd9965ca0d651c0372c5789c3b04540dee8633ea0d651c00d09cecfc3b0454037aa2e3b9fd651c0437eece4c2b04540ebe40cc59dd651c0530b804cc6b0454084e51945a0d651c0102a2790c8b04540f53b03d9a1d651c0bf7ff3e2c4b04540ccd9965ca0d651c0372c5789c3b04540",-71.35351281666667,43.381011916666665)
T,_th=uv_transform(ANG)
F=((-6,-5.3),(6,-5.3)); Bk=((6,9.4),(-6,9.4)); Lf=((-6,9.4),(-6,-5.3)); Rt=((6,-5.3),(6,9.4))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-6,6,-5.3,9.4,0,EAVE); s.roof_gable(-6,6,-5.3,9.4,EAVE,8.2,axis='v',over=.35)
    s.walls(-2.1,2.1,-5.6,-1.6,7.4,10.2); s.box(-2.35,2.35,-5.85,-1.35,10.2,10.55,mat='trim')
    s.walls(-1.85,1.85,-5.35,-1.85,10.55,12.7); s.roof_gable(-1.85,1.85,-5.35,-1.85,12.7,TOTAL,axis='u',over=.3)
    s.box(-6.2,6.2,-6.1,-5.3,0,.55,mat='trim')
    s.win(F,.5,1.5,1.0,4.6); s.win(F,.18,1.1,0,.0+2.6,'door'); s.win(F,.82,1.1,0,2.6,'door')
    s.win(F,.18,.9,3.4,4.6); s.win(F,.82,.9,3.4,4.6)
    for t in (.25,.5,.75): s.win(Lf,t,1.3,1.2,4.5); s.win(Rt,t,1.3,1.2,4.5)
    s.win(Bk,.5,.9,5.6,7.0)
    for seg in [((-1.85,-5.35),(1.85,-5.35)),((1.85,-1.85),(-1.85,-1.85)),((-1.85,-1.85),(-1.85,-5.35)),((1.85,-5.35),(1.85,-1.85))]: s.win(seg,.5,1.0,11.0,12.4)
    s.band(-6,6,-5.3,9.4,4.75,EAVE,mat='trim',off=.12); s.band(-6,6,-5.3,9.4,0,.6,mat='accent',off=.05)
    for u in (-5.8,-2,2,5.8): s.box(u-.28,u+.28,-5.55,-5.25,.6,4.85,mat='trim')
    s.chimney(-2.6,7.8,6.4,8.6,.7,mat='accent'); s.chimney(2.6,7.8,6.4,8.6,.7,mat='accent')
    s.steps(F,.5,w=8,top=.55,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.2m/total 13.5m from nomination form + photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
