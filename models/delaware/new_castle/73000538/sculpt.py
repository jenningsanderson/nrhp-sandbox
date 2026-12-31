#!/usr/bin/env python3
"""Dilworth House (Off DE 9, Port Penn).
Evidence: Text Sec.7 + Photos pp.1-3 viewed (west facade, view from west, view from south). 'main portion of the house consists of two separate 2-1/2-story' brick sections; 'frame wing was added to the rear'; 'west gable wall is laid in Flemish bond with diapering', stepped belt course + eave band; 'built in two sections, each three bays wide with a central door; a seam in the brickwork of the south facade'; belt course 'broken by the second-story windows'; 'second story is marked by only three windows, asymetrically placed'; segmental arches. Photos show screened porch on west/south, dormers in roof, white frame rear wing with metal roof.
MATCH: Top candidate accepted: exact name 'Dilworth House', point-in-footprint, score 115.0, 234.9 m2 = brick main + rear frame wing.
Form: West brick section u[-7.6,0] v[-7.9,1.6], east section u[0,5.9] v[-5.4,1.6] (footprint SE step), both gable axis u; rear frame wing u[-0.5,9.4] v[3.4,11.0] pale walls, gable axis u, low link to main; screened porch across west gable facade (Photo p.1).
Uncertainties: Section split/offset inferred from footprint step + seam text; porch extent from Photos pp.1-2 (screened, later); dormers visible in photos but not in text; rear openings inferred; anchor unverified.
Frame u at 20 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="73000538"; NAME="Dilworth House"; GERS="d60a6794-7441-4f0e-a8eb-dac2a8b072a8"
ANG=20; EAVE=6.3; TOTAL=9.2
# red brick (Photos pp.1-3), not pale beige
WALL=[0.46, 0.22, 0.16, 1]; ROOF=[0.3, 0.3, 0.32, 1]; ACCENT=[0.14, 0.17, 0.21, 1]; TEXTURE="brick"
ANCHOR=(-75.60424476, 39.51805828)
FOOTPRINTS=[
 {'gersId': 'd60a6794-7441-4f0e-a8eb-dac2a8b072a8', 'version': 2, 'outline': [[-75.6041881, 39.5181728], [-75.6043006, 39.5181434], [-75.6042742, 39.5180856], [-75.6043236, 39.5180743], [-75.6043087, 39.5180526], [-75.6043397, 39.5180433], [-75.6043182, 39.5179833], [-75.604286, 39.5179895], [-75.6042726, 39.5179626], [-75.6041819, 39.5179901], [-75.6041921, 39.5180143], [-75.6041578, 39.5180211], [-75.60419, 39.5180791], [-75.6041498, 39.5180894], [-75.6041881, 39.5181728]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000f00000079889004abe652c0a0d67e7c53c24340017d6cdcace652c0b2d1de8552c2434043b4b16dace652c0a74302a150c24340dd8ce43cade652c0f5b2374250c243400dcc65feace652c0cb4d2f8c4fc243402acb6b80ade652c0bab42b3e4fc243402a583e26ade652c0e4afda464dc2434090db2f9face652c0f015dd7a4dc243409cb7fb66ace652c08bc635994cc2434073558feaaae652c06d93e57f4dc243401a805715abe652c01faee64a4ec24340e4277a85aae652c0a891f1834ec243407fa4880cabe652c0dd9e7b6a50c24340a338ec63aae652c0bfb3e2c050c2434079889004abe652c0a0d67e7c53c24340",-75.60424476,39.51805828)
T,_th=uv_transform(ANG)

def massing(s):
    s.box(-7.8,6.1,-8.1,1.8,0,0.35,mat='trim'); s.box(-0.7,9.6,1.6,11.2,0,0.35,mat='trim')
    s.walls(-7.6,0,-7.9,1.6,0,6.3)  # west brick section, 3 bays
    s.roof_gable(-7.6,0,-7.9,1.6,6.3,9.2,axis="u",over=0.35)
    s.walls(0,5.9,-5.4,1.6,0,6.3)  # east brick section, 3 bays, offset south face (footprint step)
    s.roof_gable(0,5.9,-5.4,1.6,6.3,9.0,axis="u",over=0.35)
    s.box(-0.5,5.9,1.6,3.4,0,3.2,mat='trim')  # low rear link main-to-wing
    s.roof_shed_v(-0.5,5.9,1.6,3.4,3.2,3.7,over=0.15)
    s.walls(-0.5,9.4,3.4,11.0,0,4.4,mat='trim')  # rear frame wing, pale siding, lower than main (Photo p.3); footprint wing plan ~10x7 m, not square
    s.roof_gable(-0.5,9.4,3.4,11.0,4.4,6.0,axis="u",over=0.3,gable='trim')  # shallow metal gable, ridge along long u axis (not pyramid)
    # screened porch across the west gable facade (Photo p.1), not the south front
    s.box(-9.0,-7.6,-7.6,1.3,0.3,0.55,mat='trim')  # porch deck
    s.roof_shed_u(-9.1,-7.5,-7.7,1.4,3.0,3.8,over=0.15)  # shed roof rising to gable wall
    s.seg((-8.9,-7.5),(-8.9,1.2),0.95,2.95,mat='accent')  # dark screen, west face
    s.seg((-8.9,-7.5),(-7.6,-7.5),0.95,2.95,mat='accent'); s.seg((-7.6,1.2),(-8.9,1.2),0.95,2.95,mat='accent')  # screen returns
    s.seg((-8.92,-7.5),(-8.92,1.2),0.55,0.95,mat='trim')  # skirt below screen
    for v in (-7.3,-4.6,-1.9,0.8): s.column(-8.95,v,0.55,3.0,0.08)  # screen mullions/posts
def openings(s):
    for u in (-6.3,-3.8,-1.3):  # west section south: central door
        if u==-3.8: s.win(((u-0.55,-7.9),(u+0.55,-7.9)),0.5,1.1,0.35,2.7,"door")
        else: s.win(((u-0.55,-7.9),(u+0.55,-7.9)),0.5,1.1,1.0,3.0)
    for u in (1.0,2.95,4.9):  # east section south: central door
        if u==2.95: s.win(((u-0.55,-5.4),(u+0.55,-5.4)),0.5,1.1,0.35,2.7,"door")
        else: s.win(((u-0.55,-5.4),(u+0.55,-5.4)),0.5,1.1,1.0,3.0)
    for u,v in ((-6.3,-7.9),(-1.3,-7.9),(4.9,-5.4)):  # only three 2nd-story south windows, asymmetric
        s.win(((u-0.5,v),(u+0.5,v)),0.5,1.0,3.9,5.9)
    for v in (-5.5,-3.1,-0.7):  # west gable (diapered) windows
        s.win(((-7.6,v-0.5),(-7.6,v+0.5)),0.5,1.0,1.0,3.0)
        s.win(((-7.6,v-0.45),(-7.6,v+0.45)),0.5,0.9,3.9,5.8)
    s.win(((-7.6,-3.6),(-7.6,-2.6)),0.5,0.9,6.8,8.2)  # gable attic
    for v in (-3.8,-1.9,0): s.win(((5.9,v-0.5),(5.9,v+0.5)),0.5,1.0,1.0,3.0)  # east gable
    for u in (-5,0,4): s.win(((u-0.5,1.6),(u+0.5,1.6)),0.5,1.0,1.1,3.0)  # rear main (partly behind wing)
    for v in (4.6,7.2,9.6):  # frame wing west gable face
        s.win(((-0.5,v-0.5),(-0.5,v+0.5)),0.5,1.0,1.0,2.9); s.win(((-0.5,v-0.45),(-0.5,v+0.45)),0.5,0.9,3.2,4.2)
    for u in (1.5,4.5,7.5): s.win(((u-0.5,11.0),(u+0.5,11.0)),0.5,1.0,1.0,2.9)  # wing north gable face
    s.win(((3.9,11.0),(5.1,11.0)),0.5,1.1,0.2,2.5,"door")
    for v in (4,8): s.win(((9.4,v-0.5),(9.4,v+0.5)),0.5,1.0,1.0,2.9)
def refine(s):
    s.band(-7.6,0,-7.9,1.6,3.55,3.8,mat='trim',off=0.07)  # belt course
    s.band(0,5.9,-5.4,1.6,3.55,3.8,mat='trim',off=0.07)
    s.band(-7.6,5.9,-7.9,1.6,6.0,6.3,mat='trim',off=0.08)  # eave band (approx over both sections)
    for u in (-5.5,-2.0,2.5): s.dormer(u,-6.6,"S",6.6,w=1.0,h=1.2,depth=1.2)  # dormers in Photos
    s.chimney(-7.0,-3.1,8.0,9.8,w=0.85); s.chimney(5.3,-1.9,8.0,9.6,w=0.85)
    s.chimney(4.5,7.2,5.2,6.9,w=0.7,mat='trim')  # on wing ridge
    s.rail(((-8.95,-7.4),(-8.95,1.1)),0.55,0.95,n=12)  # screened porch skirt rail, west face

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Main eave 6.3/ridge 9.2 m (2.5 story, Photos), frame wing eave 4.4/ridge 6.0 (stage-5 lowering, Photo p.3); Overture height 4.76 m below ridge, not total.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))  # wall factor so red brick reads
if __name__=="__main__":
    main()
