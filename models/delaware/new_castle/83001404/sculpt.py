#!/usr/bin/env python3
"""Rhodes Pharmacy (36 E. Main St., Newark).
Evidence: NPS Text item 29 (N-5606) + Photo p.1 facade viewed. 1917 two-story brick commercial building with concrete Gothic Revival facade, rectangular, narrow end to street (lot 31 ft frontage x 129 ft deep; footprint 8.4x33.8 m), square whitewashed facade in three bays divided by three-sided pilasters on molded bases, heavily molded pointed arch per bay at first floor (centre recessed doorway, flanking single-light storefronts), pointed trifoliated-arch galleries above and below three sets of rectangular second-floor windows, parapet interrupted by pilaster extensions, removed battlements/turrets, two grotesque canine gargoyles over central doorway.
MATCH: top candidate, point-in-footprint, score 90, 282 m2; adjacent SNAP pizza footprint west is the neighbouring storefront, rejected. Facade is the south narrow end toward E. Main St. Anchor unverified.
Frame u at 7.1 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="83001404"; NAME="Rhodes Pharmacy"; GERS="421a0d8e-4a42-4678-8d14-db53b7b85989"
ANG=7.1; EAVE=8.6; TOTAL=9.2
WALL=[0.55, 0.32, 0.26, 1]; ROOF=[0.35, 0.34, 0.33, 1]; ACCENT=[0.14, 0.16, 0.2, 1]; TEXTURE="brick"
ANCHOR=(-75.75166305, 39.683423866666665)
FOOTPRINTS=[
 {'gersId': '421a0d8e-4a42-4678-8d14-db53b7b85989', 'version': 1, 'outline': [[-75.7517046, 39.6834837], [-75.7517003, 39.6834505], [-75.7516688, 39.6832472], [-75.7515713, 39.6832542], [-75.7516202, 39.6835581], [-75.7517131, 39.6835495], [-75.7517046, 39.6834837]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("010300000001000000070000002d509ced1bf052c0ae6cd5647cd743402d3993db1bf052c0a9f7544e7bd743401c5b74571bf052c0b28aeda474d743402e8782be19f052c065eda5df74d74340d5809c8b1af052c03c35f2d47ed74340631e43111cf052c03cd9cd8c7ed743402d509ced1bf052c0ae6cd5647cd74340",-75.75166305,39.683423866666665)
T,_th=uv_transform(ANG)

def massing(s):
    s.box(-3.05,5.63,-19.65,14.45,0,0.35,mat='trim')
    s.walls(-2.9,5.48,-19.5,14.3,0,8.6)                        # brick commercial block, narrow end south
    s.box(-3.05,5.63,-19.65,14.45,8.6,8.85,mat='roof')          # flat roof behind parapet
    s.seg((5.48,-19.55),(-2.9,-19.55),0,8.6,mat='trim',off=0.06)  # whitewashed concrete Gothic facade
def openings(s):
    south=((5.48,-19.62),(-2.9,-19.62))
    for u in (-1.4,4.0): s.win(south,(5.48-u)/8.38,2.0,0.45,3.7,"gothic")  # flanking pointed-arch storefronts
    s.win(south,(5.48-1.3)/8.38,2.1,0.15,3.9,"gothic")         # centre pointed-arch recessed doorway
    for u in (-1.4,1.3,4.0):
        for du in (-0.62,0,0.62): s.win(south,(5.48-(u+du))/8.38,0.52,5.45,7.35)  # three narrow 2nd-floor windows/bay
    for v in (-12,-4,4,11):
        s.win(((5.48,v),(5.48,14.3)),0.12,0.9,2.0,3.6); s.win(((5.48,v),(5.48,14.3)),0.12,0.9,5.4,7.2)
        s.win(((-2.9,14.3),(-2.9,v)),0.88,0.9,5.4,7.2)         # side sash (party-wall elevations inferred)
    for u in (-1.2,1.3,3.8): s.win(((-2.9,14.3),(5.48,14.3)),(u+2.9)/8.38,0.95,2.0,3.6); s.win(((-2.9,14.3),(5.48,14.3)),(u+2.9)/8.38,0.95,5.4,7.2)
def refine(s):
    for u in (-2.72,-0.05,2.68,5.3):                            # three-sided pilasters + parapet extensions
        s.box(u-0.3,u+0.3,-19.95,-19.5,0,8.6,mat='trim')
        s.box(u-0.34,u+0.34,-19.95,-19.5,8.6,9.2,mat='trim')
        s.box(u-0.42,u+0.42,-19.95,-19.5,0,0.55,mat='trim')     # molded bases
    s.box(-2.9,5.48,-19.85,-19.5,8.25,8.62,mat='trim')          # parapet band
    for u in (-2.0,-1.4,-0.8,0.7,1.3,1.9,3.4,4.0,4.6):         # trifoliated gallery arcades below/above windows
        s.box(u-0.16,u+0.16,-19.82,-19.58,4.25,5.2,mat='trim')
        s.box(u-0.16,u+0.16,-19.82,-19.58,7.55,8.2,mat='trim')
    s.box(-2.9,5.48,-19.8,-19.55,4.05,4.28,mat='trim'); s.box(-2.9,5.48,-19.8,-19.55,5.2,5.42,mat='trim')
    for u in (0.15,2.45): s.box(u-0.18,u+0.18,-20.05,-19.6,3.85,4.25,mat='accent')  # canine gargoyles over centre door
    s.band(-2.9,5.48,-19.5,14.3,8.35,8.62,mat='trim',off=0.08)  # parapet coping, sides/rear

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Two-story commercial block: parapet 8.6 m, pilaster extensions 9.2 m from Photo p.1 proportions and 31 ft lot frontage; no Overture height.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
