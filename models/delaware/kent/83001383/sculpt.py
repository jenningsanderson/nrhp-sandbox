#!/usr/bin/env python3
"""Wright-Carry House (Commerce St., Kenton).
Evidence: Text K-1680: built c.1880 Queen Anne plan, 3-bay center-hall with 2-story rear wing, balloon frame weatherboard, brick foundation, plain, extended south bay and cross gable, facade 2/2 sash except paired 1/1 in extended bay under single lintel, gable roofs standing-seam tin, gable-end interior chimneys tall stacks corbelled caps, rear wing first floor recessed under second forming ground porch. Photo view from northwest: cross-gabled extended bay, paired windows, centre door, north gable with 2 small attic windows, rear wing with open recessed ground floor, tall chimneys.
MATCH: TOP candidate chosen: named 'Wright-Carey House' (spelling variant of Wright-Carry), score 50.5, dist 13.1 m, area 154.1 m2. Identity high. Clark-Pratt House candidate rejected by name.
Footprint problem: complex outline; main/extended-bay/rear-wing splits inferred from outline notches; facade orientation inferred from photo/street. Anchor = primary footprint ring vertex-mean, unverified, never the NRHP point.
Frame u at 40 deg from east, v 90 deg CCW. No procedural generator; explicit dimensions from evidence above."""
import sys
from pathlib import Path
REF="83001383"; NAME='Wright-Carry House'; GERS="2fba306f-b136-47fe-aa9f-e9e819e4e490"
ANG=40; EAVE=6.1; TOTAL=9.4
WALL=[0.84, 0.81, 0.73, 1]; ROOF=[0.4, 0.42, 0.45, 1]; ACCENT=[0.2, 0.24, 0.3, 1]; TEXTURE="clapboard"
ANCHOR=(-75.66527844444445, 39.226536611111115)
FOOTPRINTS=[
 {'gersId': '2fba306f-b136-47fe-aa9f-e9e819e4e490', 'version': 2, 'outline': [[-75.6653335, 39.2265916], [-75.665389, 39.2265563], [-75.6652635, 39.2264379], [-75.6652009, 39.2264777], [-75.6652222, 39.2264979], [-75.6651896, 39.2265186], [-75.665267, 39.2265916], [-75.6653068, 39.2265663], [-75.6653335, 39.2265916]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000009000000badbf5d294ea52c02fc61bf4009d43409087bebb95ea52c0f499fdcbff9c43403dee5bad93ea52c09789c7eafb9c434044b1cba692ea52c0fb62a538fd9c4340af64220093ea52c06c8e18e2fd9c4340eb68667792ea52c0c577bd8ffe9c4340ea060abc93ea52c02fc61bf4009d43409cf3f86294ea52c01870e01f009d4340badbf5d294ea52c02fc61bf4009d4340',-75.66527844444445,39.226536611111115)
T,_th=uv_transform(ANG)

def massing(s):
    # u = depth toward street (+u), v = width, NW at +v; extended bay at SE (v<0)
    s.box(-6.1,1.0,-9.4,4.1,0,0.35,mat='accent'); s.box(-6.1,4.8,-6.5,-1.1,0,0.35,mat='accent'); s.box(-6.0,0.4,3.9,7.9,0,0.35,mat='accent')  # brick foundation (dark, not light trim)
    s.walls(-6.0,0.9,-6.4,4.0,0,6.1)  # main block
    s.roof_gable(-6.0,0.9,-6.4,4.0,6.1,9.4,axis="v",over=0.35)  # standing-seam tin gable
    s.walls(-6.0,4.7,-6.4,-1.2,0,6.1)  # extended south bay projecting to street
    s.roof_gable(-6.0,4.7,-6.4,-1.2,6.1,9.0,axis="u",over=0.35)  # cross gable
    s.walls(-5.9,0.3,4.0,7.8,2.9,5.0)  # rear wing second floor, first floor recessed; low eave (photo)
    s.walls(-5.9,-2.8,4.0,7.8,0,2.9)  # recessed ground-floor room, open porch beside it
    s.roof_shed_v(-5.9,0.3,4.0,7.8,5.9,5.05,over=0.3)  # shallow shed roof sloping down from main block over recessed ground porch (photo)
    # south outline strip (v -9.3..-6.4): no evidenced volume in NW photo -- foundation slab only, no house-like strip
def openings(s):
    # facade: paired 1/1 in extended bay, centre door, 2/2 windows
    for h0,h1 in ((0.9,2.9),(3.9,5.8)):  # paired 1/1 in extended bay under single lintel, wide muntin between (text/photo)
        for t in (0.39,0.61): s.win(((4.7,-6.4),(4.7,-1.2)),t,0.72,h0,h1)
        s.win(((4.7,-6.4),(4.7,-1.2)),0.5,0.18,h0,h1,mat='trim')  # wide muntin
    s.win(((4.7,-6.4),(4.7,-1.2)),0.5,0.6,6.8,7.8)  # cross-gable attic window (photo)
    for t in (0.33,0.62): s.win(((-6.0,4.0),(0.9,4.0)),t,0.55,6.9,7.7)  # two small north-gable attic windows (photo)
    s.win(((0.9,-1.2),(0.9,4.0)),0.32,1.05,0.15,2.75,"door")
    s.win(((0.9,-1.2),(0.9,4.0)),0.78,0.95,0.9,2.9)
    for t in (0.32,0.78): s.win(((0.9,-1.2),(0.9,4.0)),t,0.95,3.9,5.8)
    for u in (-4.6,-1.8):  # north gable side
        s.win(((u,4.0),(u+0.9,4.0)),0.5,0.9,0.9,2.9); s.win(((u,4.0),(u+0.9,4.0)),0.5,0.9,3.9,5.8)
    for u in (-4.8,-2.6,-0.4): s.win(((u,7.8),(u+0.9,7.8)),0.5,0.9,3.6,4.8)  # rear wing upper, below lowered shed eave
    s.win(((-5.9,7.8),(-5.9,4.0)),0.5,0.9,3.6,4.8)
    for v in (-4.6,-0.6,2.6):  # west elevation, documented bay rhythm (was blank)
        s.win(((-6.0,v),(-6.0,v+0.9)),0.5,0.9,0.9,2.9); s.win(((-6.0,v),(-6.0,v+0.9)),0.5,0.9,3.9,5.8)
    for h0,h1 in ((0.9,2.9),(3.9,5.8)): s.win(((-6.0,-6.4),(4.7,-6.4)),0.75,0.9,h0,h1)  # extended-bay south face
def refine(s):
    for u in (-2.6,-0.2): s.column(u,7.55,0,2.9,0.09)  # posts under recessed rear wing
    s.chimney(-2.6,3.6,7.8,10.4,w=0.8)  # tall gable-end stacks, corbelled caps
    s.chimney(-2.6,-6.0,7.8,10.2,w=0.8)
    s.band(-6.0,4.7,-6.4,4.0,5.8,6.1,mat='trim',off=0.08)
    s.steps(((0.9,-1.2),(0.9,4.0)),0.32,w=1.6,top=0.4,n=2)

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.1/ridge 9.4 m, chimneys to 10.4 m, from 2-story photo; Overture height 5.0 m below eave.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
