#!/usr/bin/env python3
"""Compton Park Apartments (610-650 N. Walnut Street, Wilmington).
Evidence: 1967-68 Modern garden-apartment complex, five 3-story brick+stucco
buildings (55 units); matched footprint is ONE building (northernmost,
650 N. Walnut, Type B elongated). Long elevations 7 bays symmetrical:
center entrance bay (glass door+sidelights, raised on concrete steps,
brick spandrel+window+stucco band above), flanking stucco-framed recessed
patio/balcony bays (black railings, sliding doors in stucco-inset brick
back walls), outermost bedroom window stacks with stucco spandrels framed
by brick fins rising above roofline. Narrow elevations 2 bays; 650 W end
has paired windows, other end blank. Flat roof, stucco bulkheads/coping.
Other four contributing buildings have separate GERS footprints and are
NOT modelled here - flagged.
MATCH: top candidate point-in-footprint score 90, 384.4 m2, floors 3;
ML outline notches on NE side are balcony/fin noise, model rectangular
inside outline. Long axis NE-SW (u), entrances both long faces.
Frame u at 64.3 deg from east; anchor = footprint ring vertex-mean,
never the NRHP point. Bespoke, no procedural generator."""
import math, sys
from pathlib import Path
REF="100010936"; NAME="Compton Park Apartments"; GERS="0ebcf858-5db9-4bc7-82ce-4195fc906ba1"
ANG=64.3; EAVE=9.6; TOTAL=9.9
WALL=[0.5,0.32,0.26,1]; ROOF=[0.5,0.48,0.45,1]; ACCENT=[0.82,0.68,0.52,1]; TEXTURE="brick"
ANCHOR=(-75.54662932, 39.74094926)
FOOTPRINTS=[
 {'gersId': '0ebcf858-5db9-4bc7-82ce-4195fc906ba1', 'version': 1, 'outline': [[-75.5464485, 39.7409758], [-75.5465968, 39.7410333], [-75.5466086, 39.7410158], [-75.5466234, 39.7410199], [-75.5466321, 39.7410049], [-75.5466455, 39.7410075], [-75.5467246, 39.7408982], [-75.5467139, 39.7408935], [-75.5467357, 39.7408537], [-75.5465641, 39.74079], [-75.5464485, 39.7409758]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000b000000b01c2103f9e252c05010864bd8de43404a062571fbe252c09c5fde2ddade4340972da3a2fbe252c0de68119bd9de43409d8eb6e0fbe252c0b41776bdd9de4340671c3405fce252c07fd6a13fd9de43405b40683dfce252c09d4b7155d9de4340cc3a2d89fde252c0275591c0d5de434031314c5cfde252c0d4282499d5de434090c3bbb7fde252c0704f464bd4de4340bbaafde7fae252c0179aeb34d2de4340b01c2103f9e252c05010864bd8de4340",-75.54662932,39.74094926)
T,_th=uv_transform(ANG)

def massing(s):
    # Type B block (650 N. Walnut), segmented so the patio/balcony bays are
    # genuinely recessed 1.7 m behind the outer face (Photos 15-16): full-depth
    # outer window towers + centre bay, shallower balcony-bay cores between.
    # Segment end walls form the recess cheeks.
    for u0,u1 in ((-13.2,-8.3),(-4.2,0.3),(4.4,9.3)):
        s.walls(u0,u1,-12.4,1.0,0,9.6)
    for u0,u1 in ((-8.3,-4.2),(0.3,4.4)):                   # recessed balcony bays
        s.walls(u0,u1,-10.7,-0.7,0,9.6)
    s.box(-13.3,9.4,-12.5,1.1,9.6,9.82,mat="roof")          # flat roof / parapet cap
def openings(s):
    C=-1.95
    for v,vb in ((1.0,-0.7),(-12.4,-10.7)):                 # outer face, recessed back wall
        s.win(((C-1.0,v),(C+1.0,v)),0.5,1.9,1.25,3.65,mat="roof")   # center entrance
        s.win(((C-0.55,v),(C+0.55,v)),0.5,1.05,4.6,6.3,mat="roof")  # stair window above
        for du in (-4.3,4.3):                               # balcony sliding doors on recessed back wall, 3 floors
            for h0 in (0.45,3.65,6.85):
                s.win(((C+du-1.15,vb),(C+du+1.15,vb)),0.5,2.2,h0,h0+2.25,mat="roof")
        for du in (-8.6,8.6):                               # outer bedroom window stacks
            for h0 in (0.9,4.1,7.3):
                s.win(((C+du-0.85,v),(C+du+0.85,v)),0.5,1.65,h0,h0+1.75,mat="roof")
    for v in (-9.2,-2.2):                                   # W narrow end paired windows
        for h0 in (0.9,4.1,7.3):
            s.win(((-13.2,v-0.75),(-13.2,v+0.75)),0.5,1.45,h0,h0+1.75,mat="roof")
def refine(s):
    C=-1.95
    for sgn,v in ((1,1.0),(-1,-12.4)):
        vb=v-sgn*1.7                                        # recessed back wall
        for du in (-4.3,4.3):                               # stucco recess cheeks/back + slabs/rails at outer plane
            s.box(C+du-2.05,C+du-1.8,vb,v,0.2,9.55,mat="accent")
            s.box(C+du+1.8,C+du+2.05,vb,v,0.2,9.55,mat="accent")
            s.box(C+du-1.85,C+du+1.85,vb,vb+sgn*0.06,0.2,9.3,mat="accent")  # stucco back wall
            s.box(C+du-2.05,C+du+2.05,vb,v,9.3,9.6,mat="accent")             # recess soffit/head
            s.box(C+du-1.85,C+du+1.85,vb,v+sgn*0.08,0.18,0.4,mat="trim")     # ground patio slab
            for h in (3.45,6.65):
                s.box(C+du-1.85,C+du+1.85,vb,v+sgn*0.08,h,h+0.22,mat="trim")
                s.rail(((C+du-1.85,v),(C+du+1.85,v)),h+0.22,h+1.15,n=11)
        for du in (-8.6,8.6):                               # brick fins + stucco spandrels
            for f in (-1.25,1.25):
                s.box(C+du+f-0.42,C+du+f+0.42,v,v+sgn*0.85,0,10.15,mat="wall")
            for h in (2.75,5.95):
                s.box(C+du-1.0,C+du+1.0,v,v+sgn*0.18,h,h+1.25,mat="accent")
            s.box(C+du-1.35,C+du+1.35,v,v+sgn*0.8,9.35,9.75,mat="accent")  # stucco bulkhead
        s.box(C-1.5,C+1.5,v,v+sgn*0.2,3.8,4.45,mat="wall")  # brick spandrel over entrance
        s.box(C-1.5,C+1.5,v,v+sgn*0.2,6.45,9.6,mat="accent")  # stucco band above
        s.steps(((C-1.3,v+sgn*0.15),(C+1.3,v+sgn*0.15)),0.5,w=2.6,top=1.25,n=6)
        for du in (-1.35,1.35):                             # entrance stair railings (Photos 15-16)
            s.rail(((C+du,v+sgn*0.2),(C+du,v+sgn*2.2)),0.35,1.3,n=7)

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Three-story Type B building eave 9.6 m, parapet 9.9; Overture floors=3 confirms. Modelled building is northernmost of five (650 N. Walnut, Photo 15-16).",photo_credit="NRHP nomination form (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
