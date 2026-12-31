#!/usr/bin/env python3
"""Conway Public Library (100001317), 15 Greenwood Ave., Conway.
Evidence: text+embedded photos (Photos PDF not digitized). ca1900 Neo-Classical 1-story masonry library, brick on raised granite foundation, brownstone lintels/sills, north facade 3 irregular bays, projecting center bay with brownstone Ionic-column pedimented portico, arched recessed entry, copper clock tower (square quoin base, round clock faces, domed roof with gabled dormers, weathervane), east bay pedimented gable fanlight + tripartite window, west bay pair windows, hipped slate roof copper cornices/cresting/dormers, south 3-sided bay window. ca2003 east addition brick hipped roof cross-gable fanlight, flat hyphen connector south glass entrance. Embedded Photos pp32-34 viewed: red brick, green-patina copper tower.
MATCH confident: dfb12ce8-0042-4448-b374-7d873cb2b907 v2 score 115.0 dist 0.0m area 758.4m2 name=Conway Public Library evidence=['point-in-footprint', 'dist 0.0m', "name-sim 1.00 'Conway Public Library'"]. Overture 2026-12-16.0. Anchor = primary footprint ring vertex-mean, never NRHP point [-71.11754199999996, 43.978549000000044].
Frame: u at 0deg from east, v 90deg CCW; explicit dimensions in build(), no generator."""
import math, sys
from pathlib import Path
REF="100001317"; NAME="Conway Public Library"; GERS="dfb12ce8-0042-4448-b374-7d873cb2b907"
ANG=0; EAVE=6.0; TOTAL=13.5
WALL=[0.56, 0.25, 0.18, 1]; ROOF=[0.38, 0.4, 0.42, 1]; ACCENT=[0.20, 0.50, 0.42, 1]; TEXTURE="brick"  # stage6 ACCENT=green-patina copper ONLY (tower/cornices/cresting); glazing uses roof-slate mat, not ACCENT
ANCHOR=(-71.117361025, 43.9785414875)
FOOTPRINTS=[{'gersId': 'dfb12ce8-0042-4448-b374-7d873cb2b907', 'version': 2, 'outline': [[-71.117667, 43.9786294], [-71.1176504, 43.9784855], [-71.1172976, 43.9785065], [-71.1172868, 43.9784124], [-71.1171024, 43.9784233], [-71.1171252, 43.9786217], [-71.1173771, 43.9786067], [-71.1173817, 43.9786464], [-71.117667, 43.9786294]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000900000061342bdb87c751c0baf369ba43fd454020178b9587c751c01b0e4b033ffd45408ef9cacd81c751c0333674b33ffd454029907ea081c751c01d00169e3cfd45401e92109b7ec751c07c9285f93cfd454066e2b1fa7ec751c0f553d27943fd454028733d1b83c751c0c012fefb42fd454087a9882e83c751c0902c054944fd454061342bdb87c751c0baf369ba43fd4540",-71.117361025,43.9785414875)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)

    s.walls(-24.0,-1.8,-5.5,10.2,0,6.0)  # original block, north facade v=10.2
    s.roof_hip(-24.0,-1.8,-5.5,10.2,6.0,8.6,6.0,over=0.4)
    s.walls(-1.8,5.8,-3.8,7.0,0,4.6)  # hyphen connector
    s.box(-1.8,5.8,-3.8,7.0,4.6,4.85,mat='roof')
    s.walls(5.8,20.2,-12.8,8.6,0,5.7)  # 2003 addition, N-S axis
    s.roof_hip(5.8,20.2,-12.8,8.6,5.7,8.2,5.5,over=0.4)
    s.walls(-15.2,-10.6,6.2,10.9,0,6.6)  # projecting center bay / tower base

    N=((-24.0,10.2),(-1.8,10.2))
    for t in (0.1,0.2,0.78,0.86,0.94): s.win(N,t,1.0,1.6,4.9,mat='roof')  # stage6 slate-grey glass
    for t in (0.1,0.2,0.86): s.win(N,t,0.8,0.3,1.2,mat='roof')
    s.win(((-15.2,10.9),(-10.6,10.9)),0.5,2.4,1.2,5.2,'arch',mat='roof')
    s.win(((-15.2,10.9),(-10.6,10.9)),0.5,1.7,1.2,4.2,'door')
    W=((-24.0,-5.5),(-24.0,10.2)); S=((-1.8,-5.5),(-24.0,-5.5))
    s.win(W,0.82,1.0,1.6,4.9,mat='roof')
    for t in (0.12,0.22,0.32,0.42,0.52,0.62): s.win(W,t,0.7,3.2,5.0,mat='roof')
    for t in (0.12,0.24,0.72,0.84): s.win(S,t,1.0,1.6,4.9,mat='roof')
    AN=((5.8,8.6),(20.2,8.6)); AE=((20.2,8.6),(20.2,-12.8)); AS=((20.2,-12.8),(5.8,-12.8))
    for t in (0.18,0.42,0.68,0.86): s.win(AN,t,1.0,1.5,4.6,mat='roof')
    for t in (0.15,0.35,0.55,0.8): s.win(AE,t,1.0,1.5,4.6,mat='roof'); s.win(AE,t,1.0,-0.1,1.2,mat='roof')
    for t in (0.2,0.42,0.64,0.86): s.win(AS,t,1.0,1.5,4.6,mat='roof')
    for t in (0.25,0.5,0.75): s.win(((-1.8,-3.8),(5.8,-3.8)),t,1.8,0.6,3.9,mat='roof')  # hyphen glass south, slate-grey

    s.box(-16.0,-9.8,10.9,12.3,5.5,5.85,mat='trim')  # portico entablature (brownstone)
    s.roof_gable(-16.0,-9.8,10.9,12.3,5.85,7.1,axis='v',over=0.2)
    for u in (-15.4,-13.75,-12.05,-10.4):  # stage5: four Ionic portico columns, regular rhythm
        s.column(u,11.9,1.2,5.5,0.21); s.box(u-0.3,u+0.3,11.6,12.2,5.15,5.5,mat='trim')  # capital
    s.steps(((-16.0,12.3),(-9.8,12.3)),0.5,w=4.2,top=1.2,n=4)
    s.walls(-14.6,-11.2,5.6,9.0,6.6,10.0,mat='accent')  # patina-copper clock tower shaft
    for seg in (((-14.6,9.0),(-11.2,9.0)),((-11.2,5.6),(-14.6,5.6)),((-14.6,5.6),(-14.6,9.0)),((-11.2,9.0),(-11.2,5.6))):
        s.win(seg,0.5,1.5,7.6,9.4,'disc',mat='trim')  # clock faces stand out on patina
    # stage5: domed (stepped-profile) patina roof, not a cone, with gabled dormers
    s.cyl(-12.9,7.3,2.38,10.0,10.45,mat='accent',seg=16)
    s.cone(-12.9,7.3,2.30,10.45,11.35,mat='accent',seg=16)
    s.cone(-12.9,7.3,1.72,11.35,12.15,mat='accent',seg=16)
    s.cone(-12.9,7.3,1.02,12.15,12.85,mat='accent',seg=16)
    s.dormer(-12.9,9.05,'N',10.15,w=0.95,h=1.05,depth=0.95)
    s.dormer(-12.9,5.55,'S',10.15,w=0.95,h=1.05,depth=0.95)
    s.dormer(-14.65,7.3,'W',10.15,w=0.95,h=1.05,depth=0.95)
    s.dormer(-11.15,7.3,'E',10.15,w=0.95,h=1.05,depth=0.95)
    s.cone(-12.9,7.3,0.10,12.85,13.9,mat='accent',seg=6)  # weathervane spike
    # stage5: 2003 addition cross-gable with fanlight, intersecting its hip roof (north)
    s.roof_gable(10.8,15.2,3.0,8.75,5.7,8.05,axis='v',over=0.25)
    s.win(((10.8,8.8),(15.2,8.8)),0.5,1.7,6.15,7.55,'arch',mat='roof')  # cross-gable fanlight glass
    s.dormer(-20.0,8.6,'N',6.2,w=1.5,h=1.7,depth=2.2)
    s.dormer(-5.5,8.6,'N',6.2,w=1.5,h=1.7,depth=2.2)
    s.dormer(-22.4,2.0,'W',6.2,w=1.5,h=1.7,depth=2.2)
    # stage6: dormer glazing overlays in slate-grey (dormer() defaults to ACCENT);
    # entry door panel likewise (door() hardcodes ACCENT), trim transom kept
    for u,v in ((-12.9,9.05),(-12.9,5.55)): s.box(u-0.3,u+0.3,v-0.07,v+0.07,10.4,11.05,mat='roof')
    for u in (-14.65,-11.15): s.box(u-0.07,u+0.07,7.01,7.59,10.4,11.05,mat='roof')
    for u in (-20.0,-5.5): s.box(u-0.47,u+0.47,8.53,8.67,6.45,7.75,mat='roof')
    s.box(-22.47,-22.33,1.54,2.46,6.45,7.75,mat='roof')
    s.box(-13.75,-12.05,10.84,10.98,1.2,4.2,mat='roof')  # entry door, not patina
    s.box(-13.5,-12.3,10.9,11.02,3.55,4.05,mat='trim')  # door transom
    # stage6: documented copper cresting on original ridge + quoin strips on
    # tower-base bay, strengthening original block against the addition
    s.box(-18.0,-7.8,2.28,2.42,8.6,8.88,mat='accent')
    for u in (-15.2,-10.6): s.box(u-0.18,u+0.18,10.78,11.02,1.2,6.6,mat='trim')
    s.walls(-15.0,-10.8,-7.2,-5.5,1.2,4.8)  # south 3-sided bay (rect approx)
    s.roof_hip(-15.0,-10.8,-7.2,-5.5,4.8,5.7,1.4,over=0.15)
    s.chimney(-19.5,-4.2,6.8,9.4,0.9,mat='wall')
    s.band(-24.0,-1.8,-5.5,10.2,0,1.15,mat='trim',off=0.07)  # stage6 granite foundation, not copper
    s.band(-24.0,-1.8,-5.5,10.2,5.6,6.0,mat='accent',off=0.12)

    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.0m/total 13.5m clock tower from 1-story form + photos; ridge 8.6m.",photo_credit="NRHP nomination (see README evidence)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
