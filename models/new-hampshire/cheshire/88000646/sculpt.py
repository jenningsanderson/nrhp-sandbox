#!/usr/bin/env python3
"""Todd Block (88000646), 27--31 Main St., Hinsdale.
Evidence read/viewed: NPS Section 7 (detailed) + Photos 1,3 (south facade, SE view). Todd Block 1862: rectangular 2-story Second Empire commercial block 39x56ft, concave mansard slate roof, pedimental dormers (3 facade, 4 each side), full 2-story south porch turned posts/brackets, 5-bay facade, storefronts flanking center entry, 2/2 sash, corner pilasters, olive-brown on ochre with Chinese-red details; IOOF Hall 1895 3-story gabled 96x42ft attached rear (north) with Queen Anne 2nd-story east porch - outside chosen footprint fragment, not modelled.
MATCH: CONFIDENT identity, FRAGMENT footprint identity_held: a3af3eab point-in-footprint score90.0 dist0, but 101.4m2 ML fragment (8.8x11.8m) vs documented 39x56ft front block + 96x42ft IOOF Hall; no candidate covers complex. Modelled front block compressed into fragment, IOOF Hall omitted, flagged.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 0deg from east.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="88000646"; NAME='Todd Block'; GERS="a3af3eab-d4b6-4d3a-8945-aec29f451be9"
ANG=0; EAVE=7.0; TOTAL=10.4
WALL=[0.62, 0.55, 0.38, 1]; ROOF=[0.38, 0.38, 0.4, 1]; ACCENT=[0.55, 0.22, 0.18, 1]; TEXTURE="clapboard"
ANCHOR=(-72.49201224000001, 42.78682704)
FOOTPRINTS=[
 {'gersId': 'a3af3eab-d4b6-4d3a-8945-aec29f451be9', 'version': 4, 'outline': [[-72.4920534, 42.7867836], [-72.4919462, 42.786786], [-72.4919505, 42.7868922], [-72.4920577, 42.7868898], [-72.4920534, 42.7867836]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000ae388bcd7d1f52c0bb833353b56445400e19ea0b7c1f52c0af795567b56445400e30f31d7c1f52c01e3d34e2b8644540ae4f94df7d1f52c02a4712ceb8644540ae388bcd7d1f52c0bb833353b5644540",-72.49201224000001,42.78682704)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-3.5,5.2,-3.0,7.0,0,7.0)
    # Stage-5: CONCAVE mansard (was hip): near-vertical lower stage flattening
    # upward, flat cap. Profile (height, inset from wall plane).
    prof=[(7.0,-0.35),(8.2,0.30),(9.4,0.85),(10.4,2.05)]
    def rect_at(ins): return [(-3.5+ins,-3.0+ins),(5.2-ins,-3.0+ins),(5.2-ins,7.0-ins),(-3.5+ins,7.0-ins)]
    for (h0,i0),(h1,i1) in zip(prof,prof[1:]):
        a,b=rect_at(i0),rect_at(i1)
        for k in range(4):
            s.B.roof_quad('roof',(s.T(*a[k]),h0),(s.T(*a[(k+1)%4]),h0),(s.T(*b[(k+1)%4]),h1),(s.T(*b[k]),h1))
    s.box(-1.45,3.15,-0.95,4.95,10.25,10.42,mat='roof')
    F=((-3.5,-3.0),(5.2,-3.0)); E=((5.2,-3.0),(5.2,7.0)); W=((-3.5,7.0),(-3.5,-3.0))
    for t in (0.14,0.32,0.5,0.68,0.86): s.win(F,t,1.0,4.3,6.3)
    for t in (0.2,0.8): s.win(F,t,2.6,0.7,3.3)
    s.win(F,0.5,1.15,0.15,2.9,'door')
    for t in (0.18,0.42,0.66,0.9): s.win(E,t,0.95,1.1,2.9); s.win(E,t,0.95,4.3,6.3); s.win(W,t,0.95,1.1,2.9); s.win(W,t,0.95,4.3,6.3)
    # Pedimental dormers: documented 3 facade / 4 each side (was 3/3/3)
    for u in (-2.2,0.85,3.9): s.dormer(u,-2.9,'S',7.4,w=1.15,h=1.7,depth=1.25)
    for v in (-1.6,0.8,3.2,5.6): s.dormer(4.85,v,'E',7.4,w=1.05,h=1.6,depth=1.2); s.dormer(-3.15,v,'W',7.4,w=1.05,h=1.6,depth=1.2)
    # two-story south porch
    s.box(-3.6,5.3,-4.75,-3.0,3.35,3.55,mat='trim'); s.box(-3.6,5.3,-4.75,-3.0,6.75,6.95,mat='trim')
    for u in (-3.3,-1.2,0.85,2.9,5.0):
        s.column(u,-4.55,0,3.35,0.1); s.column(u,-4.55,3.55,6.75,0.1)
    s.rail(((-3.3,-4.55),(5.0,-4.55)),3.6,4.55,n=16)
    s.steps(((-3.5,-4.75),(5.2,-4.75)),0.5,w=2.0,top=0.45,n=3)
    s.band(-3.5,5.2,-3.0,7.0,6.65,7.0,mat='accent',off=0.12)
    s.brackets(((-3.5,-3.35),(5.2,-3.35)),6.65,n=10)
    for u in (-3.5,5.2): s.box(u-0.22,u+0.22,-3.2,-2.8,0,7.0,mat='trim')
    s.chimney(0.2,3.6,9.6,11.4,0.75,mat='accent'); s.chimney(2.6,1.2,9.2,11.0,0.75,mat='accent')
    s.band(-3.5,5.2,-3.0,7.0,0,0.5,mat='accent',off=0.05)
    # Stage-5: attached 3-story IOOF Hall to rear (north), documented
    # 96x42ft compressed to fragment scale; beyond fragment footprint.
    s.walls(-3.0,4.7,7.0,19.0,0,8.5)
    s.roof_gable(-3.0,4.7,7.0,19.0,8.5,11.5,axis='v',over=0.35)
    for seg in (((4.7,7.0),(4.7,19.0)),((-3.0,19.0),(-3.0,7.0))):
        for t in (0.2,0.5,0.8):
            s.win(seg,t,0.95,1.2,3.2); s.win(seg,t,0.95,4.2,6.2); s.win(seg,t,0.95,6.9,8.2)
    s.win(((-3.0,19.0),(4.7,19.0)),0.5,1.1,0.15,2.9,'door')
    s.win(((-3.0,19.0),(4.7,19.0)),0.5,0.9,9.2,10.6)
    # Queen Anne 2nd-story east porch
    s.box(4.7,6.1,9.5,14.5,6.6,6.85,mat='trim'); s.box(4.7,6.1,9.5,14.5,3.4,3.6,mat='trim')
    for v in (9.8,12.0,14.2): s.column(5.9,v,3.6,6.6,0.09)
    s.rail(((5.9,9.8),(5.9,14.2)),3.65,4.55,n=10)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.0m/total 10.4m from nomination form + photo proportion; Overture height not relied on.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
