#!/usr/bin/env python3
"""Collison House (21 N. Walnut St., Christiana Hundred, Newport).
Evidence: NPS Text Sec.7 + Photos viewed in cache-NC34. Sec.7: ca.1885 Second Empire/Eastlake, 2.5-story mansard-roofed frame dwelling facing east, essentially square, three bays wide by three deep, German siding, parged brick foundation, bracketed cornice, steep asphalt mansard with gabled Eastlake dormers. East facade symmetrical: transomed central entrance, small pedimented portico on chamfered posts, narrow 2/2 windows, louvered shutters ground floor, three 2/2 second-story windows. North: outer-bay windows+dormers, irregular central bay (shifted window, secondary entrance with hood, blank second story), brick interior chimney above mansard. South: two-story three-sided projecting bay (eastern section, narrow 1/1) + paired 2/2 west, two broad gabled dormers. West rear: three irregular bays, one-story hip-roofed enclosed porch across center+south bays. Photos pp.1 (east facade),3 (from southwest) viewed; pp.2,4 captions.
MATCH: Top candidate kept (score>=34): exact name, 4.8 m, 144.0 m2. Footprint main block u-7.1..5.3/v-3.8..7.7 (ANG 5 deg, u east) with south bay protrusion u-2.7..2.3 to v-5.0; bay reads centred-east in footprint vs 'eastern section' in text — modelled where footprint puts it, flagged. West enclosed porch restored just outside footprint west edge per Sec.7/Photo p.3.
Frame u at 5 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above. Status held, pending independent judge."""
import math, sys
from pathlib import Path
REF="93000635"; NAME="Collison House"; GERS="293c812d-0074-40f2-9946-459036d9e053"
ANG=5; EAVE=6.6; TOTAL=10.3
WALL=[0.92, 0.90, 0.85, 1]; ROOF=[0.18, 0.18, 0.20, 1]; ACCENT=[0.08, 0.09, 0.10, 1]; TEXTURE="clapboard"
ANCHOR=(-75.60743384444444, 39.7147214)
FOOTPRINTS=[
 {'gersId': '293c812d-0074-40f2-9946-459036d9e053', 'version': 2, 'outline': [[-75.6073845, 39.7147953], [-75.6075267, 39.714785], [-75.6075106, 39.7146829], [-75.607461, 39.714685], [-75.6074435, 39.7146757], [-75.6074221, 39.7146777], [-75.6074046, 39.7146963], [-75.6073671, 39.7146994], [-75.6073845, 39.7147953]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("010300000001000000090000003ae63c63dfe652c0d16a92697edb434098fcaab7e1e652c0ef552b137edb43404bbe2374e1e652c05641b1ba7adb43401c261aa4e0e652c08cf84ecc7adb4340bdaab35ae0e652c07a5f4b7e7adb43408797f100e0e652c01b57128f7adb4340281c8bb7dfe652c03e89192b7bdb4340a6ca411adfe652c044bc1a457bdb43403ae63c63dfe652c0d16a92697edb4340",-75.60743384444444,39.7147214)
T,_th=uv_transform(ANG)

def frustum(s,u0,u1,v0,v1,h0,inset,h1):
    a,b,c,dd=u0+inset,u1-inset,v0+inset,v1-inset
    s.B.roof_quad('roof',(s.T(u0,v0),h0),(s.T(u1,v0),h0),(s.T(b,c),h1),(s.T(a,c),h1))
    s.B.roof_quad('roof',(s.T(u1,v1),h0),(s.T(u0,v1),h0),(s.T(a,dd),h1),(s.T(b,dd),h1))
    s.B.roof_quad('roof',(s.T(u1,v0),h0),(s.T(u1,v1),h0),(s.T(b,dd),h1),(s.T(b,c),h1))
    s.B.roof_quad('roof',(s.T(u0,v1),h0),(s.T(u0,v0),h0),(s.T(a,c),h1),(s.T(a,dd),h1))
    s.box(a,b,c,dd,h1-0.05,h1+0.08,mat='roof')
def massing(s):
    s.box(-7.3,5.5,-4.0,7.9,0,0.5,mat='trim')  # parged brick foundation plinth
    s.walls(-7.1,5.3,-3.8,7.7,0.3,6.6)  # square two-story main block
    s.prism([(-2.7,-3.7),(-1.3,-5.0),(0.6,-4.9),(2.3,-3.0),(2.3,-3.7)],0.3,6.6)  # south three-sided bay
    frustum(s,-7.35,5.55,-4.05,7.95,6.6,1.3,9.3)  # steep mansard
    frustum(s,-6.05,4.25,-2.75,6.65,9.3,1.8,10.0)  # shallow mansard cap
    s.walls(-8.35,-7.1,-3.5,2.6,0,2.7)  # west enclosed porch (outside footprint, Sec.7)
    s.roof_hip(-8.35,-7.1,-3.5,2.6,2.7,3.55,0.7,over=0.2)
def openings(s):
    E=((5.3,-3.8),(5.3,7.7)); N=((-7.1,7.7),(5.3,7.7)); S=((5.3,-3.8),(-7.1,-3.8)); W=((-7.1,7.7),(-7.1,-3.8))
    for t in (0.24,0.76): s.win(E,t,0.95,1.0,2.95)  # east ground 2/2 flanking door
    s.win(E,0.5,1.1,0.5,2.95,"door")
    for t in (0.24,0.5,0.76): s.win(E,t,0.95,3.95,5.95)  # east second story
    for t in (0.17,0.84):
        s.win(N,t,0.95,1.0,2.95); s.win(N,t,0.95,3.95,5.95)  # north outer bays
    s.win(N,0.42,0.95,1.0,2.95); s.win(N,0.60,1.0,0.5,2.95,"door")  # north irregular centre; blank above
    for t in (0.83,0.93): s.win(S,t,0.9,1.0,2.95); s.win(S,t,0.9,3.95,5.95)  # south paired west section
    s.win(((-1.3,-5.0),(0.6,-4.9)),0.5,0.8,1.0,2.95); s.win(((-1.3,-5.0),(0.6,-4.9)),0.5,0.8,3.95,5.95)  # bay front
    s.win(((-2.7,-3.7),(-1.3,-5.0)),0.5,0.65,1.0,2.95); s.win(((0.6,-4.9),(2.3,-3.0)),0.5,0.65,1.0,2.95)  # bay sides
    for t in (0.2,0.5,0.82): s.win(W,t,0.9,3.95,5.95)  # west rear second story
    s.win(W,0.18,0.9,1.0,2.95)
    for v in (-1.05,4.95):  # east dormers
        s.dormer(4.85,v,'E',7.0,w=1.05,h=1.55,depth=1.5)
    for u in (-5.0,3.2): s.dormer(u,7.25,'N',7.0,w=1.05,h=1.55,depth=1.5)  # north dormers
    for u in (-4.6,0.6): s.dormer(u,-3.35,'S',7.0,w=1.6,h=1.55,depth=1.5)  # south broad dormers
    for v in (0.4,3.6): s.dormer(-6.65,v,'W',7.0,w=1.05,h=1.55,depth=1.5)  # west dormers inferred
def refine(s):
    s.band(-7.1,5.3,-3.8,7.7,6.3,6.62,mat='trim',off=0.14)  # bracketed cornice
    s.brackets(((5.3,-3.8),(5.3,7.7)),6.3,n=10); s.brackets(((-7.1,7.7),(5.3,7.7)),6.3,n=10)
    for v in (-2.15,3.85):  # east ground shutters (dark)
        s.box(5.3,5.42,v-0.25,v+0.25,1.0,2.95,mat='accent'); s.box(5.3,5.42,v+1.35,v+1.85,1.0,2.95,mat='accent')
    s.roof_gable(5.3,7.05,0.65,3.35,3.25,4.0,axis="u",over=0.15)  # pedimented portico
    s.column(6.8,0.9,0.4,3.25,0.09); s.column(6.8,3.1,0.4,3.25,0.09)
    s.steps(((5.3,-3.8),(5.3,7.7)),0.5,w=2.0,top=0.5,n=2)
    s.chimney(1.6,5.9,8.4,10.3,w=0.85,mat='roof')  # brick interior chimney, north slope

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Cornice/eave 6.6 m (two stories; Overture height 6.67 m agrees), mansard top 10.0 m, brick chimney 10.3 m, from Sec.7 storey count + Photos pp.1,3 proportions.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
