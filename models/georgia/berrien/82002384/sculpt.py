#!/usr/bin/env python3
"""Berrien County Jail (82002384), N. Jefferson St., Nashville.
Evidence read/viewed: NPS survey/nomination text + Photo 1 (front and west side,
facing northeast). 1903 early-20th-c. Romanesque jail, rectangular plan, two
stories on brick pillars/partial basement, low hipped roof, two small gabled
dormers, southwest corner square tower with metal-shingled concave pyramidal roof,
brackets under eaves, tower pilasters, brick-patterned metal siding on tower,
handmade unpainted common-bond brick, corbeled cornice, second-story sill string
course, segmental-arch lintels, 2/2 first-story sash, iron bars above, one-story
portico encircling from southwest corner (1976).
MATCH: score 64.4, dist 0.6m, area 127.6m2, exact name, margin 43.8.
Frame: u east-southeast at -5.1deg, v north-northeast; front (south) at -v,
tower at southwest (-u,-v) corner.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="82002384"; NAME="Berrien County Jail"; GERS="e58a1b25-35be-4348-b0e5-ab04ebce9fbe"
ANG=-5.1; EAVE=8.3; TOTAL=14.2; W=10.52; D=12.15
WALL=[0.58, 0.34, 0.27, 1]; ROOF=[0.3, 0.3, 0.32, 1]; ACCENT=[0.16, 0.18, 0.2, 1]; TEXTURE="brick"
ANCHOR=(-83.2489748,31.20795102)
FOOTPRINTS=[
 {'gersId': 'e58a1b25-35be-4348-b0e5-ab04ebce9fbe', 'version': 2, 'outline': [[-83.2489141, 31.2080015], [-83.249024, 31.20801], [-83.2490355, 31.2079005], [-83.2489256, 31.2078921], [-83.2489141, 31.2080015]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000d9c06735eecf54c0da0418963f353f40d3fa5b02f0cf54c0b03db32440353f40c1029832f0cf54c0725298f738353f40c8c8a365eecf54c0c598aa6a38353f40d9c06735eecf54c0da0418963f353f40",-83.2489748,31.20795102)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-5.26,5.26,-6.08,6.08,0,8.3)  # two-story rectangular jail block
    s.roof_hip(-5.26,5.26,-6.08,6.08,8.3,9.9,3.2,over=0.4)  # low hip (stage-5)
    s.walls(-5.26,-2.2,-6.08,-3.0,0,11.2)  # southwest corner tower
    s.pyramid(-3.73,-4.54,1.62,1.62,11.2,14.2)  # steep concave pyramidal cap (pyramid approx., stage-5)
    # Stage 2: openings/features
    F=((5.26,-6.08),(-2.2,-6.08)); W=((-5.26,6.08),(-5.26,-3.0))
    E=((5.26,-6.08),(5.26,6.08)); Bk=((5.26,6.08),(-5.26,6.08))
    def barred(seg,t):  # tall narrow barred jail window, Photos 1-2 (stage-5 fix)
        s.win(seg,t,0.65,4.7,7.9)
        L=math.hypot(seg[1][0]-seg[0][0],seg[1][1]-seg[0][1])
        for sg in (-0.18,0,0.18):
            s.B.poly(s.T(*seg[0]),s.T(*seg[1]),t+sg/L,0.055,[(-.5,4.7),(.5,4.7),(.5,7.9),(-.5,7.9)],"trim",0.10)
        s.B.poly(s.T(*seg[0]),s.T(*seg[1]),t,0.65,[(-.5,6.25),(.5,6.25),(.5,6.35),(-.5,6.35)],"trim",0.10)
    for t in (0.10,0.30,0.50,0.70,0.90): barred(F,t)
    for t in (0.25,0.85): s.win(F,t,0.9,1.4,3.4)
    s.win(F,0.55,1.1,0.3,2.8,'door')
    for t in (0.16,0.40,0.64,0.88): barred(W,t)
    for t in (0.25,0.55,0.85): s.win(W,t,0.9,1.4,3.4)
    for seg in (E,Bk):
        for t in (0.20,0.50,0.80): barred(seg,t)
        for t in (0.3,0.65): s.win(seg,t,0.9,1.4,3.4)
    # Stage 3: materials/refinement
    s.box(-5.32,-2.14,-6.14,-2.94,8.3,11.2,mat='trim')  # light brick-patterned metal tower siding
    s.win(((-2.2,-6.14),(-5.26,-6.14)),0.5,0.8,8.9,10.5)
    s.win(((-5.32,-3.0),(-5.32,-6.08)),0.5,0.8,8.9,10.5)
    s.band(-5.26,5.26,-6.08,6.08,4.55,4.8,mat='trim',off=0.07)  # sill string course
    s.band(-5.26,5.26,-6.08,6.08,8.02,8.32,mat='trim',off=0.1)  # corbeled cornice
    s.brackets(F,8.02,n=8)
    s.box(-5.26,5.26,-7.7,-6.08,0,0.4,mat='trim')  # portico deck, south
    s.box(-6.9,-5.26,-6.08,2.5,0,0.4,mat='trim')  # portico deck, west
    s.roof_shed_v(-5.4,5.4,-7.85,-6.0,3.3,4.0,over=0.12)
    s.roof_shed_u(-7.05,-5.15,-6.2,2.6,3.3,4.0,over=0.12)
    for u in (-4.5,-2.5,-0.5,1.5,3.5,5.0): s.column(u,-7.5,0.4,3.3,0.09,mat='trim')
    for v in (-5.0,-2.5,0.0,2.3): s.column(-6.7,v,0.4,3.3,0.09,mat='trim')
    # Stage-5: encircling portico east return (text + Photo 3)
    s.box(5.26,6.9,-6.08,2.5,0,0.4,mat='trim')
    s.roof_shed_u(5.15,7.05,-6.2,2.6,4.0,3.3,over=0.12)
    for v in (-5.0,-2.5,0.0,2.3): s.column(6.7,v,0.4,3.3,0.09,mat='trim')
    for u in (-5.15,-2.32): s.box(u-0.11,u+0.11,-6.16,-6.02,8.3,11.2,mat='trim')  # tower pilasters
    s.dormer(1.5,-4.3,'S',8.3,w=1.1,h=1.3)  # two small gabled dormers
    s.dormer(0.0,4.3,'N',8.3,w=1.1,h=1.3)
    s.steps(F,0.55,w=1.8,top=0.4,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.3m/total 14.2m from nomination form + photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
