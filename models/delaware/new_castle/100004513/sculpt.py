#!/usr/bin/env python3
"""Parker's Dairy Palace (2 Jay Dr., New Castle).
Evidence: 1954 drive-in soft-serve stand, 630 sq ft interior: one-story rectangular
concrete-block (parged, painted white), flat roof with extended rounded eaves
and aluminum awning wrapping front/sides, glass 'visual front' wrapping front
third with two service-window bays, low brick base wall, rooftop neon sign
with large tiled ice-cream cone. NW side 2 small high rear windows, SE side 3,
rear (NE) single centered door under 4-ft roof overhang.
MATCH: top candidate, exact name, point-in-footprint, score 115. Footprint
(13.3x10.2 m, stepped) is larger than 630 sq ft interior - it evidently
includes roof/awning overhang; walls inset accordingly, roof slab follows
footprint. Front = SW (-u).
Frame u at 28.7 deg from east; anchor = footprint ring vertex-mean,
never the NRHP point. Bespoke, no procedural generator."""
import math, sys
from pathlib import Path
REF="100004513"; NAME="Parker's Dairy Palace"; GERS="3c96877a-8d6d-49d2-8352-22f06a2805df"
ANG=28.7; EAVE=3.55; TOTAL=6.4
WALL=[0.93,0.91,0.87,1]; ROOF=[0.72,0.73,0.74,1]; ACCENT=[0.72,0.18,0.14,1]; TEXTURE="stucco"  # parged concrete block, painted white
ANCHOR=(-75.5941294125, 39.6861738125)
FOOTPRINTS=[
 {'gersId': '3c96877a-8d6d-49d2-8352-22f06a2805df', 'version': 1, 'outline': [[-75.5941609, 39.6862126], [-75.5942223, 39.6861866], [-75.5941647, 39.686106], [-75.5941043, 39.6861316], [-75.5941097, 39.686139], [-75.5940347, 39.6861708], [-75.5940824, 39.6862376], [-75.5941563, 39.6862063], [-75.5941609, 39.6862126]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000009000000f78370bb06e652c0338d81d0d5d743407343f8bc07e652c00afa66f6d4d7434002bc60cb06e652c071cb4752d2d743406eba0ace05e652c047600729d3d7434021efb0e405e652c04cc11a67d3d743401b4c1eaa04e652c02ebcdc71d4d7434045c82f7205e652c08ca438a2d6d74340974d25a806e652c09367a89bd5d74340f78370bb06e652c0338d81d0d5d74340",-75.5941294125,39.6861738125)
T,_th=uv_transform(ANG)

def massing(s):
    # Compact stand sized to documented 630 sq ft interior (~58.5 m2):
    # walls 8.0 x 7.4 m = 59 m2, centred in the oversize footprint outline
    # (which evidently captured roof/awning/parking edge, not the walls).
    s.walls(-1.9,3.4,-3.7,3.7,0,3.2)                 # rear concrete-block block
    s.walls(-4.6,-1.9,-3.7,3.7,0,3.2)   # visual-front third; glazing in openings()
    # Flat roof with extended eaves only (~0.9 m front/sides, documented
    # ~4 ft rear overhang), chamfered corners for the rounded/streamlined
    # eave profile (Sec.7) instead of a footprint-size square canopy.
    roof=[(-5.5,-3.6),(-4.6,-4.5),(3.7,-4.5),(4.6,-3.6),(4.6,3.6),(3.7,4.5),(-4.6,4.5),(-5.5,3.6)]
    s.prism(roof,3.2,3.55,mat="trim",cap="trim")
    s.box(-5.35,-4.55,-4.1,4.1,2.62,2.8,mat="trim")   # aluminum awning, facade
    s.box(-5.2,-1.6,3.7,4.15,2.62,2.8,mat="trim")   # awning wrap NW, ~half side
    s.box(-5.2,-1.6,-4.15,-3.7,2.62,2.8,mat="trim") # awning wrap SE
def openings(s):
    F=((-4.6,-3.7),(-4.6,3.7))
    for t in (0.24,0.76): s.win(F,t,1.5,0.95,2.45,mat="roof")   # two service windows
    s.win(F,0.5,1.9,0.45,2.6,mat="roof")                        # central plate glass
    for v in (3.7,-3.7):  # wrapped glass, front third of each side, mullioned
        for t in (0.25,0.55,0.85):
            s.win(((-4.6,v),(-1.9,v)),t,0.72,0.45,2.6,mat="roof")
    for u in (0.8,2.6): s.win(((u-0.55,3.7),(u+0.55,3.7)),0.5,1.0,2.15,2.85,mat="roof")  # NW rear pair
    for u in (-0.8,1.0,2.7): s.win(((u-0.55,-3.7),(u+0.55,-3.7)),0.5,1.0,2.15,2.85,mat="roof")  # SE rear three
    s.win(((3.4,-3.7),(3.4,3.7)),0.5,1.05,0.1,2.3,"door")       # sole rear entry
def refine(s):
    s.box(-4.75,-4.5,-3.85,3.85,0,0.48,mat="accent")  # low brick base, facade
    s.box(-4.6,-1.9,3.58,3.82,0,0.48,mat="accent"); s.box(-4.6,-1.9,-3.82,-3.58,0,0.48,mat="accent")
    for v in (-1.93,1.93): s.box(-5.05,-4.6,v-0.75,v+0.75,0.88,1.0,mat="trim")  # service counters
    # rooftop neon sign: projecting panel + tilted cone (lettering not modelled)
    s.box(-3.9,-1.2,-0.16,0.16,3.55,5.35,mat="accent")
    s.box(-4.05,-1.05,-0.28,0.28,5.2,5.45,mat="accent")
    s.cone(-4.45,0,0.72,4.0,5.65,mat="accent",seg=12)  # tiled ice-cream cone
    s.cyl(-4.45,0,0.55,5.65,6.05,mat="trim",seg=12)  # scoop
    s.cyl(-4.45,0,0.14,3.55,4.25,mat="trim")
    for v in (-3.0,-1.0,1.0,3.0): s.cyl(-5.9,v,0.11,0,0.85,mat="trim")  # bollards (yellow in text; palette has no yellow)

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"One-story flat roof 3.55 m; rooftop neon sign/cone to 6.4 m from Sec.7 + Fig.3 proportions; no Overture height.",photo_credit="NRHP nomination form (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
