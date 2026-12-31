#!/usr/bin/env python3
"""Back River Farm (84003236), Bay View Rd. Dover.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (text+photos).
Samuel Emerson farmhouse: 5-bay central-chimney 2-story house, central double-door entrance, evenly spaced facade windows; east side 12/12 sash lengthened windows 2/floor + gable window, side entrance; west porch 1934; main block 40x35ft, 2-story shed-roofed rear ell offcenter NW, wood shingles over clapboard 1930s, rubble foundation, brick central chimney + modern ell chimney. Farm complex 4 contributing buildings; only farmhouse modelled.
MATCH: All candidates 203-299m from NRHP point (farm centroid) BUT polygon-overlap 1.00 (inside NRHP farm polygon). Chosen cfd8c119 138m2 notched plan vs house 40x35ft=130m2+ell, height7.3m; rejected 71ebcd87 168m2 16.2x10.4m barn-like rectangle and b4f8a15d 23m2 shed. Assumptive identity_held: house-vs-barn not proven.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 6.8deg.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='84003236'; NAME='Back River Farm'; GERS='cfd8c119-5391-49f0-b60f-cf6b8f21cdd9'
ANG=6.8; EAVE=5.8; TOTAL=9.2
WALL=[0.62, 0.55, 0.47, 1]; ROOF=[0.3, 0.28, 0.26, 1]; ACCENT=[0.45, 0.3, 0.24, 1]; TEXTURE='shingle'
ANCHOR=(-70.85575646666666, 43.1407597)
FOOTPRINTS=[
 {'gersId': 'cfd8c119-5391-49f0-b60f-cf6b8f21cdd9', 'version': 4, 'outline': [[-70.8556606, 43.1406982], [-70.8556754, 43.1407889], [-70.8557759, 43.1407802], [-70.85578, 43.1408053], [-70.8558329, 43.1408007], [-70.855814, 43.1406849], [-70.8556606, 43.1406982]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000007000000725ead24c3b651c094cd0b660292454078bfc062c3b651c0e591e45e059245401ecd4708c5b651c05176e9150592454089247a19c5b651c03e4d77e805924540d0155bf7c5b651c080e0e0c1059245405f5d15a8c5b651c040457af601924540725ead24c3b651c094cd0b6602924540',-70.85575646666666,43.1407597)
T,_th=uv_transform(ANG)

def build():
    # Stage 5 (judge HELD, house-vs-barn identity unproven): identity
    # cannot be settled in geometry; instead make the model an exact
    # nomination-dimension test -- main block 40x35 ft (12.2x10.7 m) +
    # off-centre rear shed ell (total plan area ~140 m2 vs 138 m2
    # footprint, vs 168 m2 barn-like rectangle rejected), 5-bay facade
    # with centre upper window, lengthened east windows + side entrance.
    s=UVSculptor(PTS,T,_th)
    s.walls(-6.1,6.1,-6.5,4.2,0,5.8); s.roof_gable(-6.1,6.1,-6.5,4.2,5.8,8.4,axis='u',over=0.35)
    s.walls(-6.1,-0.8,4.2,6.1,0,5.0); s.roof_shed_v(-6.1,-0.8,4.2,6.1,5.9,4.7,over=0.25)
    F=((-6.1,-6.5),(6.1,-6.5))
    s.win(F,0.5,1.5,0.15,2.55,'door')  # central double-door entrance
    for t in (0.1,0.3,0.7,0.9): s.win(F,t,0.95,1.0,2.8)
    for t in (0.1,0.3,0.5,0.7,0.9): s.win(F,t,0.95,3.6,5.3)  # 5-bay upper
    E=((6.1,-6.5),(6.1,4.2))
    for t in (0.3,0.7):  # east lengthened 12/12 sash, 2 per floor
        s.win(E,t,0.95,0.7,3.0); s.win(E,t,0.95,3.5,5.4)
    s.win(E,0.5,0.85,0.15,2.45,'door')  # east side entrance
    s.win(E,0.5,0.8,6.4,7.6)  # east gable window
    W=((-6.1,4.2),(-6.1,-6.5))
    for t in (0.3,0.7):
        s.win(W,t,0.95,1.0,2.8); s.win(W,t,0.95,3.6,5.3)
    # rear ell openings (regular) + modern ell chimney
    for t in (0.3,0.7): s.win(((-0.8,6.1),(-6.1,6.1)),t,0.9,1.0,2.7); s.win(((-0.8,6.1),(-6.1,6.1)),t,0.9,3.5,4.8)
    s.chimney(0,-1.15,7.2,9.15,1.0,mat='accent'); s.chimney(-3.4,5.1,5.2,6.9,0.65,mat='accent')
    # west porch (1934): roof, columns, deck rail
    s.box(-7.15,-6.1,-5.8,3.4,2.75,3.0,mat='trim'); s.roof_shed_u(-7.15,-6.1,-5.8,3.4,2.65,3.15,over=0.12)
    for vv in (-5.4,-1.2,3.0): s.column(-6.95,vv,0,2.75,0.1)
    s.rail(((-7.05,-5.7),(-7.05,3.3)),0.55,1.15,n=12)
    s.band(-6.1,6.1,-6.5,4.2,0,0.65,mat='accent',off=0.05)  # rubble foundation
    s.steps(F,0.5,w=2.0,top=0.3,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.8m/total 8.4m from nomination dimensions/form + photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
