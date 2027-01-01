#!/usr/bin/env python3
"""Bemidji Carnegie Library (80001936), 426 Bemidji Ave., Bemidji.
Evidence: One-story Neo-Classical brown-brick library on high (5 ft) Bedford-limestone basement, low hipped roof, limestone lintels/frieze/tympanum, quoins, recessed Ionic-colonnaded entrance portico reached by short stone stair; photos show pedimented front, paired tall windows flanking entry, two brick chimneys. Footprint includes stepped NE addition, modelled lower.
MATCH: GERS 2a3d2128-8b41-4e3b-85b0-a0a24a810172 v1 score 54.8 dist 5.2m area 264.8m2 margin 54.8; anchor=footprint ring vertex-mean, never NRHP point. Held: awaiting judge; stepped addition in footprint approximated.
Frame: u at 0deg from east. No procedural generator; explicit dimensions from evidence."""
import math, sys
from pathlib import Path
REF="80001936"; NAME="Bemidji Carnegie Library"; GERS="2a3d2128-8b41-4e3b-85b0-a0a24a810172"
ANG=0; EAVE=5.6; TOTAL=7.4
WALL=[0.42, 0.27, 0.2, 1]; ROOF=[0.25, 0.25, 0.27, 1]; ACCENT=[0.78, 0.72, 0.62, 1]; TEXTURE="brick"
ANCHOR=(-94.87932356,47.47269543)
FOOTPRINTS=[{'gersId': '2a3d2128-8b41-4e3b-85b0-a0a24a810172', 'version': 1, 'outline': [[-94.8793319, 47.4727474], [-94.8794587, 47.4727476], [-94.8794591, 47.4725962], [-94.8793365, 47.472596], [-94.8793364, 47.4726337], [-94.8792671, 47.4726336], [-94.8792669, 47.472717], [-94.8792237, 47.4727169], [-94.8792235, 47.4727829], [-94.8793318, 47.472783], [-94.8793319, 47.4727474]]}]
PTS_UV=[(-0.63, 5.74), (-10.17, 5.77), (-10.2, -10.97), (-0.97, -10.99), (-0.97, -6.82), (4.25, -6.83), (4.26, 2.38), (7.51, 2.37), (7.53, 9.67), (-0.62, 9.68)]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b00000017354ef946b857c070229ffc82bc4740b1ab240d49b857c099a14cfe82bc4740db2ad20e49b857c0609b43087ebc4740766b990c47b857c0371c96067ebc4740ac0b2e0c47b857c0663ed6427fbc4740b9bc83e945b857c0d17eff417fbc474024fdace845b857c0b2a19bfd81bc47408f577b3345b857c01de2c4fc81bc4740fa97a43245b857c0d4cd6a2684bc47404dd5e2f846b857c0698d412784bc474017354ef946b857c070229ffc82bc4740",-94.87932356,47.47269543)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-10.2,4.3,-11,5.8,0,EAVE); s.roof_hip(-10.2,4.3,-11,5.8,EAVE,TOTAL,4.5,over=.45)
    s.walls(-0.6,7.5,2.4,9.7,0,4.7); s.roof_hip(-0.6,7.5,2.4,9.7,4.7,6.0,2.6,over=.35)
    s.band(-10.2,4.3,-11,5.8,0,1.5,mat='trim',off=.08)
    # Stage 2: openings/features
    F=((4.3,-6.8),(4.3,2.4)); N=((-10.2,5.8),( -0.6,5.8)); Sf=((-10.2,-11),( -1,-11)); W=((-10.2,-11),(-10.2,5.8))
    s.win(F,.5,1.6,1.5,4.3,'door')
    for t in (.16,.84): s.win(F,t,1.15,2.1,4.6)
    for t in (.2,.45,.7,.9): s.win(W,t,1.1,2.1,4.6); s.win(W,t,.9,.35,1.2)
    for t in (.25,.55,.85): s.win(Sf,t,1.1,2.1,4.6)
    for t in (.3,.7): s.win(N,t,1.1,2.1,4.6)
    E=((7.5,2.4),(7.5,9.7))
    for t in (.3,.7): s.win(E,t,1.0,1.9,4.0)
    # Stage 3: materials/refinement
    s.box(4.3,5.6,-4.1,-0.3,5.15,5.45,mat='trim')
    s.roof_gable(4.2,5.7,-4.2,-0.2,5.45,6.45,axis='u',over=.15)
    for v in (-3.7,-0.7): s.column(5.35,v,1.5,5.15,.17)
    s.steps(F,.5,w=2.2,top=1.5,n=5)
    s.band(-10.2,4.3,-11,5.8,5.15,5.6,mat='trim',off=.09)
    s.chimney(-8.5,-6,6.2,8.6,.85); s.chimney(-8.5,2,6.2,8.6,.85)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.6m/total 7.4m from nomination form, photo proportion and footprint scale.",photo_credit="NRHP nomination Photos PDF / substitute evidence noted in README")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
