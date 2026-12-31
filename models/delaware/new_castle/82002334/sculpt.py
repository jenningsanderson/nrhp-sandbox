#!/usr/bin/env python3
"""Aetna Hose, Hook and Ladder Company Fire Station No. 2 (31 Academy St., Newark).
Evidence: NPS Text + Photos viewed in cache-NC17. two story, rectangular building with secondary wings added to the north, south and east rear... random coursed ashlar... stone water table... white wood trim... gable roof... pedimented cross gable and frame cupola at rear... shed dormers... wide eaves, boxed cornice, semi-circular fanlight at each gable end... side wings flat roof with full entablature... central pedimented pavillion with palladian window at second story of main west facade... single story stone porch with stone pillars, entablature, balustrade. 1941 side additions, 1956 rear engine bays. Photos 70-71.
MATCH: Top candidate point-in-footprint; Overture name says 'Station No. 9' (renumbered) but 31 Academy St. address/point/name stem converge on historic No. 2. Candidate 639a1989 'Station No. 1' 34.7 m north rejected. 789 m2 footprint includes 1941 wings + 1956 rear bays, subdivided.
Frame u at 0 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above. Stage-5 fix (NF13): central block reoriented - long 17 m west facade, ridge N-S, central pedimented pavilion, fanlights in N/S gable ends, spaced engine doors, rear addition shrunk/lowered subordinate. Uncertainties: wing/rear splits inferred; cupola/dormer positions approximate; anchor unverified."""
import math, sys
from pathlib import Path
REF="82002334"; NAME='Aetna Hose, Hook and Ladder Company Fire Station No. 2'; GERS="e6f34764-5f98-4441-8220-831e31c87ab4"
ANG=0; EAVE=7.2; TOTAL=11.4
WALL=[0.48, 0.42, 0.36, 1]; ROOF=[0.28, 0.28, 0.3, 1]; ACCENT=[0.9, 0.88, 0.82, 1]; TEXTURE="stone"
ANCHOR=(-75.74915864166667, 39.68218868333333)
FOOTPRINTS=[
 {'gersId': 'e6f34764-5f98-4441-8220-831e31c87ab4', 'version': 2, 'outline': [[-75.749306, 39.6821187], [-75.7493082, 39.6820758], [-75.7491097, 39.6820882], [-75.7491124, 39.682113], [-75.7488844, 39.6821171], [-75.7488614, 39.6822946], [-75.7490319, 39.6822982], [-75.749034, 39.6822727], [-75.7492904, 39.6822832], [-75.749298, 39.6822343], [-75.7493323, 39.6822327], [-75.749335, 39.6821357], [-75.749306, 39.6821187]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000d000000952c27a1f4ef52c0b93e62aa4fd74340fa6761aaf4ef52c04f3283424ed7434073a7cf69f1ef52c067fe87aa4ed74340ccc12275f1ef52c09696917a4fd74340039fd5b8edef52c06c45f69c4fd74340278f5d58edef52c0639ef06d55d743404a8a7e23f0ef52c0518f238c55d74340e4654d2cf0ef52c010ba3ab654d743403ccdb85ff4ef52c01c4e4f0e55d74340533d997ff4ef52c0cf5a1b7453d743408995760ff5ef52c08261af6653d74340e2afc91af5ef52c09077fd3850d74340952c27a1f4ef52c0b93e62aa4fd74340",-75.74915864166667,39.68218868333333)
T,_th=uv_transform(ANG)

def massing(s):
    # Stage 5: central block ridge N-S, long west facade x=-14.5 (17 m, y -8.5..8.5).
    s.walls(-14.5,-2.5,-8.5,8.5,0,7.2)  # central 1922 block, 12.0 deep E-W
    s.roof_gable(-14.5,-2.5,-8.5,8.5,7.2,10.7,axis="v",over=0.45)  # ridge N-S, gables N/S
    s.walls(-15.2,-14.5,-3.4,3.4,3.9,7.2)  # central pedimented pavilion, upper projection
    s.roof_gable(-15.2,-8.0,-3.4,3.4,7.2,9.7,axis="u",over=0.35)  # cross gable, pediment west
    s.walls(-11.0,8.0,7.0,11.8,0,6.2)  # north 1941 wing, flat roof, set back from west facade
    s.box(-11.2,8.2,6.85,11.95,6.2,6.5,mat="roof")
    s.walls(-11.0,6.0,-11.8,-7.0,0,6.2)  # south 1941 wing, flat roof, set back
    s.box(-11.2,6.2,-11.95,-6.85,6.2,6.5,mat="roof")
    s.walls(-2.5,1.0,-5.0,5.0,0,4.4)  # low rear connector
    s.box(-2.6,1.1,-5.15,5.15,4.4,4.65,mat="roof")
    s.walls(1.0,18.5,-6.5,6.5,0,5.0)  # 1956 rear engine bays, subordinate: lower/narrower
    s.box(0.85,18.65,-6.65,6.65,5.0,5.3,mat="roof")
def openings(s):
    west=((-14.5,-8.5),(-14.5,8.5))
    for t in (0.065,0.212,0.788,0.935):  # engine doors spaced along long west facade
        s.win(west,t,2.2,0.1,3.7,"door"); s.win(west,t,0.95,4.7,6.6)
    s.win(west,0.5,1.2,0.1,2.9,"door")  # centre door behind porch
    pav=((-15.2,-3.4),(-15.2,3.4))
    s.win(pav,0.5,1.8,4.5,6.9,"arch")  # Palladian window, pavilion second story
    s.win(pav,0.5,0.9,7.7,8.8,"disc")  # pavilion pediment fanlight
    for seg in (((-11.0,7.0),(-11.0,11.8)),((-11.0,-11.8),(-11.0,-7.0))):  # wing west engine doors
        s.win(seg,0.5,2.4,0.1,3.6,"door"); s.win(seg,0.5,0.9,4.5,6.0)
    for t in (0.15,0.35,0.55,0.75,0.92):  # north wing north face
        s.win(((8.0,11.8),(-11.0,11.8)),t,0.95,4.4,6.0); s.win(((8.0,11.8),(-11.0,11.8)),t,0.95,1.1,3.2)
    for t in (0.15,0.4,0.65,0.9):  # south wing south face
        s.win(((-11.0,-11.8),(6.0,-11.8)),t,0.95,4.4,6.0); s.win(((-11.0,-11.8),(6.0,-11.8)),t,0.95,1.1,3.2)
    for t in (0.2,0.5,0.8):  # rear addition: three engine bays east
        s.win(((18.5,6.5),(18.5,-6.5)),t,2.8,0.1,3.9,"door")
    for t in (0.2,0.45,0.7,0.9):
        s.win(((18.5,-6.5),(1.0,-6.5)),t,1.1,1.2,3.4)
        s.win(((1.0,6.5),(18.5,6.5)),t,1.1,1.2,3.4)
    # gable-end windows, exposed west portion of N/S ends
    s.win(((-14.5,8.5),(-2.5,8.5)),0.15,0.95,4.6,6.5); s.win(((-14.5,8.5),(-2.5,8.5)),0.15,0.95,1.1,3.2)
    s.win(((-2.5,-8.5),(-14.5,-8.5)),0.85,0.95,4.6,6.5); s.win(((-2.5,-8.5),(-14.5,-8.5)),0.85,0.95,1.1,3.2)
def refine(s):
    # Single-story stone porch + balustrade, west centre below pavilion
    s.box(-15.9,-14.4,-3.7,3.7,3.85,4.15,mat="trim")
    for v in (-3.3,-1.1,1.1,3.3): s.column(-15.65,v,0,3.85,0.22,mat="wall")
    s.rail(((-15.85,-3.6),(-15.85,3.6)),4.15,4.95,n=12)
    s.rail(((-15.85,3.6),(-14.6,3.6)),4.15,4.95,n=3); s.rail(((-14.6,-3.6),(-15.85,-3.6)),4.15,4.95,n=3)
    s.band(-14.5,-2.5,-8.5,8.5,6.85,7.2,mat="trim",off=0.14)  # boxed cornice
    s.band(-14.5,-2.5,-8.5,8.5,0.5,0.85,mat="trim",off=0.09)  # stone water table
    s.band(-11.0,8.0,7.0,11.8,6.0,6.2,mat="trim",off=0.12)  # wing entablatures
    s.band(-11.0,6.0,-11.8,-7.0,6.0,6.2,mat="trim",off=0.12)
    s.band(1.0,18.5,-6.5,6.5,4.7,5.0,mat="trim",off=0.1)
    # Semi-circular fanlights in north and south gable ends, above wing roofs
    s.win(((-14.5,8.5),(-2.5,8.5)),0.5,1.2,8.2,9.4,"disc")
    s.win(((-2.5,-8.5),(-14.5,-8.5)),0.5,1.2,8.2,9.4,"disc")
    # Frame cupola on ridge + shed dormers on rear (east) roof slope
    s.box(-9.4,-7.6,2.6,4.4,9.7,11.0,mat="trim"); s.pyramid(-8.5,3.5,1.05,1.05,11.0,11.4,mat="roof")
    s.dormer(-4.0,4.0,"E",7.5,w=1.7,h=1.3,depth=1.7); s.dormer(-4.0,-4.0,"E",7.5,w=1.7,h=1.3,depth=1.7)
    s.chimney(-3.2,-6.2,7.5,10.5,0.85)

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Central eave 7.2/ridge 10.8 m, cupola 11.4 m, side wings 6.4 m flat, rear addition 5.8 m from Photos 70-71; Overture height 5.08 m not total.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
