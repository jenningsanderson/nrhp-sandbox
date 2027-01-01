#!/usr/bin/env python3
"""Boehmler, H. E., House, 105 2nd St. SE., Hampton (91001829).
Evidence: 1915 Prairie School two-story rough brown brick house, solid rectangular main block, low hipped clay-tile roof with wide overhanging enclosed soffits, symmetrical facade around central one-story projecting entrance portal with gabled roof repeated over dormer above, banded window groupings (wide fixed centre flanked by narrow double-hung), limestone belt courses at basement/first floor and as continuous second-floor sill under eaves, white-painted wood fascia/soffits, small two-story south wing sun parlor/sleeping porch with banded casements, arbor/screen wall of brick piers+low wall+wood fence connecting to matching gabled garage, small later west garage not in front view. Photos viewed.
Match/footprint: Index GERS retained (point-in-footprint) but footprintProblem too-big: 15.8x32.4 m / 411.3 m2 polygon merges house, south wing, screen/arbor and garage (2 contributing buildings); main house + south wing + garage mass modelled within outline. Anchor unverified. footprint_problem too-big (INDEX_SCHEMA vocab).
Sculpt origin = footprint ring vertex-mean anchor, unverified. Stage-5 fix per JUDGE.md; held awaiting independent re-judge. No arguments; writes candidate.gltf beside itself.
No generator, no photo textures."""
FOOTPRINTS=[
 {'gersId': '952f5429-f2c3-470b-b7db-d02dce74c3d2', 'version': 1, 'outline': [[-93.2053025, 42.7407298], [-93.2053023, 42.7407165], [-93.2053466, 42.7407161], [-93.2053448, 42.7406257], [-93.2053383, 42.7406258], [-93.2053363, 42.7405219], [-93.2053433, 42.7405218], [-93.2053427, 42.7404902], [-93.205329, 42.7404903], [-93.2053281, 42.740438], [-93.205202, 42.7404391], [-93.205203, 42.7404938], [-93.2052328, 42.7404936], [-93.205234, 42.740558], [-93.2051653, 42.7405587], [-93.205166, 42.7405953], [-93.2051529, 42.7405955], [-93.2051556, 42.7407314], [-93.2053025, 42.7407298]]},
]
import math, sys
from pathlib import Path
REF="91001829"; NAME='Boehmler, H. E., House'; GERS="952f5429-f2c3-470b-b7db-d02dce74c3d2"
ANG=0; EAVE=7.4; TOTAL=9.4
WALL=[0.45,0.3,0.2,1]; ROOF=[0.5,0.28,0.18,1]; ACCENT=[0.18,0.22,0.26,1]; TEXTURE="brick"
ANCHOR=(-93.20526808333334, 42.74057452777778)
WKB="010300000001000000130000005fd218ad234d57c01816ed3bd05e4540ca1242ac234d57c0c58d5bcccf5e454011d61066244d57c0728f00c9cf5e4540d619845e244d57c0df09acd2cc5e454070c74043244d57c073c982d3cc5e4540a04bdd3a244d57c0633cef6bc95e4540f97c3958244d57c0cf7c186bc95e45403b3eb555244d57c017010462c85e4540e8fa3e1c244d57c0abc0da62c85e4540ca9c7818244d57c09a5b21acc65e4540b9c49107224d57c000975bb5c65e4540a182c30b224d57c005f23680c85e45404204c188224d57c0db72897ec85e4540bf81c98d224d57c04565c39aca5e45408a71a36d214d57c057a2a2a0ca5e454013109370214d57c02189a8d3cb5e45407e0ba139214d57c04a0856d5cb5e4540d725f444214d57c0660f5949d05e45405fd218ad234d57c01816ed3bd05e4540"
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, P
from manual_lib import Builder
install_panelization(Builder,[True,1.6])
PTS=[[-7, -16], [10, -16], [10, 18], [-7, 18]]  # modelled-plan pts (outward-normal reference; FOOTPRINTS/WKB = matched polygon)
T,_th=uv_transform(ANG)

