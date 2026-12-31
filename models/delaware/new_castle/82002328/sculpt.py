#!/usr/bin/env python3
"""Dragon Run Farm (McCoy Rd., Kirkwood).
Evidence: NPS Text + Photos viewed in cache-NC17. An "L"-shaped, two-story, five-bay gable roof frame house... asymmetrically placed facade windows... six-over-six sliding sash... Two brick interior end chimneys break the ridge of the standing seam metal roof. A shed roof porch shelters the rear entrance... gable roof, open porch on the facade. Photos 21-23: white weatherboard, main block + lower ell, metal roofs.
MATCH: Top candidate, point-in-footprint, exact farmhouse name; barn candidate 12a3dbfb rejected by name/use. L footprint decomposes cleanly into 15.1x6.9 m main block + 6.8x7.9 m wing.
Frame u at -21.6 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above. Uncertainties: Wing/main height split and porch positions inferred from Photos 21-23; outbuildings/barn not modelled; anchor unverified."""
import math, sys
from pathlib import Path
REF="82002328"; NAME='Dragon Run Farm'; GERS="a427801b-95e7-4447-ba55-ed6b9e49b1db"
ANG=-21.6; EAVE=5.6; TOTAL=8.6
WALL=[0.88, 0.86, 0.8, 1]; ROOF=[0.45, 0.47, 0.48, 1]; ACCENT=[0.18, 0.2, 0.22, 1]; TEXTURE="weatherboard"
ANCHOR=(-75.67314936666666, 39.56275625)
FOOTPRINTS=[
 {'gersId': 'a427801b-95e7-4447-ba55-ed6b9e49b1db', 'version': 1, 'outline': [[-75.6732596, 39.5627198], [-75.6730959, 39.5626696], [-75.6730661, 39.5627273], [-75.6731567, 39.5627551], [-75.6731224, 39.5628216], [-75.6731955, 39.5628441], [-75.6732596, 39.5627198]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000007000000f4ed6eaf16eb52c0e5e7d03307c843409764d30014eb52c0093ab58e05c84340f6e2d58313eb52c07f08bb7207c8434055e5d6ff14eb52c01f14ef5b08c843401f8df96f14eb52c0bfbdc6890ac843401f1494a215eb52c08f1f85460bc84340f4ed6eaf16eb52c0e5e7d03307c84340",-75.67314936666666,39.56275625)
T,_th=uv_transform(ANG)

def massing(s):
    s.walls(-7.31,7.82,-7.23,-0.35,0,5.6)  # five-bay main block
    s.roof_gable(-7.31,7.82,-7.23,-0.35,5.6,8.2,axis="u",over=0.35)
    s.walls(-7.26,-0.51,-0.35,7.57,0,5.0)  # ell/wing, possibly later
    s.roof_gable(-7.26,-0.51,-0.35,7.57,5.0,7.5,axis="v",over=0.35)
def openings(s):
    for t in (0.12,0.32,0.52,0.72,0.90):  # asymmetric five bays, facade
        s.win(((-7.31,-7.23),(7.82,-7.23)),t,0.85,3.3,5.0)
    for t in (0.12,0.32,0.72,0.90):
        s.win(((-7.31,-7.23),(7.82,-7.23)),t,0.85,0.9,2.7)
    s.win(((-7.31,-7.23),(7.82,-7.23)),0.52,1.05,0.1,2.5,"door")
    for t in (0.25,0.55,0.85):  # rear main
        s.win(((7.82,-0.35),(-0.51,-0.35)),t,0.85,3.2,4.9)
        s.win(((7.82,-0.35),(-0.51,-0.35)),t,0.85,0.9,2.6)
    for seg in (((7.82,-7.23),(7.82,-0.35)),((-0.51,-0.35),(-0.51,7.57))):
        s.win(seg,0.5,0.8,3.2,4.9); s.win(seg,0.5,0.8,0.9,2.6)
    for t in (0.3,0.65):  # wing west face
        s.win(((-7.26,7.57),(-7.26,-0.35)),t,0.8,3.0,4.6)
        s.win(((-7.26,7.57),(-7.26,-0.35)),t,0.8,0.9,2.6)
    s.win(((-7.26,7.57),(-0.51,7.57)),0.5,0.8,3.0,4.6)
    s.win(((-7.26,7.57),(-0.51,7.57)),0.5,1.0,0.1,2.4,"door")
def refine(s):
    s.chimney(-6.6,-3.79,6.5,8.6,0.85,mat="accent"); s.chimney(7.1,-3.79,6.5,8.6,0.85,mat="accent")
    s.chimney(-3.9,6.8,5.8,7.9,0.75,mat="accent")
    # gable-roof open facade porch (Photo 21/23) at centre bay
    s.box(-1.6,2.2,-9.0,-7.23,0,0.25,mat="trim")
    s.roof_gable(-1.6,2.2,-9.1,-7.1,2.9,3.7,axis="v",over=0.15)
    for u in (-1.3,1.9): s.column(u,-8.8,0.25,2.9,0.09)
    # shed-roof rear porch on wing east face
    s.roof_shed_u(-0.51,1.1,3.5,7.4,3.1,2.7,over=0.1)
    for v in (3.8,7.1): s.column(0.9,v,0,2.75,0.09)
    s.band(-7.31,7.82,-7.23,-0.35,5.35,5.6,mat="trim",off=0.06)

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Main eave 5.6/ridge 8.2 m, chimneys 8.6 m from two-story proportions in Photos 21-23; no Overture height.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
