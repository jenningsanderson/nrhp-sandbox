#!/usr/bin/env python3
"""New Perry Hotel (04000241), 800 Main St., Perry.
Evidence: 1925 three-story masonry Neoclassical Revival hotel, stucco, low-pitched hip roof, three-part facade with monumental two-story portico (1965 square Tuscan columns, masonry foyer base, entrance with elliptical fanlights/sidelights, second-floor balcony with cast-iron railing on foyer roof), upper 4/4 and paired 6/6 windows, central first floor fanlights over French doors to concrete terrace with stucco piers/cast-iron railings, 1947 one-story side-gable brick-veneer end wings with gable returns/triangular vents/6/6 windows and rear flat-roof ell, shed dormer vent rear. Complex also includes 1955-59 motel/pool at rear - not modelled (matched main hotel only). Photos 1-2 viewed (front across square, gate posts, portico facade).
MATCH: score 23.0, dist 17.0 m (<=25 m assumptive rule, identity_held): two near-equidistant candidates; chose north 1000.8 m2 footprint on Main St side as main hotel, explicitly rejecting south 886.1 m2 candidate as rear motel court. 56.5 m frontage includes 1947 end wings. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 17deg. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="04000241"; NAME='New Perry Hotel'; GERS="bc9941ca-29e2-4e26-831a-008ebe0e0ea8"
ANG=17; EAVE=10.4; TOTAL=13.2
WALL=[0.84, 0.79, 0.68, 1]; ROOF=[0.38, 0.36, 0.34, 1]; ACCENT=[0.45, 0.3, 0.22, 1]; TEXTURE="stucco"
ANCHOR=(-83.73341725,32.4569445)
FOOTPRINTS=[
 {'gersId': 'bc9941ca-29e2-4e26-831a-008ebe0e0ea8', 'version': 2, 'outline': [[-83.733244, 32.457101], [-83.733819, 32.45695], [-83.733757, 32.456783], [-83.733356, 32.456888], [-83.73338, 32.456952], [-83.733299, 32.456973], [-83.733288, 32.456942], [-83.733195, 32.456967], [-83.733244, 32.457101]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000090000003fff3d78edee54c005fc1a49823a4040bd8bf7e3f6ee54c01ff46c567d3a4040828debdff5ee54c0342f87dd773a4040d314014eefee54c0a9f7544e7b3a404097e2aab2efee54c0c0eb33677d3a404021cced5eeeee54c0d7135d177e3a404027a3ca30eeee54c09c1551137d3a4040cea5b8aaecee54c0f52c08e57d3a40403fff3d78edee54c005fc1a49823a4040",-83.73341725,32.4569445)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-24,9,-7.7,11.7,0,10.4); s.roof_hip(-24,9,-7.7,11.7,10.4,13.2,7.5,over=0.55)
    s.walls(-35.9,-24,-7.7,11.7,0,4.2); s.roof_gable(-35.9,-24,-7.7,11.7,4.2,6.2,axis='v',over=0.4)
    s.walls(9,20.7,-3.8,11.7,0,4.2); s.roof_gable(9,20.7,-3.8,11.7,4.2,6.2,axis='v',over=0.4)
    # Openings/features
    F=((-24,11.7),(9,11.7))
    for t in (0.07,0.17,0.27,0.37,0.63,0.73,0.83,0.93):
        s.win(F,t,1.25,4.3,6.6); s.win(F,t,1.25,7.5,9.8); s.win(F,t,1.15,1.0,3.5,'arch')
    s.win(F,0.5,1.9,0.25,3.6,'arch')
    for seg in (((-35.9,11.7),(-24,11.7)),((9,11.7),(20.7,11.7))):
        for t in (0.25,0.55,0.85): s.win(seg,t,1.05,1.1,3.3)
    Bk=((20.7,-3.8),(-35.9,-7.7))
    for t in (0.15,0.35,0.55,0.75,0.9): s.win(Bk,t,1.15,4.3,6.6); s.win(Bk,t,1.15,7.5,9.8)
    # Materials/refinement
    # Stage 5 fix (j-ga10): monumental two-story portico at facade scale (identity still held)
    s.box(-14.5,-0.5,11.7,15.0,0,3.9,mat='wall')  # foyer base
    s.box(-14.8,-0.2,11.7,15.3,3.9,4.25,mat='trim')  # balcony deck
    s.rail(((-14.8,15.25),(-0.2,15.25)),4.25,5.15,n=17)
    for u in (-14,-11.3,-8.6,-5.9,-3.2,-1.0): s.box(u-0.38,u+0.38,14.45,15.2,4.25,10.1,mat='trim')
    s.box(-15.2,0.2,11.7,15.6,10.1,10.7,mat='trim')
    s.roof_gable(-15.2,0.2,11.7,15.6,10.7,12.6,axis='v',over=0.3,gable='trim')
    for t in (0.3,0.5,0.7): s.win(((-14.5,15.0),(-0.5,15.0)),t,1.7,0.4,3.6,'arch')  # fanlight French doors
    s.box(-20,5,11.7,13.8,0,0.5,mat='trim')  # terrace
    for u in (-19,-15,-11,-7,-3,1,4.5): s.box(u-0.3,u+0.3,13.3,13.85,0.5,1.5,mat='wall')  # terrace piers
    s.rail(((-20,13.8),(5,13.8)),0.5,1.45,n=21)
    s.band(-24,9,-7.7,11.7,9.95,10.4,mat='trim',off=0.12)
    s.dormer(-7.5,-5.6,'S',10.7,w=2.2,h=1.3,depth=1.8)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 10.4m/total 13.2m from nomination form, photo proportion and footprint scale; Overture ML height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
