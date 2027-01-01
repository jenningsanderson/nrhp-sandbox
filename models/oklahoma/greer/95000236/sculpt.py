#!/usr/bin/env python3
"""Mangum Community Building (95000236), 201 W. Lincoln, Mangum.
Evidence: 2.5-story polychromatic native limestone community building/library, 60.5x70.25 ft, gambrel asphalt roof (gambrel approximated), full-width arcaded south front porch with second-story balcony, integral arcaded east porch, massive square stone porch supports, double plank doors, 64 six-over-six windows, four fixed oval attic windows each side elevation, massive west chimney, exposed rafter tails. Photos viewed (south porch front; east gambrel gable with oval windows and arcade).
MATCH: Chosen candidate 1 (score 30.7, dist 9.3m, area 409.2m2, 22.3x19.3m) by size convergence with documented 60.5x70.25ft=395m2; rejected candidate 0 (240.3m2 too small). Score<34 identity_held assumptive. Anchor = footprint ring vertex-mean, never NRHP point.
Frame angle 0 deg; explicit dimensions/features from evidence; no procedural generator."""
import math, sys
from pathlib import Path
REF="95000236"; NAME='Mangum Community Building'; GERS="bfbd8169-917c-4638-9c0a-e1d32f72f3b7"
ANG=0; EAVE=7.6; TOTAL=11.2
WALL=[0.74, 0.68, 0.58, 1]; ROOF=[0.36, 0.33, 0.3, 1]; ACCENT=[0.42, 0.34, 0.26, 1]; TEXTURE="stone"
ANCHOR=(-99.50723402,34.87253993)
FOOTPRINTS=[{'gersId': 'bfbd8169-917c-4638-9c0a-e1d32f72f3b7', 'version': 2, 'outline': [[-99.5071395, 34.8724984], [-99.5071418, 34.872648], [-99.5073832, 34.8726454], [-99.5073805, 34.8724738], [-99.5071794, 34.872476], [-99.5071797, 34.872498], [-99.5071395, 34.8724984]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000a0c03bf974e058c0fae70e07ae6f4140d05be10275e058c0bc75feedb26f41408da262f778e058c09f002fd8b26f414033880fec78e058c0f5ceb238ad6f41401d0d96a075e058c0bf45274bad6f41407c2cd8a175e058c0a7e9b303ae6f4140a0c03bf974e058c0fae70e07ae6f4140",-99.50723402,34.87253993)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-13.5,8.5,-7,11.8,0,EAVE)
    # stage-5: true gambrel profile - steep lower slopes, shallow upper gable
    s.roof_shed_v(-13.5,8.5,-7,-3.5,EAVE,9.8,over=0.4); s.roof_shed_v(-13.5,8.5,8.3,11.8,9.8,EAVE,over=0.4)
    s.roof_gable(-13.5,8.5,-3.5,8.3,9.8,TOTAL,axis='u',over=0.4)
    for u in (-13.5,8.5):  # stepped gambrel gable-end walls
        s.box(u-0.18,u+0.18,-7,11.8,EAVE,8.7,mat='wall'); s.box(u-0.18,u+0.18,-5.4,10.2,8.7,9.8,mat='wall')
    s.roof_shed_v(-13.5,8.5,-8.6,-7,4.6,6.4,over=0.2)  # south porch/balcony roof slope
    s.roof_shed_u(8.5,10.1,-7,11.8,6.4,4.6,over=0.2)  # integral east arcade roof
#STAGE2
    Sf=((8.5,-7),(-13.5,-7)); Ef=((8.5,-7),(8.5,11.8)); Wf=((-13.5,11.8),(-13.5,-7)); Nf=((-13.5,11.8),(8.5,11.8))
    s.win(Sf,0.5,2.0,0.4,3.4,'door'); s.win(Ef,0.35,2.0,0.4,3.4,'door')
    for t in (0.14,0.3,0.7,0.86): s.win(Sf,t,1.5,1.0,3.6,'arch'); s.win(Sf,t,1.1,5.0,7.0)
    for t in (0.18,0.5,0.82): s.win(Ef,t,1.5,1.0,3.6,'arch')
    for t in (0.15,0.35,0.55,0.75,0.9):
        s.win(Ef,t,1.1,5.0,7.0); s.win(Wf,t,1.1,1.2,3.6); s.win(Wf,t,1.1,5.0,7.0); s.win(Nf,t,1.1,1.2,3.6); s.win(Nf,t,1.1,5.0,7.0)
    for t in (0.28,0.44,0.6,0.76): s.win(Ef,t,0.75,8.3,9.2,'disc'); s.win(Wf,t,0.75,8.3,9.2,'disc')
#STAGE3
    for u in (-12,-7,-2,3,7.5): s.box(u-0.45,u+0.45,-8.6,-7.7,0,4.6,mat='wall')  # massive south porch supports
    for t in (0.1,0.3,0.5,0.7,0.9): s.win(((-12,-8.62),(7.5,-8.62)),t,2.6,0.5,4.35,'arch')  # south arcade arches between supports
    for v in (-5.5,-1,3.5,8,11): s.box(9.2,10.0,v-0.45,v+0.45,0,4.6,mat='wall')  # east arcade supports
    for t in (0.14,0.38,0.62,0.86): s.win(((9.62,-5.5),(9.62,11)),t,2.4,0.5,4.35,'arch')  # east arcade arches
    s.brackets(((-13,-7.15),(8,-7.15)),7.5,n=14)  # exposed rafter tails, south eave
    s.box(-13.5,8.5,-8.7,-6.9,4.35,4.65,mat='trim')  # balcony deck
    s.rail(((-13,-8.55),(8,-8.55)),4.65,5.55,n=15)
    s.chimney(-12.8,2,7.0,12.0,1.3)
    s.steps(Sf,0.5,w=3.0,top=0.7,n=4)

    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.6m/total 11.2m from stories in nomination + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
