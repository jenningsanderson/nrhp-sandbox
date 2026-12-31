#!/usr/bin/env python3
"""Greene, Richard Wickes, House (83000171), Warwick, Kent County, RI.
Evidence: 1849, very large 2.5-story gable-roofed clapboard Federal/Greek Revival transitional, square plan with rear ell (now 2-car garage, ell chimney gone, was Five Chimneys), fieldstone foundation, Greek Revival doorway paneled pilasters/entablature centre of five-bay east facade, center-hall plan, four brick end chimneys (NW replaced outside wall). Photo ph-1 facing NW: east facade 5 bays, south gable side receding, end chimneys, dark roof.
Match: Chosen ae1f72d7 score 90.0 point-in-footprint dist 0.0m area 273.2m2; outline = square main block east + west ell/garage south half, converging with square-plan + rear ell text. Margin over 331b284b (2.3, 37.7m). Identity confident; footprint merged main+ell.
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 0 deg.
No procedural generator; explicit dimensions from evidence above. Final model only (stage-5 judge fix folded in; earlier stages in rounds/)."""
import sys
from pathlib import Path
REF="83000171"; NAME="Greene, Richard Wickes, House"; GERS="ae1f72d7-be1d-4ccc-9813-138988854cab"
ANG=0; EAVE=6.8; TOTAL=10.2
WALL=[0.94, 0.93, 0.89]; ROOF=[0.32, 0.31, 0.3]; ACCENT=[0.48, 0.3, 0.24]; TEXTURE="clapboard"
ANCHOR=(-71.37988283, 41.68112183)
FOOTPRINTS=[
 {'gersId': 'ae1f72d7-be1d-4ccc-9813-138988854cab', 'version': 4, 'outline': [[-71.379999, 41.681118], [-71.38, 41.681066], [-71.379713, 41.681063], [-71.379711, 41.681182], [-71.379936, 41.681184], [-71.379938, 41.681118], [-71.379999, 41.681118]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000d06053e751d851c0c45be7df2ed74440b81e85eb51d851c07235b22b2dd744406d37c1374dd851c001c287122dd744409dbb5d2f4dd851c0db4fc6f830d74440ada415df50d851c07c478d0931d744407d2079e750d851c0c45be7df2ed74440d06053e751d851c0c45be7df2ed74440",-71.37988283,41.68112183)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    win=lambda *a,**k: s.win(*a,mat="roof",**k)  # dark sash; accent = brick/stone/teal
    # stage-1 massing: main block u 0..14.3 v -6.6..6.8 (east facade u=14.3), west ell/garage
    s.walls(0,14.3,-6.6,6.8,0,6.8); s.roof_gable(0,14.3,-6.6,6.8,6.8,10.2,axis="v")
    s.walls(-9.7,0,-6.4,0.6,0,5.0); s.roof_gable(-9.7,0,-6.4,0.6,5.0,7.6,axis="u")
    # NW footprint notch left open (no invented hip block); west ell/garage is south half only
    for v in (-5.2,-2.6,2.6,5.2):
        win(((14.3,-6.6),(14.3,6.8)),(v+6.6)/13.4,1.0,1.1,3.4); win(((14.3,-6.6),(14.3,6.8)),(v+6.6)/13.4,1.0,4.2,6.4)
    win(((14.3,-6.6),(14.3,6.8)),0.5,1.0,4.2,6.4); win(((14.3,-6.6),(14.3,6.8)),0.5,1.3,0.15,3.1,"door")
    for u in (2.5,6.0,9.5,12.5):
        win(((0,-6.6),(14.3,-6.6)),u/14.3,0.95,1.1,3.3); win(((0,-6.6),(14.3,-6.6)),u/14.3,0.95,4.2,6.3)
        win(((14.3,6.8),(0,6.8)),u/14.3,0.95,1.1,3.3); win(((14.3,6.8),(0,6.8)),u/14.3,0.95,4.2,6.3)
    for u in (-7.5,-4.5):
        win(((-9.7,-6.4),(0,-6.4)),(u+9.7)/9.7,0.9,1.0,2.9); win(((-9.7,-6.4),(0,-6.4)),(u+9.7)/9.7,0.9,3.4,4.8)
    win(((-9.7,0.6),(-9.7,-6.4)),0.5,2.6,0.15,2.8,"door")  # garage doors west ell
    for (u,v) in [(2.4,-5.9),(12.9,-5.9),(12.9,6.1)]:
        s.chimney(u,v,5.2,10.9,w=0.7,mat="accent")  # slim brick end chimneys inside gable ends
    s.chimney(-0.3,5.6,0,10.6,w=0.75,mat="accent")  # NW replacement stack outside west wall
    s.steps(((14.3,-6.6),(14.3,6.8)),0.5,w=2.0,top=0.45,n=3)
    s.band(0,14.3,-6.6,6.8,6.5,6.82,mat="trim",off=0.1); s.band(0,14.3,-6.6,6.8,0,0.6,mat="roof",off=0.07)  # fieldstone foundation
    for v in (-0.85,0.95): s.box(14.28,14.52,v-0.15,v+0.15,0.15,3.45,mat="trim")
    s.box(14.25,14.6,-1.15,1.25,3.45,3.85,mat="trim")  # Greek Revival entablature
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.8m/ridge 10.2m from very large 2.5 stories + photo; no Overture height.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
