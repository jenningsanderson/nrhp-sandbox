#!/usr/bin/env python3
"""Fallon City Hall (55 E. Williams Ave., Fallon).
Evidence: Fallon City Hall (1931, Frederick DeLongchamps), 55 E Williams Ave, Fallon. Evidence: NPS Text Section 7 + Photos pp.1-4 viewed. Spanish Colonial Revival, 14,352 sq ft, one story over high basement, fired brick stretcher walls, hipped/gabled terra-cotta tile roof 6/12, north primary facade with wall dormer, semicircular arched main entrance with curvilinear keystone, steps with wrought-iron balustrades, ornate light fixtures, recessed wood double door with multi-light arched window, matching south and west entrances, wood double-hung windows with metal balcony-railing details below, 30-ft tower (lowered from 50 ft after 1954 earthquake) with arched openings, bricked-in fire garage doors west. Park/fountain south NOT modelled.
MATCH: REASSIGNED: top 08159296 named 'Fallon Nugget' (1,780 m2) rejected by name/use as casino; chosen 784d6f23 (1,100 m2, 0.8 m, score 39.2) unnamed footprint at NRHP point, complex outline 28.5x47.8 m, oversize vs ~667 m2/floor implied footprint (merged/park edges flagged); model volumes scaled within extents. Anchor unverified.
Frame u at 0 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="04001197"; NAME="Fallon City Hall"; GERS="784d6f23-0fa6-4f3f-952b-b1ab8cafbe93"
ANG=0; EAVE=5.4; TOTAL=10.2
WALL=[0.68, 0.46, 0.34, 1]; ROOF=[0.62, 0.36, 0.24, 1]; ACCENT=[0.3, 0.24, 0.2, 1]; TEXTURE="brick"
ANCHOR=(-118.7779857625, 39.47451364375)
FOOTPRINTS=[
 {'gersId': '784d6f23-0fa6-4f3f-952b-b1ab8cafbe93', 'version': 2, 'outline': [[-118.7777702, 39.4742887], [-118.777775, 39.474664], [-118.7778446, 39.4746635], [-118.7778453, 39.4747186], [-118.7780141, 39.4747173], [-118.7780135, 39.4746719], [-118.778102, 39.4746712], [-118.7781007, 39.4745718], [-118.7780132, 39.4745725], [-118.7780114, 39.4744419], [-118.7780335, 39.4744417], [-118.7780332, 39.4744182], [-118.7780892, 39.4744177], [-118.7780881, 39.474336], [-118.7780194, 39.4743365], [-118.7780188, 39.4742868], [-118.7777702, 39.4742887]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000110000006b33a9fcc6b15dc062aefb7db5bc43405f29cb10c7b15dc0554b3acac1bc4340b197b734c8b15dc06d8d08c6c1bc43403a36a737c8b15dc0c6e63e94c3bc4340ebd4a6fbcab15dc0372c5789c3bc43402d9622f9cab15dc0436a7f0cc2bc4340f1bc546cccb15dc0322da006c2bc4340a9dfe066ccb15dc04b4dccc4bebc4340ce76e0f7cab15dc05d8aabcabebc434092ba53f0cab15dc0122d1e83babc4340516c054dcbb15dc0e8ad7081babc4340f14cc34bcbb15dc048d04ebcb9bc4340bbd7a436ccb15dc05f121db8b9bc434009ba0732ccb15dc061a8c30ab7bc4340d4a9e111cbb15dc04966f50eb7bc4340156b5d0fcbb15dc056760b6eb5bc43406b33a9fcc6b15dc062aefb7db5bc4340",-118.7779857625,39.47451364375)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(p,q,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win((p,q),t,w,h0,h1,kind)
    s.box(-13,13,-20,20,0,1.1,mat='trim')  # high basement
    s.walls(-12,12,-19,19,1.1,5.4)
    s.roof_hip(-12,12,-19,19,5.4,8.0,7.0,over=0.55)
    s.walls(-4,4,19,22.5,1.1,6.9)  # north wall dormer / entrance pavilion
    s.roof_gable(-4,4,19,22.5,6.9,8.7,axis='v',over=0.45)
    s.walls(-13.1,-8.1,-14,-9,0.0,8.35)  # west siren/hose tower, 30 ft total, protruding from roof mass
    s.roof_hip(-13.1,-8.1,-14,-9,8.35,9.14,1.5,over=0.4)  # tower cap at stated 30 ft (9.14 m)
    W((-4,22.5),(4,22.5),[0.5],2.1,1.15,4.6,'arch')
    W((-12,19),(12,19),[0.12,0.26,0.74,0.88],1.15,1.9,4.6)
    W((-12,-19),(12,-19),[0.5],2.1,1.15,4.6,'arch'); W((-12,-19),(12,-19),[0.14,0.3,0.7,0.86],1.15,1.9,4.6)
    W((-12,19),(-12,-19),[0.5],2.0,1.15,4.5,'arch'); W((-12,19),(-12,-19),[0.16,0.32,0.68,0.84],1.15,1.9,4.6)
    W((12,-19),(12,19),[0.16,0.36,0.56,0.76,0.9],1.15,1.9,4.6)
    W((-13.1,-14),(-13.1,-9),[0.5],1.1,6.7,8.05,'arch'); W((-13.1,-9),(-8.1,-9),[0.5],1.1,6.7,8.05,'arch'); W((-8.1,-14),(-13.1,-14),[0.5],1.1,6.7,8.05,'arch')
    W((-13.1,-14),(-13.1,-9),[0.5],0.95,3.4,5.2,'arch')
    s.band(-12,12,-19,19,5.05,5.4,mat='trim',off=0.09)
    s.steps(((-4,22.5),(4,22.5)),0.5,w=3.0,top=1.1,n=5)
    s.steps(((-12,-19),(12,-19)),0.5,w=3.0,top=1.1,n=5)
    for u in (-9,-6,6,9): s.box(u-0.7,u+0.7,19.05,19.25,1.55,1.9,mat='accent')  # balcony-railing details
    s.column(-3.2,22.9,1.1,3.6,0.13,mat='accent'); s.column(3.2,22.9,1.1,3.6,0.13,mat='accent')  # entry lamps approx
    # stage-5: keystone arch, balustrades, tower cornice, dormer window
    s.box(-0.35,0.35,22.5,22.78,4.35,5.35,mat='trim')  # curvilinear keystone (approx)
    W((-4,22.5),(4,22.5),[0.5],1.5,5.15,6.55,'arch')  # wall-dormer arched window
    s.rail(((-2.6,23.6),(-1.4,22.6)),1.1,2.05,n=5); s.rail(((1.4,22.6),(2.6,23.6)),1.1,2.05,n=5)  # step balustrades
    s.band(-13.1,-8.1,-14,-9,8.02,8.35,mat='trim',off=0.1); s.band(-13.1,-8.1,-14,-9,5.55,5.85,mat='trim',off=0.07)
    for u in (-3.2,3.2): s.box(u-0.28,u+0.28,22.62,23.18,3.6,3.95,mat='trim')  # entry light fixtures
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.4/ridge 8.0, tower top 10.2 m (30 ft tower stated); Overture height 6.1 m noted.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
