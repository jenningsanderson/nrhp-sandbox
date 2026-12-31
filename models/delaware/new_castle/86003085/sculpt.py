#!/usr/bin/env python3
"""Dixon, S. P., Farm (Wooddale and Brackenville Rds., Newark).
Evidence: Text Sec.7 + Photos 19-20 (dwelling, not modelled),21 (barn from northwest) viewed. Farm: house+springhouse+barn, all contributing; modelled building is the barn: 'circa 1830 ... tri-level, or double decker, building with frame upper level walls and stone lower and middle level walls. The upper level is sided with board and batten. The barn plan includes a small, incorporated straw shed on the northeast elevation. The upper level is entered via a steep, artificial ramp extending from the road to the center bay double doors... Flanking the barn doors and the ramp are ... braced frame corn cribs.' 'three doorways, with half round arches composed of fieldstone voussoirs, are on the northwest gable end'; wagon entrance on southeast wall beneath straw shed; modern shed shop NE long wall and two-level shed addition SE gable (not separately footprinted). Photo 21: pale vertical-board upper walls, stone base, dark gable roof, elevated slatted corn crib on SW front.
MATCH: REASSIGNED from top candidate: top 981a3335 (score 90.0, point-in-footprint, 49.4 m2, class garage) rejected by size/class as a garage/outbuilding, not a principal contributing building. Chosen second candidate, Overture name 'S.P. Dixon Farm', class barn, 253.2 m2 square plan fitting tri-level barn+incorporated straw shed. House (~125-129 m2 candidates) and springhouse (61.0 m2 named candidate east) are other contributing buildings, not modelled (complex rule). Identity confident for barn.
Frame u at 17 deg from east, v 90 deg CCW; anchor = footprint ring vertex-mean, never the NRHP point. No procedural generator; explicit dimensions from evidence above. Uncertainties: Straw-shed strip width, corn-crib size/position and ramp are inferred from text+Photo 21 and project beyond footprint as documented; NE shop/SE addition not separately modelled; house/springhouse excluded."""
import math, sys
from pathlib import Path
REF="86003085"; NAME="Dixon, S. P., Farm"; GERS="0c943e2e-b72e-4061-8ac0-25bb477dda15"
ANG=17; EAVE=7.6; TOTAL=10.8
WALL=[0.72, 0.7, 0.65, 1]; ROOF=[0.28, 0.26, 0.24, 1]; ACCENT=[0.42, 0.38, 0.33, 1]; TEXTURE="board"
ANCHOR=(-75.65741166000001, 39.79556936)
FOOTPRINTS=[
 {'gersId': '0c943e2e-b72e-4061-8ac0-25bb477dda15', 'version': 2, 'outline': [[-75.6573628, 39.7956407], [-75.6575398, 39.7955987], [-75.657485, 39.7954623], [-75.6573079, 39.7955044], [-75.6573628, 39.7956407]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000005000000d9e66b3b12ea52c0ebeef08dd7e543406034d02115ea52c0bc9e9e2dd6e543401327f73b14ea52c0b8d969b5d1e54340c279275511ea52c07ce99216d3e54340d9e66b3b12ea52c0ebeef08dd7e54340",-75.65741166000001,39.79556936)
T,_th=uv_transform(ANG)

def massing(s):
    s.box(-9.5,2.5,-9.5,6.3,0,3.6,mat='accent')  # dark fieldstone lower+middle levels, main barn
    s.walls(-9.5,2.5,-9.5,6.3,3.6,7.6)  # board-and-batten upper level
    s.roof_gable(-9.5,2.5,-9.5,6.3,7.6,10.8,axis="v",over=0.25)  # ridge NW-SE
    s.box(2.5,6.4,-9.5,6.3,0,3.6,mat='accent')  # incorporated NE straw shed, dark fieldstone base
    s.walls(2.5,6.4,-9.5,6.3,3.6,5.9)
    s.roof_shed_u(2.5,6.4,-9.5,6.3,7.0,5.9,over=0.2)  # shed roof falling NE
    for v0,v1 in ((-8.2,-4.2),(0.8,4.8)):  # corn cribs flanking SW ramp/doors
        s.box(-11.6,-9.5,v0,v1,3.4,6.1,mat='wall')
        s.roof_shed_u(-11.6,-9.5,v0,v1,6.1,6.7,over=0.25)
        for vv in (v0+0.4,v1-0.4): s.column(-11.3,vv,0,3.4,0.14,mat='accent')
    s.box(-13.2,-9.5,-3.6,0.4,0,1.7,mat='accent'); s.box(-11.8,-9.5,-3.6,0.4,1.7,3.4,mat='accent')  # stepped earthen/stone ramp
def openings(s):
    s.win(((-9.5,0.4),(-9.5,-3.6)),0.5,3.4,3.6,6.9,"door")  # centre-bay double doors, SW front
    for u in (-7.4,-3.6,0.2):  # three half-round-arch NW gable doorways
        s.win(((u-0.65,6.3),(u+0.65,6.3)),0.5,1.15,0.15,2.7,"arch")
    s.win(((3.8,-9.5),(5.6,-9.5)),0.5,1.7,0.15,2.8,"door")  # SE wagon entrance under straw shed
    s.win(((-4.2,-9.5),(-2.8,-9.5)),0.5,1.1,4.6,6.4)  # SE gable loft window, inferred
    s.win(((-4.2,6.3),(-2.8,6.3)),0.5,1.1,5.2,7.0)  # NW gable loft window, Photo 21
    for v in (-6.5,3.2):  # SW stable doors below cribs
        s.win(((-9.5,v+0.55),(-9.5,v-0.55)),0.5,1.0,0.15,2.4,"door")
    for v in (-6.0,-1.6,2.8):  # NE straw-shed openings
        s.win(((6.4,v-0.5),(6.4,v+0.5)),0.5,0.9,0.4,2.5,"door")
def refine(s):
    s.band(-9.5,2.5,-9.5,6.3,3.45,3.75,mat='accent',off=0.09)  # sill plate over stone
    for v in range(-9,7,2):  # battens, SW front
        s.box(-9.62,-9.48,v-0.07,v+0.07,3.6,7.6,mat='accent')
    for v0,v1 in ((-8.2,-4.2),(0.8,4.8)):  # corn-crib slats
        vv=v0+0.35
        while vv<v1:
            s.box(-11.72,-11.58,vv-0.06,vv+0.06,3.4,6.1,mat='accent'); vv+=0.55
    s.band(2.5,6.4,-9.5,6.3,5.75,5.95,mat='accent',off=0.07)

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.6/ridge 10.8 m from Photo 21 proportions over 3.6 m stone levels; Overture height 5.29 m is below eave, not used as total.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
