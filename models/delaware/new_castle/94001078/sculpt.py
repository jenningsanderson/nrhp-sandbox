#!/usr/bin/env python3
"""Hickman Blacksmith Shop and House (1201 and 1203 Greenbank Rd., Marshallton).
Evidence: NPS Text Sec.7 + Photos viewed in cache-NC34. Sec.7: complex of c.1899 blacksmith shop + c.1860 side-passage Stick-trim house, oriented to Greenbank Rd, house set back/uphill. Shop: rectangular frame 1.5-story approx 23x29 ft, 2 bays, main entrance gable end facing Greenbank Rd (east), high stone foundation painted white, white cedar weatherboard, forest-green corner boards/trim, prominent gable roof green folded-seam metal (1940s, exposed rafters), east pair beaded-board sliding doors covering 20'4" opening with narrow pent roof, pair 12-light loft windows east gable, north elevation four 12-light fixed main windows + four 6-light loft windows, south/west first floor banked no openings, south loft three windows + four pigeon holes, west loft double doors 7'9.5" with four steps, small cupola centre ridge with horse weathervane. House 24'6"x19' + rear additions to 35' deep, 3-bay east facade, shed porch, Stick gable trusses. Photos pp.1,3,5 shop, 9-15 house viewed.
MATCH: Top candidate kept (score 48.3>=34): named 'Hickman Blacksmith Shop', 12.2 m, 85.7 m2 (documented 23x29 ft=62 m2, footprint 10.0x8.6 m somewhat oversize, flagged in report); complex modelled as matched building only (shop), house candidate 4b6c9b10 flagged not modelled. Footprint u-5.97..4.0/v-3.43..5.15 (ANG -22 deg, front gable u east, north side v max).
Frame u at -22 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above. Status held, pending independent judge."""
import math, sys
from pathlib import Path
REF="94001078"; NAME="Hickman Blacksmith Shop and House"; GERS="849e0ab3-3122-4cce-a9f3-21553b26177e"
ANG=-22; EAVE=3.8; TOTAL=7.6
WALL=[0.91, 0.89, 0.84, 1]; ROOF=[0.18, 0.32, 0.24, 1]; ACCENT=[0.10, 0.25, 0.16, 1]; TEXTURE="clapboard"
ANCHOR=(-75.63809432000001, 39.72896222)
FOOTPRINTS=[
 {'gersId': '849e0ab3-3122-4cce-a9f3-21553b26177e', 'version': 2, 'outline': [[-75.6380667, 39.7289201], [-75.6380286, 39.7289916], [-75.6381357, 39.7290254], [-75.6381739, 39.7289539], [-75.6380667, 39.7289201]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000005000000aa4ab615d6e852c0d372fb404ddd434069bae875d5e852c08487c4984fdd43403f7a1e37d7e852c0067a4db450dd43404a6a57d7d7e852c05565845c4edd4340aa4ab615d6e852c0d372fb404ddd4340",-75.63809432000001,39.72896222)
T,_th=uv_transform(ANG)

def massing(s):
    s.box(-6.17,4.2,-3.63,5.35,0,0.55,mat='trim')  # high stone foundation, painted white
    s.walls(-5.97,4.0,-3.43,5.15,0.35,3.8)  # 1.5-story shop
    s.roof_gable(-5.97,4.0,-3.43,5.15,3.8,6.4,axis="u",over=0.4)  # green metal gable, ridge E-W
def openings(s):
    E=((4.0,-3.43),(4.0,5.15)); W=((-5.97,5.15),(-5.97,-3.43))
    N=((-5.97,5.15),(4.0,5.15)); S=((4.0,-3.43),(-5.97,-3.43))
    s.win(E,0.5,6.2,0.25,3.2,"door")  # east sliding doors, near full gable width
    for t in (0.38,0.62): s.win(E,t,0.95,4.35,5.55)  # east loft 12-light pair
    for t in (0.15,0.38,0.62,0.85):
        s.win(N,t,0.95,1.45,3.05)  # north main 12-light fixed
        s.win(N,t,0.7,3.12,3.68)  # north loft 6-light
    for t in (0.25,0.5,0.75): s.win(S,t,0.7,3.12,3.68)  # south loft windows; banked below
    for t in (0.18,0.4,0.62,0.84): s.win(S,t,0.32,2.55,2.9,"disc")  # pigeon holes
    s.win(W,0.5,2.25,3.85,5.65,"door")  # west loft double doors
    s.steps(W,0.5,w=2.2,top=3.6,n=4)
def refine(s):
    s.roof_shed_u(4.0,4.95,-3.25,4.95,3.6,3.3,over=0.1,mat='roof')  # pent roof over sliding doors
    for u,v in ((4.0,-3.43),(4.0,5.15),(-5.97,-3.43),(-5.97,5.15)):
        s.box(u-0.13,u+0.13,v-0.13,v+0.13,0.35,3.8,mat='accent')  # forest-green corner boards
    s.band(-5.97,4.0,-3.43,5.15,3.58,3.82,mat='accent',off=0.08)  # green eave trim
    s.box(-1.45,-0.55,0.45,1.3,6.35,7.05,mat='trim')  # ridge cupola
    s.pyramid(-1.0,0.86,0.62,0.62,7.05,7.55,mat='roof')
    s.box(-1.04,-0.96,0.82,0.9,7.5,7.6,mat='accent')  # weathervane post (horse not modelled)

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Shop eave 3.8 m, gable ridge 6.4 m, cupola/vane 7.6 m from 1.5-story 23x29 ft form + Photos pp.1,3,5; Overture height 3.57 m approx eave.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
