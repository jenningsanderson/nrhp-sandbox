#!/usr/bin/env python3
"""Mormon Church (83003496), 126 N. Marina St., Prescott.
Evidence: 1928 neo-Colonial Mormon church, rusticated native blue granite, 2 stories over partial basement, intersecting gable roofs over symmetrical T plan long axis E-W, entries flanking long axis, heavy lintels/sills, stepped arches over doors, fish-scale asbestos tile roof, boxed eaves, simulated clay tile rake/ridge, 12/12 main + 6/6 basement windows. East facade photo viewed.
MATCH: nearest 7515230f 1242m2/9.0m rejected as merged rectangle; chosen 515m2 T-shaped at 18.7m score21.3 by plan/address convergence. identity_held: merged 1242m2 nearest rejected; T-plan candidate at 18.7m chosen. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at -0.7deg from east, explicit modelled-wall ranges in build(); openings on those walls.
No procedural generator; dimensions/features hand-specified from nomination+photos."""
import math, sys
from pathlib import Path
REF="83003496"; NAME="Mormon Church"; GERS="68a9c159-44a7-4f12-924a-598854a0d591"
ANG=-0.7; EAVE=6.0; TOTAL=9.2
WALL=[0.36, 0.43, 0.53, 1]; ROOF=[0.38, 0.34, 0.3, 1]; ACCENT=[0.62, 0.34, 0.22, 1]; TEXTURE="stone"
ANCHOR=(-112.46764348,34.54289616)
FOOTPRINTS=[{'gersId': '68a9c159-44a7-4f12-924a-598854a0d591', 'version': 1, 'outline': [[-112.4676245, 34.5429671], [-112.4678478, 34.5429694], [-112.4678503, 34.5428024], [-112.4676236, 34.5428001], [-112.4676229, 34.5428423], [-112.4674871, 34.5428409], [-112.4674856, 34.5429373], [-112.467625, 34.5429388], [-112.4676245, 34.5429671]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000bc934f8fed1d5cc0e8a628f27f4541405b20e637f11d5cc047dd7305804541401f7b6242f11d5cc05c188e8c7a4541409e35898bed1d5cc0fde142797a45414015979988ed1d5cc055b142db7b4541405273034feb1d5cc0323784cf7b45414076d6b848eb1d5cc0a7a32df87e454140b0726891ed1d5cc060ddc2047f454140bc934f8fed1d5cc0e8a628f27f454140",-112.46764348,34.54289616)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W_(seg,t,w,h0,h1,kind="rect"): s.win(seg,t,w,h0,h1,kind)
    # Stage 5 fix: modest symmetrical T-plan centred in complex footprint -
    # N-S crossbar west, E-W stem east; blue-granite palette, heavy lintels/sills,
    # stepped entry arches flanking long axis.
    s.walls(-13.0,-6.0,-8.0,6.0,0,EAVE); s.roof_gable(-13.0,-6.0,-8.0,6.0,EAVE,9.0,axis='v',over=0.35)
    s.walls(-6.0,9.0,-5.5,3.5,0,EAVE); s.roof_gable(-6.0,9.0,-5.5,3.5,EAVE,9.2,axis='u',over=0.35)
    E=((9.0,-5.5),(9.0,3.5)); N=((-6.0,3.5),(9.0,3.5)); S=((9.0,-5.5),(-6.0,-5.5))
    CN=((-13.0,6.0),(-6.0,6.0)); CS=((-6.0,-8.0),(-13.0,-8.0)); CW=((-13.0,6.0),(-13.0,-8.0))
    CN2=((-13.0,6.0),(-13.0,3.5)); CS2=((-13.0,-5.5),(-13.0,-8.0))
    # east facade: paired upper window, arched vent, tall lowers, basement lights
    for t in (0.38,0.62): W_(E,t,0.95,3.9,5.8)
    W_(E,0.5,0.7,7.4,8.4,'arch')
    for t in (0.2,0.8): W_(E,t,1.05,1.3,3.5); W_(E,t,0.9,0.2,1.0)
    s.box(8.98,9.22,-4.3,2.3,5.85,6.15,mat='trim'); s.box(8.98,9.22,-4.3,2.3,3.55,3.82,mat='trim')
    # entries flanking long axis, near east end, stepped arches
    for seg,t in ((N,0.87),(S,0.13)):
        W_(seg,t,1.45,0.15,3.15,'arch')
    for v,sgn in ((3.5,1),(-5.5,-1)):
        for i,(hw,hh) in enumerate(((1.05,3.3),(0.85,3.62),(0.6,3.92))):
            s.box(6.9-hw,6.9+hw,v+sgn*0.02,v+sgn*0.24,hh,hh+0.3,mat='trim')
        s.box(5.95,7.85,v+sgn*0.02,v+sgn*0.3,0,0.18,mat='trim')
    # tall 12/12 windows + basement 6/6 on long walls, heavy lintel/sill boxes
    for seg in (N,S):
        for t in (0.18,0.42,0.66):
            W_(seg,t,1.15,1.55,4.7); W_(seg,t,0.95,0.2,1.05)
    for u in (-3.3,0.3,3.9):
        for v,sgn in ((3.5,1),(-5.5,-1)):
            s.box(u-0.78,u+0.78,v+sgn*0.02,v+sgn*0.22,4.72,5.0,mat='trim')
            s.box(u-0.72,u+0.72,v+sgn*0.02,v+sgn*0.2,1.28,1.52,mat='trim')
    for seg in (CN,CS):
        for t in (0.3,0.7): W_(seg,t,1.1,1.55,4.7); W_(seg,t,0.9,0.2,1.05)
    for t in (0.22,0.5,0.78): W_(CW,t,1.1,1.55,4.7); W_(CW,t,0.9,0.2,1.05)
    s.band(-13.0,-6.0,-8.0,6.0,5.65,6.0,mat='trim',off=0.1)
    s.band(-6.0,9.0,-5.5,3.5,5.65,6.0,mat='trim',off=0.1)
    s.band(-13.0,-6.0,-8.0,6.0,0,0.55,mat='accent',off=0.06); s.band(-6.0,9.0,-5.5,3.5,0,0.55,mat='accent',off=0.06)
    # simulated clay-tile ridge/rake accents
    s.box(-6.0,9.0,-1.25,-0.75,9.05,9.32,mat='accent')
    s.box(-9.75,-9.25,-8.0,6.0,8.85,9.12,mat='accent')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.0m/total 9.2m from nomination storeys/form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
