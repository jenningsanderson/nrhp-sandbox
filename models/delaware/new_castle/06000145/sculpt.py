#!/usr/bin/env python3
"""Foord & Massey Furniture Company Building (701 N. Shipley St., Wilmington).
Evidence: NPS Text Sec.7 pp.1-2 + Photos viewed (SE corner). 1919, '5-story rectangular block, NW corner N.Shipley/W.7th, brown brick, flat roof'; south (W.7th) five bays, east (N.Shipley) four bays, west six bays boarded, north blank; brick pilasters to 5th with terra-cotta imposts/trim at segmental-arched top windows; 'battlement-shaped parapet trimmed with terra cotta, diamond limestone lozenges above pilasters'; bays groups of four 1/1 windows with transoms floors 2-5; ground storefronts boarded, east recessed entrance; two brick roof penthouses, later NE penthouse/sign remnant (lettering not modelled).
MATCH: REASSIGNED to exact-name candidate d08feb89 (score 23.3 vs displaced NRHP point, dist 243.9 m, 568.0 m2, 26.6x21.3 m rectangle = 5-bay south x 4-bay east). Top candidate 4fe9cf94 (2856 m2 merged block at displaced point) rejected oversize/wrong building. Frame u ESE along south facade, v NNE; south v=-10.6, east u=13.3.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="06000145"; NAME="Foord & Massey Furniture Company Building"; GERS="d08feb89-5417-4ead-a71b-032e29ed553f"
ANG=-28.0; EAVE=18.0; TOTAL=19.2
WALL=[0.48, 0.3, 0.22, 1]; ROOF=[0.3, 0.28, 0.26, 1]; ACCENT=[0.16, 0.19, 0.24, 1]; TEXTURE="brick"
ANCHOR=(-75.55045425, 39.743108925)
FOOTPRINTS=[
 {'gersId': 'd08feb89-5417-4ead-a71b-032e29ed553f', 'version': 2, 'outline': [[-75.5505336, 39.7432493], [-75.5506504, 39.7430798], [-75.5503743, 39.7429696], [-75.5502587, 39.743137], [-75.5505336, 39.7432493]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000500000058d647f13be352c0302306cb22df4340e0e12cdb3de352c0bba8273d1ddf4340c5c3205539e352c00bf6baa019df4340ba35447037e352c049b9fb1c1fdf434058d647f13be352c0302306cb22df4340",-75.55045425,39.743108925)
T,_th=uv_transform(ANG)

def massing(s):
    s.walls(-13.3,13.3,-10.6,10.6,0,18.0)               # 5-storey brown-brick block
    s.box(-13.3,13.3,-10.6,10.6,18.0,18.35,mat="roof")   # flat roof
    s.walls(6.5,12.8,5.5,10.4,18.0,20.6)                # NE penthouse
    s.box(6.5,12.8,5.5,10.4,20.6,20.85,mat="roof")
    s.walls(-12.8,-7.0,5.5,10.4,18.0,20.4)              # NW penthouse
    s.box(-12.8,-7.0,5.5,10.4,20.4,20.65,mat="roof")

def openings(s):
    for f in range(4):  # floors 2-5, grouped windows
        h0=4.6+f*3.45
        for b in range(5):  # south 5 bays x 4 lights (grouped as wide units)
            s.win(((-13.3,-10.6),(13.3,-10.6)),(b+0.5)/5,3.5,h0,h0+2.35,"arch" if f==3 else "rect")
        for b in range(4):  # east 4 bays
            s.win(((13.3,-10.6),(13.3,10.6)),(b+0.5)/4,3.3,h0,h0+2.35,"arch" if f==3 else "rect")
        for b in range(6):  # west 6 bays, boarded (dark units)
            s.win(((-13.3,-10.6),(-13.3,10.6)),(b+0.5)/6,2.2,h0,h0+2.2)
    for b in range(5):  # ground storefronts south
        s.win(((-13.3,-10.6),(13.3,-10.6)),(b+0.5)/5,3.6,0.5,3.7)
    for b in range(4):  # east ground + recessed entrance bay 3
        s.win(((13.3,-10.6),(13.3,10.6)),(b+0.5)/4,3.4,0.5,3.7)
    s.win(((13.3,-10.6),(13.3,10.6)),0.625,2.2,0.2,3.5,"door")
    s.win(((-13.3,-10.6),(13.3,-10.6)),0.9,1.2,0.2,3.0,"door")  # west-end south door

def refine(s):
    for b in range(6):  # pilasters south + battlement merlons/lozenges
        u=-13.3+b*(26.6/5)
        s.box(u-0.34,u+0.34,-10.95,-10.55,0,18.0,mat="wall")
        s.box(u-0.55,u+0.55,-10.9,-10.5,18.0,19.2,mat="wall")
        s.box(u-0.28,u+0.28,-11.0,-10.85,17.2,17.75,mat="trim")
    for b in range(5):  # pilasters east
        v=-10.6+b*(21.2/4)
        s.box(12.95,13.65,v-0.34,v+0.34,0,18.0,mat="wall")
        s.box(13.0,13.6,v-0.55,v+0.55,18.0,19.2,mat="wall")
    s.band(-13.3,13.3,-10.6,10.6,17.7,18.05,mat="trim",off=0.14)  # terra-cotta parapet trim
    s.band(-13.3,13.3,-10.6,10.6,4.05,4.4,mat="trim",off=0.1)    # 2nd-storey band

def build():
    s=UVSculptor(PTS,T,_th)
    massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"5 storeys warehouse/showroom: eave 18.0 m, battlement parapet 19.2 m, roof penthouses above (Sec.7 + Photos); Overture height 13.23 m below 5-storey proportion, not used.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
