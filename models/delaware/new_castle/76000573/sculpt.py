#!/usr/bin/env python3
"""Academy of Newark (Main and Academy Sts., Newark).
Evidence: Section 7: 'original portions ... are now the east and west wings. A later connection created the present facade'; western building 1841, eastern 1842, middle 1872; 'principal structure, on the west, is three stories high over an English basement. It is four bays wide, with four interior end chimneys. The low-pitched roof supports a square two-level enclosed cupola'; 'portico in the western portion is two bays wide, supported by fluted columns'; 'central three-bay, three-story section features segmental-arched windows'; eastern building 'three stories high over an English basement, three bays wide', no portico. Photo p.1 viewed: raised portico with broad steps, white square cupola, chimneys, segmental-arched centre/east windows. Academy Square park itself not modelled.
MATCH: Top candidate chosen: Overture name 'Academy Building', score 50.4, dist 3.2 m, area 351.2 m2. Identity confident. Footprint is one merged outline for the three joined sections (west+centre deeper south, east shallower); decomposed west/centre/east by the documented 4+3+3 bays. Photo suggests centre/east front slightly recessed, footprint north front is straight - footprint followed, flagged.
Frame u at 0 deg from east, v 90 deg CCW; anchor = footprint ring vertex-mean, never the NRHP point. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="76000573"; NAME="Academy of Newark"; GERS="dea38ec9-80f3-45c4-ae3b-99e055ef67e3"
ANG=0; EAVE=11.6; TOTAL=15.6
WALL=[0.5, 0.28, 0.22, 1]; ROOF=[0.32, 0.33, 0.36, 1]; ACCENT=[0.15, 0.19, 0.25, 1]; TEXTURE="brick"
ANCHOR=(-75.74909936666667, 39.68289624444444)
FOOTPRINTS=[
 {'gersId': 'dea38ec9-80f3-45c4-ae3b-99e055ef67e3', 'version': 2, 'outline': [[-75.7491738, 39.6829536], [-75.7492568, 39.6829539], [-75.7492574, 39.6828398], [-75.7491799, 39.6828396], [-75.7490174, 39.6828391], [-75.7490173, 39.682867], [-75.7489092, 39.6828667], [-75.7489087, 39.6829529], [-75.7491738, 39.6829536]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("010300000001000000090000004881aa76f2ef52c0bd5708066bd743408f13cbd2f3ef52c07c968c086bd743404e524fd5f3ef52c01fb4684b67d7434084544090f2ef52c0f534bb4967d74340a348ade6efef52c00d77894567d74340d9e841e6efef52c04242942f68d743401b6bda20eeef52c08303102d68d74340278cc11eeeef52c0ab1a29006bd743404881aa76f2ef52c0bd5708066bd74340",-75.74909936666667,39.68289624444444)
T,_th=uv_transform(ANG)

def massing(s):
    s.box(-13.7,16.5,-6.5,6.6,0,0.4,mat='trim')
    # west block is the principal structure (Photo p.1): taller eave than the
    # later centre/east sections, and a genuinely low-pitched roof so the
    # cupola stands clear of it instead of being swallowed by hip slopes
    s.walls(-13.5,-3.5,-6.3,6.4,0,11.6); s.roof_hip(-13.5,-3.5,-6.3,6.4,11.6,12.5,inset=3.4,over=0.35)
    s.walls(-3.5,6.0,-6.3,6.4,0,10.2); s.roof_hip(-3.5,6.0,-6.3,6.4,10.2,11.3,inset=3.4,over=0.35)
    s.walls(6.0,16.3,-3.3,6.3,0,10.2); s.roof_hip(6.0,16.3,-3.3,6.3,10.2,11.2,inset=3.2,over=0.35)
    # square TWO-level white cupola (Section 7, Photo p.1): large lower level
    # with one tall window per face, wide cornice, low pyramid skirt, then a
    # smaller set-back upper level under a flat cornice cap
    s.box(-10.7,-6.3,-2.2,2.2,12.0,14.0,mat='trim')
    s.box(-11.0,-6.0,-2.5,2.5,14.0,14.22,mat='trim')
    s.pyramid(-8.5,0,2.45,2.45,14.22,14.6,mat='trim')
    s.box(-9.7,-7.3,-1.2,1.2,14.4,15.35,mat='trim')
    s.box(-9.95,-7.05,-1.45,1.45,15.35,15.6,mat='trim')

def openings(s):
    for u in (-12.2,-9.7,-7.2,-4.7):
        s.win(((u-0.8,6.4),(u+0.8,6.4)),0.5,1.05,0.35,1.55,"arch")
        s.win(((u-0.8,6.4),(u+0.8,6.4)),0.5,1.15,5.0,7.3); s.win(((u-0.8,6.4),(u+0.8,6.4)),0.5,1.05,8.1,10.15)
    for u in (-12.2,-4.7): s.win(((u-0.8,6.4),(u+0.8,6.4)),0.5,1.2,2.2,4.5)
    s.win(((-9.3,6.4),(-7.6,6.4)),0.5,1.6,1.35,4.45,"door")
    for u in (-1.8,1.2,4.2):
        for h0,h1 in ((0.4,1.7),(2.3,4.6),(5.1,7.3),(7.9,9.7)): s.win(((u-0.85,6.4),(u+0.85,6.4)),0.5,1.2,h0,h1,"arch")
    for u in (8.0,11.2,14.4):
        for h0,h1 in ((0.4,1.6),(2.3,4.6),(5.1,7.3),(7.9,9.7)): s.win(((u-0.85,6.3),(u+0.85,6.3)),0.5,1.15,h0,h1,"arch")
    for v in (-3.6,0.0,3.6):
        for h0,h1 in ((2.3,4.6),(5.1,7.3),(8.1,10.15)): s.win(((-13.5,v+0.8),(-13.5,v-0.8)),0.5,1.1,h0,h1)
        for h0,h1 in ((2.3,4.6),(5.1,7.3),(7.9,9.7)): s.win(((16.3,v-0.8),(16.3,v+0.8)),0.5,1.1,h0,h1)
    for u in (-11,-7):
        for h0,h1 in ((2.3,4.6),(5.1,7.3),(8.1,10.15)): s.win(((u+0.8,-6.3),(u-0.8,-6.3)),0.5,1.1,h0,h1)
    for u in (-1,3,9,13):
        for h0,h1 in ((2.3,4.6),(5.1,7.3),(7.9,9.7)): s.win(((u+0.8,-6.3 if u<6 else -3.3),(u-0.8,-6.3 if u<6 else -3.3)),0.5,1.1,h0,h1)
    s.win(((-9.0,2.2),(-8.0,2.2)),0.5,0.95,12.55,13.75); s.win(((-8.0,-2.2),(-9.0,-2.2)),0.5,0.95,12.55,13.75)
    s.win(((-10.7,-0.5),(-10.7,0.5)),0.5,0.95,12.55,13.75); s.win(((-6.3,0.5),(-6.3,-0.5)),0.5,0.95,12.55,13.75)
    s.win(((-8.9,1.2),(-8.1,1.2)),0.5,0.7,14.62,15.22); s.win(((-8.1,-1.2),(-8.9,-1.2)),0.5,0.7,14.62,15.22)
    s.win(((-9.7,-0.4),(-9.7,0.4)),0.5,0.7,14.62,15.22); s.win(((-7.3,0.4),(-7.3,-0.4)),0.5,0.7,14.62,15.22)

def refine(s):
    s.band(-13.5,-3.5,-6.3,6.4,11.1,11.6,mat='wall',off=0.13)
    s.band(-3.5,6.0,-6.3,6.4,9.8,10.2,mat='wall',off=0.13); s.band(6.0,16.3,-3.3,6.3,9.8,10.2,mat='wall',off=0.13)
    for u,v in ((-12.9,-4.2),(-12.9,4.2),(-4.1,-4.2),(-4.1,4.2)): s.chimney(u,v,11.2,13.5,w=0.95)
    # two-bay west portico, raised main floor, broad steps (Photo p.1)
    s.box(-11.0,-6.0,6.4,8.6,1.15,1.4,mat='trim'); s.box(-11.2,-5.8,6.3,8.85,4.75,5.05,mat='trim')
    for u in (-10.6,-9.1,-7.6,-6.4): s.column(u,8.45,1.4,4.75,0.17)
    s.steps(((-10.2,8.6),(-6.8,8.6)),0.5,w=3.4,top=1.25,n=5)

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Three stories over English basement, west eave 11.6 m over lower centre/east eaves 10.2 m, low west roof 12.5 m, square two-level cupola to 15.6 m from Photo p.1; Overture height 7.96 m is below the three-story eave in the photo, not used.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
