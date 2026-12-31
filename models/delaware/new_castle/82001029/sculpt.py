#!/usr/bin/env python3
"""Young, William, House (E of Rockland on SR 228, Rockland).
Evidence: "Measuring 50 f by 34 f, with a 26' by 28' kitchen ell to the north, the house is five bays, two stories, with a hipped roof plus a full cellar and a full attic"; whitewashed masonry; front/rear same, center door with fanlight/sidelights; six-over-nine windows; "two clapboard dormers"; "wood-shingled roof is topped ... flat, metal-covered widow's walk measuring 11' by 26'"; large brick chimneys at north/south edges of walk; east porch square columns (20th c.). Photos 1-3 viewed: whitewashed block, hip roof, dormers, low kitchen ell, columned porch.
MATCH: Top candidate accepted: name 'William Young House', score 52.6, dist 4.5 m. Footprint main block 17.7x11.0 m vs text 50x34 ft (15.2x10.4 m) plus ell lobe — good agreement.
Form: Five-bay whitewashed main block, hipped wood-shingle roof truncated at widow's walk, two dormers, paired large chimneys, center doors both facades, columned porch, low kitchen ell. Uncertainties: Ell roof form approximated from photo 2; porch on SE facade; widow's-walk railing not extant, omitted.
Frame u at 48.0 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="82001029"; NAME='Young, William, House'; GERS="2da8940f-cf58-4957-b758-be0616e73e85"
ANG=48.0; EAVE=7.2; TOTAL=10.6
WALL=[0.82, 0.79, 0.72, 1]; ROOF=[0.42, 0.36, 0.3, 1]; ACCENT=[0.22, 0.26, 0.3, 1]; TEXTURE="stucco"
ANCHOR=(-75.564571175, 39.7946726375)
FOOTPRINTS=[
 {'gersId': '2da8940f-cf58-4957-b758-be0616e73e85', 'version': 2, 'outline': [[-75.5645923, 39.7947265], [-75.5647264, 39.7946111], [-75.5646352, 39.794541], [-75.5645011, 39.7946564], [-75.5645252, 39.7946729], [-75.5644797, 39.794712], [-75.564536, 39.794745], [-75.5645735, 39.7947162], [-75.5645923, 39.7947265]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000009000000b304be4722e452c0dd611399b9e5434005cc327a24e452c0f0c407d1b5e54340e88aadfb22e452c0632afd84b3e5434096c338c920e452c04fc7084db7e5434025f14d2e21e452c03d4272d7b7e5434061b0766f20e452c08fde701fb9e543408a5a9a5b21e452c06bd44334bae543400cace3f821e452c0fb4cac42b9e54340b304be4722e452c0dd611399b9e54340",-75.564571175,39.7946726375)
T,_th=uv_transform(ANG)
def bx(s,u0,u1,v0,v1,h0,h1,mat='trim'):
    s.prism([(u0,v0),(u1,v0),(u1,v1),(u0,v1)],h0,h1,mat=mat,cap=mat)

def massing(s):
    s.walls(-14.5,3.2,-5.7,5.3,0,7.2)  # main block 50x34 ft approx
    s.roof_hip(-14.5,3.2,-5.7,5.3,7.2,10.2,inset=4.6,over=0.35)  # hip to widow's walk
    bx(s,-9.6,-1.7,-1.7,1.7,10.05,10.25,mat='accent')  # flat metal widow's walk 26x11 ft
    s.walls(2.7,8.5,-2.9,3.4,0,3.6)  # kitchen ell
    s.roof_gable(2.7,8.5,-2.9,3.4,3.6,5.4,axis="u",over=0.3)
    s.walls(3.4,8.0,-2.4,2.9,3.6,4.6,mat='trim')  # garret/laundry over ell
def openings(s):
    for v in (-5.7,5.3):  # front and rear facades the same, five bays
        a,b=(-14.5,v),(3.2,v)
        s.win((a,b),0.5,1.6,0.15,3.0,"arch")  # center door, fanlight
        for t in (0.12,0.31,0.69,0.88):
            s.win((a,b),t,1.15,1.0,3.3); s.win((a,b),t,1.15,4.1,6.3); s.win((a,b),t,0.9,0.15,0.75)
        s.win((a,b),0.5,1.15,4.1,6.3)
    for u in (-14.5,3.2):
        for t in (0.3,0.7): s.win(((u,-5.7),(u,5.3)),t,1.1,1.1,3.3); s.win(((u,-5.7),(u,5.3)),t,1.1,4.2,6.3)
    s.win(((8.5,-2.9),(8.5,3.4)),0.5,1.0,0.9,2.6); s.win(((2.7,-2.9),(8.5,-2.9)),0.55,1.4,0.1,2.4,"door")
def refine(s):
    s.dormer(-10.2,-5.2,'S',7.0,w=1.15,h=1.5,depth=1.5)  # clapboard dormers, bays 2 and 4
    s.dormer(-1.1,-5.2,'S',7.0,w=1.15,h=1.5,depth=1.5)
    s.dormer(-10.2,4.8,'N',7.0,w=1.15,h=1.5,depth=1.5)
    s.dormer(-1.1,4.8,'N',7.0,w=1.15,h=1.5,depth=1.5)
    s.chimney(-10.6,0,8.5,10.6,w=1.15,mat='wall'); s.chimney(-0.7,0,8.5,10.6,w=1.15,mat='wall')  # four-flue brick chimneys
    # east (SE) porch, square columns
    bx(s,-7.6,-3.7,-7.6,-5.7,0,0.45,mat='trim'); s.roof_shed_v(-7.6,-3.7,-7.7,-5.6,3.55,3.95)
    for u in (-7.3,-3.95): s.column(u,-7.35,0.45,3.55,0.13)
    s.band(-14.5,3.2,-5.7,5.3,6.85,7.2,mat='trim',off=0.1)  # eave cornice
    s.steps(((-14.5,5.3),(3.2,5.3)),0.5,w=2.0,top=0.5,n=2)

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Two stories + attic: eave 7.2 m, widow's-walk deck 10.2 m, chimneys 10.6 m; Overture height 7.20 m matches eave.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
