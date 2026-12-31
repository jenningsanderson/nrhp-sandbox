#!/usr/bin/env python3
"""Gilman, Maj. John, House (88000659), 25 Cass St., Exeter.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-rockingham-10).
c.1737 Georgian 2.5-story gambrel, 5x3-bay main block 40x30ft, clapboard, asphalt gambrel, symmetrical west facade, classical pedimented doorway fluted pilasters, tall narrow 4/4 sash crown caps, two chimneys (south larger), SW ell c.1780, NE ell to barn, south 1-story 5ft shed projection incl 12x15ft ell, rear two gable ells + deck. Photos 3 (front/south) and 5 (rear ells/barn) viewed.
MATCH (assumptive identity_held): REJECTED top 96473333 barn-class 83.7m2 12.2m (carriage/connected barn east, too small for 40x30ft=111m2 main block plus ells) and 43ec426d 226.7m2 east neighbour. Chosen f805e7ef 198.2m2 30.1m westmost on Cass St: west facade, main block+SW ell+rear ells; 25-50m but road/size/orientation convergence, assumptive flagged. Adjoining 77cc231f NE ell/barn not in chosen footprint, flagged.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 90deg.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="88000659"; NAME="Gilman, Maj. John, House"; GERS="f805e7ef-2b59-4ae0-b1b2-1c9f31c890aa"
ANG=90; EAVE=6.0; TOTAL=9.6
WALL=[0.94, 0.93, 0.89, 1]; ROOF=[0.22, 0.22, 0.24, 1]; ACCENT=[0.2, 0.24, 0.28, 1]; TEXTURE="clapboard"
ANCHOR=(-70.95449404,42.98439022)
FOOTPRINTS=[
 {'gersId': 'f805e7ef-2b59-4ae0-b1b2-1c9f31c890aa', 'version': 2, 'outline': [[-70.9544922, 42.9844048], [-70.9544544, 42.9844082], [-70.954458, 42.9844295], [-70.954462, 42.9844531], [-70.954625, 42.9844382], [-70.9546014, 42.9842996], [-70.9544291, 42.9843153], [-70.9544395, 42.9843765], [-70.9544866, 42.9843722], [-70.9544922, 42.9844048]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000a00000060d2736616bd51c04103fbf9007e45407e61e8c715bd51c005758016017e4540f5d901d715bd51c0dbdb2dc9017e454096d1c8e715bd51c01179268f027e45406abc749318bd51c070f72812027e4540d06d783018bd51c0a2bb7f87fd7d454072b6ca5d15bd51c0e939330bfe7d4540aea0698915bd51c0b939950c007e454018def64e16bd51c0b90b83e8ff7d454060d2736616bd51c04103fbf9007e4540",-70.95449404,42.98439022)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-5.2,7.0,1.5,10.6,0,EAVE)  # main 12.2 x 9.1m
    s.roof_gable(-5.2,7.0,1.5,10.6,EAVE,7.9,axis='u',over=0.35)  # gambrel lower slope
    s.roof_gable(-5.2,7.0,3.3,8.8,7.9,TOTAL,axis='u',over=0.1)  # gambrel upper slope
    s.walls(-10.0,-5.2,5.6,10.4,0,4.2); s.roof_gable(-10.0,-5.2,5.6,10.4,4.2,6.0,axis='v',over=0.3)  # SW ell
    s.walls(-6.7,-5.2,1.8,5.6,0,3.2); s.roof_shed_u(-6.7,-5.2,1.8,5.6,3.0,4.4,over=0.2)  # south shed, no longer overlapping SW ell
    # stage-5: rear ells at documented 1.5-story scale
    s.walls(-4.6,-0.4,-4.6,1.5,0,3.2); s.roof_gable(-4.6,-0.4,-4.6,1.5,3.2,4.7,axis='v',over=0.25)
    s.walls(0.4,4.6,-2.8,1.5,0,3.0); s.roof_gable(0.4,4.6,-2.8,1.5,3.0,4.4,axis='v',over=0.25)
    s.box(-1.2,1.2,-4.6,1.4,0,0.7,mat='trim')  # rear deck
    s.chimney(-2.6,6.05,7.5,9.9,w=0.95,mat='roof'); s.chimney(4.6,6.05,7.5,9.7,w=0.75,mat='trim')  # larger south stack darker, north painted

    F=((-5.2,10.6),(7.0,10.6)); Bk=((7.0,1.5),(-5.2,1.5))
    for u in (-4.0,-1.6,3.4,5.8):
        s.win(F,(u+5.2)/12.2,0.65,1.0,3.5); s.win(F,(u+5.2)/12.2,0.65,4.0,5.95)
    s.win(F,(0.9+5.2)/12.2,1.15,0.35,3.1,'door'); s.win(F,(0.9+5.2)/12.2,0.65,4.0,5.95)
    N=((7.0,10.6),(7.0,1.5)); S=((-5.2,1.5),(-5.2,10.6))
    for t in (0.3,0.7):
        s.win(N,t,0.8,1.1,3.4); s.win(N,t,0.8,4.0,5.9); s.win(N,t,0.7,6.7,8.3)
        s.win(S,t,0.7,4.1,5.8); s.win(S,t,0.65,6.7,8.2)
    s.win(N,0.5,1.0,0.3,2.8,'door')
    for t in (0.2,0.5,0.8): s.win(Bk,t,0.8,1.2,3.3); s.win(Bk,t,0.8,4.1,5.8)
    for u in (-8.8,-6.6): s.win(((-10.0,10.4),(-5.2,10.4)),(u+10)/4.8,0.8,1.1,3.2)
    s.win(((-4.6,-4.6),(-0.4,-4.6)),0.5,0.9,1.0,2.8); s.win(((0.4,-2.8),(4.6,-2.8)),0.5,0.9,1.0,2.7)

    s.band(-5.2,7.0,1.5,10.6,0,0.55,mat='trim',off=0.07)
    s.band(-5.2,7.0,1.5,10.6,5.75,6.05,mat='trim',off=0.12)  # cornice
    # stage-5: flat fluted-pilaster doorway + full pediment flush on facade
    # (invented freestanding entry columns removed)
    for u in (0.05,1.75):
        s.box(u-0.16,u+0.16,10.6,10.84,0.35,3.25,mat='trim')
        s.box(u-0.22,u+0.22,10.6,10.88,3.05,3.3,mat='trim')  # pilaster capitals
    s.box(-0.25,2.05,10.6,10.92,3.25,3.5,mat='trim')  # entablature
    s.roof_gable(-0.25,2.05,10.6,10.95,3.5,4.05,axis='v',over=0.05,gable='trim')  # triangular pediment
    for u in (-4.0,-1.6,0.9,3.4,5.8): s.box(u-0.5,u+0.5,10.6,10.82,5.95,6.12,mat='trim')  # window caps
    s.steps(((-5.2,10.6),(7.0,10.6)),(0.9+5.2)/12.2,w=1.8,top=0.35,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.0m/total 9.6m from nomination form, documented dimensions and photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
