#!/usr/bin/env python3
"""First Presbyterian Church of Lawton (79001990), 8th St. and D Ave., Lawton.
Evidence: First Presbyterian 1902 one-story brick Gothic sanctuary c.41x125 ft, cut-stone foundation, red brick, corner/side buttresses 9ft8, arched stained-glass windows stone sills, large arched north window with diamond side windows, steep cedar-shingle gable roof with two dormers, gable cross ornament, offset west entry gable+hip covered doorway, 1946 two-story brick addition hip roof rectangular windows. Section 7 read; Photos viewed.
MATCH: score 90 point-in-footprint, margin 75.1; 468.4m2; identity confident (sanctuary+addition footprint). Chosen GERS cc1facad-91dc-4ae6-8624-9f7470968cd8 v4, score 90.0, dist 0.0m, area 468.4m2, sources ['Microsoft ML Buildings'].
Anchor = footprint ring vertex-mean (-98.39979894999999, 34.60367241666666), never NRHP point [-98.39978872699999, 34.60373958100007].
Frame: u width 37.57m at 91.9deg, v depth 13.76m, front facade at +v; walls are the exact Overture footprint prism.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="79001990"; NAME='First Presbyterian Church of Lawton'; GERS="cc1facad-91dc-4ae6-8624-9f7470968cd8"
ANG=91.92; EAVE=6.0; TOTAL=11.5; W=37.57; D=13.76
WALL=[0.5, 0.27, 0.22, 1]; ROOF=[0.38, 0.32, 0.3, 1]; ACCENT=[0.82, 0.8, 0.74, 1]; TEXTURE="brick"
ANCHOR=(-98.39979894999999, 34.60367241666666)
FOOTPRINTS=[{'gersId': 'cc1facad-91dc-4ae6-8624-9f7470968cd8', 'version': 4, 'outline': [[-98.3998591, 34.6036561], [-98.3998269, 34.6036569], [-98.399821, 34.6035092], [-98.3997031, 34.6035124], [-98.3997168, 34.603852], [-98.3998668, 34.6038479], [-98.3998591, 34.6036561]]}]
PRISM=[(-2.43, 6.88), (-2.44, 3.93), (-18.78, 3.93), (-18.78, -6.88), (18.78, -6.88), (18.78, 6.87)]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000700000083609f4a979958c0f5c3639a444d4140e8e390c3969958c09bc019a1444d414042d0d1aa969958c0e56a1aca3f4d414007a74fbc949958c0805df2e43f4d41405aeac5f5949958c0e6cfb7054b4d41406530eb6a979958c00f2153e34a4d414083609f4a979958c0f5c3639a444d4140",-98.39979894999999,34.60367241666666)
T,_th=uv_transform(ANG)
# shift frame origin to footprint bounds centre so prism/faces align
_cu,_cv=0.811,-1.309
_T0=T
def T(u,v):
    x,y=_T0(u+_cu,v+_cv); return [x,y]
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing (exact footprint prism, documented roof)
    s.prism(PRISM,0,EAVE,mat='wall')
    s.roof_gable(-W2,W2,-D2,D2,EAVE,TOTAL,axis='v',over=0.35)
    # Stage 2: openings/features (documented bay rhythm)
    for i in range(1): s.win(F,(i+1)/(1+1),1.3,1.6,4.8,'gothic')
    for i in range(5):
        s.win(Lf,(i+1)/(5+1),1.3,1.6,4.8,'gothic'); s.win(Rt,(i+1)/(5+1),1.3,1.6,4.8,'gothic')
    s.win(Bk,0.5,1.2,0.2,min(2.8,EAVE-0.4),'door')
    # Stage 3: materials/refinement (identity features from evidence)
    s.win(F,0.5,2.6,1.4,5.4,'gothic'); s.win(F,0.5,1.6,0.2,3.0,'door')
    for t in (0.18,0.82): s.win(F,t,0.9,3.4,4.6,'disc')
    s.column(0,D2,11.3,12.6,0.06,mat='trim'); s.box(-0.45,0.45,D2-0.05,D2+0.05,12.15,12.32,mat='trim')
    for v in (-D*0.32,-D*0.1,D*0.12,D*0.34):
        s.box(-W2-0.45,-W2,v-0.35,v+0.35,0,3.0,mat='wall'); s.box(W2,W2+0.45,v-0.35,v+0.35,0,3.0,mat='wall')
    s.dormer(-W*0.22,D*0.05,'W',7.6,w=1.3,h=1.6); s.dormer(W*0.22,-D*0.12,'E',7.6,w=1.3,h=1.6)
    s.box(-W2-2.2,-W2,D2-6,D2-2,0,3.4,mat='wall'); s.pyramid(-W2-1.1,D2-4,1.4,2.2,3.4,4.8)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.0m/total 11.5m from nomination form, story count and photo proportion; Overture height 6.363533973693848 not used as sole source.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
