#!/usr/bin/env python3
"""Biddle House (S of St. Georges on U.S. 13, St. Georges).
Evidence: Nomination Sec.7: 'grown from a one-room-plan plank house to the extended rambling two-story structure'; earliest plank section with 'western gable interior end chimney', south doorway and six-over-six sash, north bowed window; 'federal two-story, three-bay, nogged braced frame side hall plan house' added against west gable, west gable interior end chimney; later Victorian wings. Photos 1-2 viewed: weatherboard/shingle walls, standing-seam metal gable roof, long south porch, one-story east wing, three brick chimneys.
MATCH: Top candidate accepted: exact Overture name 'Biddle House', score 59.6, dist 5.4 m, area 275.7 m2, name-sim 1.00. Footprint is the whole rambling house including porches/wings; phase split inferred.
Form: Long two-story weatherboard main range under metal gable roof (plank + federal sections), lower east wing, long south shed porch on posts, north entry porch, brick end/ridge chimneys, six-over-six sash.
Uncertainties: Phase boundaries within footprint inferred from text/photos; bow window modelled as shallow north projection; deteriorated 1978 condition not modelled.
Frame u at 10 deg from east, v 90 deg CCW; anchor = footprint ring vertex-mean, never the NRHP point. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="78000908"; NAME="Biddle House"; GERS="a3013b19-3761-43fb-a341-d699bd8a0d77"
ANG=10; EAVE=5.8; TOTAL=8.6
WALL=[0.72, 0.68, 0.6, 1]; ROOF=[0.42, 0.44, 0.46, 1]; ACCENT=[0.16, 0.2, 0.26, 1]; TEXTURE="wood"
ANCHOR=(-75.64765475833333, 39.52385029166667)
FOOTPRINTS=[
 {'gersId': 'a3013b19-3761-43fb-a341-d699bd8a0d77', 'version': 2, 'outline': [[-75.6475313, 39.5238986], [-75.6475684, 39.5238975], [-75.6475773, 39.5239303], [-75.64766, 39.5239193], [-75.647652, 39.5238986], [-75.6478133, 39.5238744], [-75.6477914, 39.5237952], [-75.6477673, 39.5238014], [-75.6477593, 39.5237828], [-75.6476121, 39.5238103], [-75.6476064, 39.523789], [-75.6475183, 39.5238061], [-75.6475313, 39.5238986]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000d000000ba281f2771e952c0c9b5fc1b0fc3434013fbbac271e952c0637ac2120fc3434072480fe871e952c016f1e72510c343405abbed4273e952c0229fa1c90fc3434018cc5f2173e952c0c9b5fc1b0fc343407c5aeac575e952c0169bfb500ec3434053680f6a75e952c0a1e69ab80bc34340c43afa0475e952c0ad4c9dec0bc34340834b6ce374e952c0891a96500bc343409c7f057a72e952c06be745370cc343408a2b1d6272e952c0958098840bc34340f08398f070e952c000790a140cc34340ba281f2771e952c0c9b5fc1b0fc34340",-75.64765475833333,39.52385029166667)
T,_th=uv_transform(ANG)

def massing(s):
    s.walls(-13,5,-3.2,4.6,0,5.8)  # plank + federal main range, 2 stories
    s.roof_gable(-13,5,-3.2,4.6,5.8,8.6,axis="u",over=0.4)
    s.walls(5,11.4,-4.6,3.4,0,4.2)  # phase-3 east wing, lower than main range
    s.roof_gable(5,11.4,-4.6,3.4,4.2,6.2,axis="u",over=0.35)
    # Late two-story north wing on the facade (Sec.7 phase 4; footprint
    # north bump u~1-8, v to 7.6), gable end to the north (Photo 1).
    # It runs back into the main range so the junction is closed.
    s.walls(1.0,8.0,2.0,7.4,0,5.8)
    s.roof_gable(1.0,8.0,2.0,7.4,5.8,8.4,axis="v",over=0.35)
    # Early-1900s one-story shed-roofed wing against the south wall of
    # the phase-3 east wing only (Sec.7; footprint south bump u~3-11) --
    # not a full-length south porch.
    s.walls(3.0,11.0,-6.9,-4.4,0,2.7)
    s.roof_shed_v(3.0,11.0,-6.9,-4.4,2.7,3.4,over=0.2)

def openings(s):
    for z in (0.9,3.6):
        for u in (-11,-8,-5,-2,1,4): s.win(((-13,4.6),(5,4.6)),(u+13)/18,1.0,z,z+1.6)
        for u in (-11,-8,-5,-2,1,4): s.win(((5,-3.2),(-13,-3.2)),(5-u)/18,1.0,z,z+1.6)
    s.win(((-13,4.6),(5,4.6)),0.28,1.1,0.15,2.5,"door")
    s.win(((5,-3.2),(-13,-3.2)),0.62,1.1,0.15,2.5,"door")
    for u in (6.5,9.0):
        s.win(((5,3.4),(11.4,3.4)),(u-5)/6.4,1.0,0.9,2.6)
    # two-story north wing: paired sash each floor on the north gable
    # end, single sash on its east/west sides, small attic window
    for z in (0.9,3.6):
        for u in (2.8,6.2): s.win(((1.0,7.4),(8.0,7.4)),(u-1.0)/7.0,1.1,z,z+1.6)
        s.win(((8.0,2.0),(8.0,7.4)),0.72,1.0,z,z+1.6)
        s.win(((1.0,7.4),(1.0,2.0)),0.28,1.0,z,z+1.6)
    s.win(((1.0,7.4),(8.0,7.4)),0.5,0.7,6.2,7.3)
    # bowed north window (late-19c, Sec.7) as a shallow bay on the
    # north wing's east side, clear of the facade porch
    s.walls(8.0,8.55,4.6,6.6,0,2.8)
    s.box(8.0,8.55,4.6,6.6,2.8,3.0,mat='roof')
    s.win(((8.55,4.6),(8.55,6.6)),0.5,1.3,0.9,2.5)
    # one-story south shed wing windows
    for u in (4.5,7.0,9.5): s.win(((11.0,-6.9),(3.0,-6.9)),(11.0-u)/8.0,1.0,0.9,2.3)

def refine(s):
    # Square-columned facade porch (Sec.7 phase 4): along the north
    # facade west of the north wing, wrapping the west gable end of
    # the federal section. Square posts, not round columns.
    s.roof_shed_v(-13.0,1.0,4.6,6.8,3.7,3.0,over=0.15)  # high at wall, low at columns
    s.roof_shed_u(-15.0,-13.0,-3.2,6.8,3.0,3.7,over=0.15)
    for u in (-12.6,-9.5,-6.4,-3.3,-0.2):
        s.box(u-0.09,u+0.09,6.45,6.63,0,3.05,mat='trim')
    for v in (-2.8,0.2,3.2,6.45):
        s.box(-14.85,-14.67,v-0.09,v+0.09,0,3.05,mat='trim')
    s.chimney(-12.2,0.7,5.8,9.6,w=0.9)  # west gable chimney
    s.chimney(-4.5,0.7,7.6,9.8,w=0.85)
    s.chimney(10.8,-0.6,4.2,7.2,w=0.85)  # east wing chimney
    s.band(-13,5,-3.2,4.6,5.45,5.8,mat='trim',off=0.1)

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Two-story rambling frame house eave 5.8 m, metal gable ridge 8.6 m (Photos 1-2; Overture height 4.2 m below ridge).',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
