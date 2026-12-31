#!/usr/bin/env python3
"""Bethany Deaconess Hospital (95000507), 500 Pocatello Highway Ave., American Falls.
Evidence read/viewed: NPS nomination Section 7 + Photos (see README). 107x57ft three-bay one-story raised-basement brick hospital, modified H plan facing north, center side-gable bay shed dormer, full-story portico sweeping shed roof square wood pillars 12 concrete stairs paired doors sidelights transom, east/west front-gable wings stucco gable ends exposed beams/rafters wide eaves, 1/1 sash concrete sills brick-header lintels, Chicago windows east/south, square brick chimney. Photo 1 viewed (view south, trees obscure).
MATCH: Corrected rematch score90 point-in-footprint area752m2 35.3x21.4m vs nomination 32.6x17.4m; ML/OSM rectangle fills H notches and overstates depth, flagged. Original candidates ~112m east rejected (matcher bug).
Anchor = footprint ring vertex-mean, never NRHP point. Frame: u width 35.3m at 24.9deg, v depth 21.4m.
No procedural generator; explicit dimensions from evidence above.
Stage-5 fix (2026-12-30, HELD judge): 107x57ft inset, deep H notches, front-gable wings with stucco gables/beams, Chicago windows, regular 1/1, single portico shed. Identity/footprint caps in README remain honest; no pass claimed."""
import math, sys
from pathlib import Path
REF="95000507"; NAME='Bethany Deaconess Hospital'; GERS="8e2a0f9a-a726-483e-a7f2-77c566a9f43f"
ANG=24.9; EAVE=5.0; TOTAL=7.8; W=32.6; D=17.4  # stage-5 historic 107x57ft inset in 35.3x21.4m rectangle
WALL=[0.55, 0.32, 0.25, 1]; ROOF=[0.36, 0.33, 0.3, 1]; ACCENT=[0.22, 0.26, 0.29, 1]; TEXTURE="brick"
ANCHOR=(-112.848790575,42.783956950)
FOOTPRINTS=[
 {'gersId': '8e2a0f9a-a726-483e-a7f2-77c566a9f43f', 'version': 2, 'outline': [[-112.8486512, 42.7841114], [-112.8490414, 42.7839777], [-112.84893, 42.7838025], [-112.8485397, 42.7839362], [-112.8486512, 42.7841114]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000846d1f4d50365cc0dcb529c35d644540ce7cbdb156365cc08b259b6159644540f8a57ede54365cc0f302eca353644540e43675794e365cc044937a0558644540846d1f4d50365cc0dcb529c35d644540",-112.848790575,42.783956950)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)

    s.walls(-W2,-6.5,-D2,D2,0,EAVE)  # west wing
    s.roof_gable(-W2,-6.5,-D2,D2,EAVE,TOTAL,axis='v',over=0.38,gable='trim')  # front-gable wing, stucco gable end
    s.walls(6.5,W2,-D2,D2,0,EAVE)  # east wing
    s.roof_gable(6.5,W2,-D2,D2,EAVE,TOTAL,axis='v',over=0.38,gable='trim')
    s.walls(-6.5,6.5,-5.4,5.4,0,EAVE)  # centre bay: deep H notches front/rear (stage-5)
    s.roof_gable(-6.5,6.5,-5.4,5.4,EAVE,TOTAL-0.3,axis='u',over=0.4)

    s.win(((-6.5,5.4),(6.5,5.4)),0.5,2.2,1.8,4.4,'door')
    for t in (0.14,0.30,0.70,0.86): s.win(((-6.5,5.4),(6.5,5.4)),t,0.95,2.2,4.3)  # regular 1/1
    for (a,b) in [(-W2,-6.5),(6.5,W2)]:
        for t in (0.22,0.5,0.78):
            s.win(((a,D2),(b,D2)),t,1.0,2.2,4.3); s.win(((a,D2),(b,D2)),t,0.85,0.55,1.55)
            s.win(((b,-D2),(a,-D2)),t,1.0,2.2,4.3)
        s.win(((a,D2),(b,D2)),0.5,1.5,5.7,6.7)
    for seg in (Lf,Rt):  # Chicago window as three lights, 1/1 flanking (stage-6: was one pale slab)
        s.win(seg,0.5,1.25,2.1,4.35)
        for t in (0.444,0.556): s.win(seg,t,0.6,2.35,4.35)
        for t in (0.14,0.86): s.win(seg,t,0.95,2.2,4.3)
        for t in (0.3,0.7): s.win(seg,t,0.8,0.55,1.5)  # basement sash in raised basement
    s.walls(-2.2,2.2,3.9,6.1,5.3,6.7)  # shed dormer centre
    s.roof_shed_v(-2.2,2.2,3.9,6.1,6.9,6.5,over=0.22)
    for cu in (-1.3,0,1.3): s.win(((-2.2,6.1),(2.2,6.1)),(cu+2.2)/4.4,0.8,5.55,6.4)

    for (a,b,c,d) in [(-W2,-6.5,-D2,D2),(6.5,W2,-D2,D2),(-6.5,6.5,-5.4,5.4)]:  # stage-6: brick basement + thin water table, not pale slab
        s.band(a,b,c,d,0,1.62,mat='wall',off=0.07); s.band(a,b,c,d,1.62,1.8,mat='trim',off=0.1)
    s.roof_shed_v(-4.6,4.6,5.4,8.9,6.15,4.75,over=0.28)  # single sweeping portico shed roof
    for u in (-4.2,-1.5,1.5,4.2): s.box(u-0.2,u+0.2,8.35,8.75,1.7,4.9,mat='trim')  # square wood pillars
    s.box(-4.6,4.6,5.4,8.9,0,1.7,mat='wall')  # portico base brick, not pale slab (stage-6)
    s.steps(((-4.6,8.9),(4.6,8.9)),0.5,w=3.2,top=1.7,n=9)
    s.chimney(0,0,6.4,8.6,0.9,mat='wall')
    s.brackets(((-W2,D2+0.3),(-6.5,D2+0.3)),4.95,n=8)  # exposed rafter tails
    s.brackets(((6.5,D2+0.3),(W2,D2+0.3)),4.95,n=8)
    for cu in (-11.4,11.4): s.box(cu-3.6,cu+3.6,D2-0.05,D2+0.22,5.15,5.42,mat='accent')  # exposed gable beam
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.0m/total 7.8m from nomination form, stories and photo proportion; Overture height 4.322669982910156 noted not solely relied on.",photo_credit="NRHP nomination Photos PDF / Text photo pages")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
