#!/usr/bin/env python3
"""Mason, J., Farm (DE 82 S of Way Rd., Newark).
Evidence: Text Sec.7 + Photos 33 (barn left/house right from northwest),34 (dwelling, not modelled) viewed. Farm: dated 1827 stone house + stone barn, both contributing; modelled building is the barn: 'bi-level stone building with an incorporated stone straw shed and a frame front wall. The walls are uncoursed fieldstone finished with a pebbled stucco. The barn is situated on a very steep gradient, thus it has only a slight ramp with retaining walls which leads to the center bay entrance.' Tripartite upper level, centre double doors on rollers; 'two cupolas atop the gable roof' (1930s). Photo 33: pale stuccoed-stone gable end NW, long NE front wall with white centre double doors and slight ramp, dark gable roof, two white cupolas.
MATCH: Top candidate chosen: score 72.8, dist 18.0 m, polygon-overlap 1.00, name 'J. Mason Farm', class barn, 365.3 m2 near-square plan fitting barn+incorporated straw shed. House candidate f5a1ad14 (186.3 m2, class house) is the other contributing building, not modelled. Identity confident for barn.
Frame u at 33 deg from east, v 90 deg CCW; anchor = footprint ring vertex-mean, never the NRHP point. No procedural generator; explicit dimensions from evidence above. Uncertainties: Straw-shed/frame-front split within square footprint inferred (seam at u=5.5); SW/SE openings inferred; house excluded."""
import math, sys
from pathlib import Path
REF="86003091"; NAME="Mason, J., Farm"; GERS="dde10607-00b7-4bb1-a1e3-aa536d465af8"
ANG=33; EAVE=7.4; TOTAL=12.9
WALL=[0.78, 0.74, 0.66, 1]; ROOF=[0.32, 0.3, 0.28, 1]; ACCENT=[0.2, 0.18, 0.16, 1]; TEXTURE="stucco"
ANCHOR=(-75.65137516, 39.798209299999996)
FOOTPRINTS=[
 {'gersId': 'dde10607-00b7-4bb1-a1e3-aa536d465af8', 'version': 2, 'outline': [[-75.6514974, 39.7982337], [-75.651371, 39.7980836], [-75.6511918, 39.7981727], [-75.6513182, 39.7983228], [-75.6514974, 39.7982337]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000005000000759b2622b2e952c054089a852ce6434005a4fd0fb0e952c0aabc789a27e64340191b5f20ade952c0af87e5852ae6434089128832afe952c059d306712fe64340759b2622b2e952c054089a852ce64340",-75.65137516,39.798209299999996)
T,_th=uv_transform(ANG)

def massing(s):
    # Stage-5: narrower main barn (u -7.3..5.5) + incorporated straw-shed
    # strip (u 5.5..11.0) under its own shed roof, not one square block.
    s.walls(-7.3,5.5,-11.9,8.0,0,7.4)  # main barn, ridge NW-SE (v)
    s.roof_gable(-7.3,5.5,-11.9,8.0,7.4,11.5,axis="v",over=0.4)  # steeper pitch
    s.walls(5.5,11.0,-11.9,8.0,0,6.3)  # straw-shed strip, lower eave
    s.roof_shed_u(5.5,11.0,-11.9,8.0,7.6,6.3,over=0.25)  # shed roof falling NE
    s.box(10.82,11.02,-6.5,2.5,3.3,6.3,mat='trim')  # frame NE front wall panel
    s.box(11.0,13.0,-4.6,0.6,0,1.6,mat='trim'); s.box(11.0,12.2,-4.6,0.6,1.6,3.2,mat='trim')  # slight ramp, retaining walls
    for v in (-6.2,3.0):  # two white cupolas astride the ridge (u=-0.9)
        s.box(-1.8,0.0,v-0.9,v+0.9,11.35,12.3,mat='trim')
        s.pyramid(-0.9,v,1.1,1.1,12.3,12.9,mat='roof')
def openings(s):
    s.win(((11.02,-3.8),(11.02,-0.2)),0.5,3.4,3.3,6.0,"door")  # centre-bay double doors, NE front
    for v in (-8.5,4.8): s.win(((11.0,v-0.5),(11.0,v+0.5)),0.5,0.9,1.0,2.8)
    s.win(((-1.5,8.0),(-0.3,8.0)),0.5,1.0,5.8,7.0)  # small NW gable loft window; gable otherwise blank (Photo 33)
    for u in (-4.5,7.5): s.win(((u+0.6,-11.9),(u-0.6,-11.9)),0.5,1.05,0.15,2.6,"door")  # SE gable, inferred
    s.win(((-0.3,-11.9),(-1.5,-11.9)),0.5,1.0,5.8,7.0)  # SE gable loft window, centred on main barn
    for v in (-8.0,-2.0,4.0):  # SW stable doors
        s.win(((-7.3,v+0.55),(-7.3,v-0.55)),0.5,1.0,0.15,2.5,"door")
def refine(s):
    s.band(-7.3,5.5,-11.9,8.0,3.15,3.42,mat='accent',off=0.08)  # stable/upper sill line, main barn
    s.band(5.5,11.0,-11.9,8.0,6.05,6.3,mat='accent',off=0.07)  # straw-shed eave line
    for v in (-6.2,3.0):  # cupola louvers
        s.win(((0.02,v-0.5),(0.02,v+0.5)),0.5,0.8,11.6,12.15,"arch")
        s.win(((-1.82,v+0.5),(-1.82,v-0.5)),0.5,0.8,11.6,12.15,"arch")

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.4/ridge 11.2 m, cupolas to 12.9 m total from Photo 33 proportions; Overture height 6.68 m below ridge, not used as total.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
