#!/usr/bin/env python3
"""Edens House (86002150), 1015 N. Cactus St., Cottonwood.
Evidence: 1928 Edens House, Spanish Colonial Revival 1 story 35x25ft, flat roof, stepped parapet with tile overhang, 1/1 wood double-hung, central wood entry, open porch closed rail with flanking arches, flat porch roof parapet tile overhang, brick assumed. Photo in form viewed (rotated).
MATCH: score90 point-in, 160.8m2. identity confident point-in; footprint deeper than 35x25ft form, porch/front side inferred south. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at -1.4deg from east, explicit modelled-wall ranges in build(); openings on those walls.
No procedural generator; dimensions/features hand-specified from nomination+photos."""
import math, sys
from pathlib import Path
REF="86002150"; NAME="Edens House"; GERS="69a8a752-7292-452c-9382-140d8ebf4f28"
ANG=-1.4; EAVE=4.2; TOTAL=5.18
WALL=[0.62, 0.36, 0.28, 1]; ROOF=[0.4, 0.34, 0.3, 1]; ACCENT=[0.62, 0.32, 0.22, 1]; TEXTURE="brick"
ANCHOR=(-112.0279643,34.74831594)
FOOTPRINTS=[{'gersId': '69a8a752-7292-452c-9382-140d8ebf4f28', 'version': 1, 'outline': [[-112.0278813, 34.7482839], [-112.0278791, 34.7483597], [-112.0280888, 34.748364], [-112.028091, 34.7482882], [-112.0278813, 34.7482839]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000e1eaa5cec8015cc0c94f4fc4c75f41407caf6bc5c8015cc07b922a40ca5f41409258f734cc015cc07bc03c64ca5f4140f793313ecc015cc0c97d61e8c75f4140e1eaa5cec8015cc0c94f4fc4c75f4140",-112.0279643,34.74831594)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W_(seg,t,w,h0,h1,kind="rect"): s.win(seg,t,w,h0,h1,kind)
    # Stage 5 fix: documented 35x25ft (10.7x7.6m) house centred in elongated
    # footprint; entry centred on porch; brick palette per nomination assumption.
    # main block u -7.25..3.45 (10.7m, centre -1.9), v -2.0..4.6; porch south
    s.walls(-7.25,3.45,-2.0,4.6,0,EAVE); s.box(-7.2,3.4,-1.95,4.55,EAVE,4.5,mat='trim')
    s.band(-7.25,3.45,-2.0,4.6,4.1,4.55,mat='accent',off=0.14)  # tile-overhang parapet band
    # centred open porch, closed rail, flanking arches
    s.box(-4.9,1.1,-4.3,-2.0,0,0.35,mat='trim'); s.box(-5.1,1.3,-4.5,-2.0,3.3,3.65,mat='accent')
    for u in (-4.65,-3.15,-0.65,0.85): s.box(u-0.26,u+0.26,-4.35,-3.85,0.35,3.3,mat='wall')
    s.rail(((-4.9,-4.3),(1.1,-4.3)),0.35,1.15,n=10)
    S=((3.45,-2.0),(-7.25,-2.0)); N=((-7.25,4.6),(3.45,4.6)); E=((3.45,-2.0),(3.45,4.6)); Wd=((-7.25,4.6),(-7.25,-2.0))
    W_(S,0.5,1.25,0.35,2.9,'door')  # central entry, porch centre u=-1.9
    for t in (0.13,0.87): W_(S,t,1.0,1.1,3.0)
    for t in (0.18,0.5,0.82): W_(N,t,1.0,1.1,3.0)
    for t in (0.3,0.7): W_(E,t,1.0,1.1,3.0); W_(Wd,t,1.0,1.1,3.0)
    for seg in (((-4.65,-4.1),(-3.15,-4.1)),((-0.65,-4.1),(0.85,-4.1))): W_(seg,0.5,1.15,0.9,3.1,'arch')
    # stepped parapet: centre step over entry + corner steps, tile caps
    s.box(-3.5,-0.3,-2.25,-1.95,4.55,5.05,mat='wall'); s.box(-3.55,-0.25,-2.3,-1.9,5.0,5.18,mat='accent')
    s.box(-3.5,-0.3,4.55,4.85,4.55,5.05,mat='wall'); s.box(-3.55,-0.25,4.5,4.9,5.0,5.18,mat='accent')
    for u in (-6.6,2.8):
        s.box(u-0.7,u+0.7,-2.25,-1.95,4.55,4.9,mat='wall')
    s.steps(S,0.5,w=2.0,top=0.35,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.2m/total 5.18m from nomination storeys/form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