def massing(s):
    s.walls(-6.2,8.6,1.8,17.0,0,7.4)                       # two-story main block (north)
    s.roof_hip(-6.2,8.6,1.8,17.0,7.4,8.7,inset=5.0,over=1.05)  # stage-5: lower Prairie hip, wider soffits
    s.walls(-5.6,3.0,-4.6,1.8,0,7.0)                       # south sun-parlor/sleeping-porch wing
    s.roof_hip(-5.6,3.0,-4.6,1.8,7.0,8.0,inset=3.0,over=0.85)
    s.walls(8.6,10.4,6.9,11.9,0,3.4)                       # central entrance portal (east, stage-5 wider)
    s.roof_gable(8.6,10.4,6.9,11.9,3.4,5.5,axis="u",over=0.35)
    s.dormer(9.4,9.4,"E",7.0,w=3.0,h=1.9,depth=2.2)        # gabled dormer above portal
    s.walls(-6.0,5.2,-15.0,-9.2,0,3.6)                     # matching garage (south)
    s.roof_gable(-6.0,5.2,-15.0,-9.2,3.6,5.6,axis="u",over=0.4)
    for y in (-8.6,-6.8,-5.0):                             # arbor/screen brick piers
        s.box(4.6,5.25,y-0.32,y+0.32,0,2.8,"wall"); s.box(4.5,5.35,y-0.42,y+0.42,2.8,3.0,"trim")
    s.box(4.75,5.1,-9.2,-4.6,0,1.0,"wall")                 # low screen wall
    s.box(4.68,5.17,-9.2,-4.6,1.0,1.16,"trim")             # screen-wall coping
    for z in (1.7,2.35): s.box(4.82,4.98,-9.2,-4.6,z,z+0.14,"trim")  # wood fence rails between piers
def openings(s):
    E=((8.6,17.0),(8.6,1.8)); W=((-6.2,1.8),(-6.2,17.0))
    N=((-6.2,17.0),(8.6,17.0)); S=((3.0,-4.6),(-5.6,-4.6))
    for y in (4.6,14.2):                                   # east banded groups flanking portal
        for dy,w in ((-1.7,0.85),(0,1.95),(1.7,0.85)):     # stage-5: legible banded groups
            s.win(E,(17.0-(y+dy))/15.2,w,1.35,3.55)
            s.win(E,(17.0-(y+dy))/15.2,w,4.75,6.95)
    s.win(((10.4,11.6),(10.4,7.2)),0.5,1.5,0.25,3.05,kind="door")
    for x in (-3.6,1.2,6.0):                               # north banded windows
        s.win(N,(x+6.2)/14.8,1.7,1.35,3.55); s.win(N,(x+6.2)/14.8,1.7,4.75,6.95)
    for y in (5.0,9.4,13.8):
        s.win(W,(y-1.8)/15.2,1.5,1.35,3.55); s.win(W,(y-1.8)/15.2,1.5,4.75,6.95)
    for x in (-4.2,-1.3,1.6):                              # sun-parlor casement bands south
        s.win(S,(3.0-x)/8.6,1.9,1.15,3.45); s.win(S,(3.0-x)/8.6,1.9,4.55,6.65)
    s.win(((5.2,-9.2),(5.2,-15.0)),0.5,3.4,0,2.9,kind="door")  # garage door east
    s.steps(((10.4,11.2),(10.4,7.6)),0.5,w=2.6,top=0.25,n=2)
def refinement(s):
    s.band(-6.2,8.6,1.8,17.0,0.9,1.25,off=0.14)            # limestone belt, basement/first (stage-5 bolder)
    s.band(-6.2,8.6,1.8,17.0,4.45,4.8,off=0.14)            # continuous second-floor sill course
    s.band(-6.2,8.6,1.8,17.0,7.0,7.4,off=0.16)             # white fascia/soffit line
    s.band(-5.6,3.0,-4.6,1.8,0.9,1.25,off=0.14)
    s.band(-5.6,3.0,-4.6,1.8,4.3,4.6,off=0.14)
    s.chimney(-4.4,14.8,7.9,9.4,w=0.85); s.chimney(1.8,-3.4,7.3,8.9,w=0.8)

def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.6)
    massing(s); openings(s); refinement(s)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Held stage-5 awaiting re-judge; footprint_problem too-big; anchor unverified.")
if __name__=="__main__":
    print(write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=3,wall_color_from_stage=3,extras={"held":True,"stage":5,"status":"held-stage5-awaiting-rejudge","footprintProblem":"too-big"}))
