#!/usr/bin/env python3
"""Warren's Mill (NW of Millsboro on DE 326, Millsboro).
Evidence: NPS Text Section 7 + Photos pp.1-16 viewed (exterior pp.1,3,5; rafters/turbine interior). Warren's Mill c.1910-18, head of Betts Pond on SR326: large rectangular frame structure, two full stories + basement on poured concrete, gambrel roof (only known gambrel mill in lower Delaware), clapboard, two large vertical-board doors on facade + one on end, rear upper double door + enclosed cellarway below, many irregular 6/6 windows front/rear, each end four 6/6 + two 6-pane stationary above, shed-roofed dormers in steep gambrel, composition shingle, exposed eaves, simple trim. South-end shed (frame, clapboard, gable) and rear perpendicular gambrel stable (vertical board below, clapboard above, two stalls + hay loft) included in nominated area.
MATCH: top candidate point-in-footprint score 90, 245 m2, class house; footprint is a merged complex (mill + shed + stable read into its two offset blocks), oversize vs mill alone. Neighbour houses e4387f72/8b9a24f6 rejected by distance. Identity assumptive; sub-volume split inferred. Anchor unverified.
Frame u at 0 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="78000923"; NAME="Warren's Mill"; GERS="4d3a001d-ae5c-44ca-8dfa-426fe004c606"
ANG=0; EAVE=4.6; TOTAL=8.6
WALL=[0.52, 0.46, 0.4, 1]; ROOF=[0.38, 0.36, 0.34, 1]; ACCENT=[0.2, 0.2, 0.2, 1]; TEXTURE="clapboard"
ANCHOR=(-75.3034820117647, 38.593449029411765)
FOOTPRINTS=[
 {'gersId': '4d3a001d-ae5c-44ca-8dfa-426fe004c606', 'version': 2, 'outline': [[-75.3035309, 38.5933579], [-75.3034255, 38.5933666], [-75.3034355, 38.5934403], [-75.3033462, 38.5934476], [-75.3033576, 38.5935318], [-75.3034062, 38.5935278], [-75.3034106, 38.5935599], [-75.303486, 38.5935536], [-75.3034815, 38.5935204], [-75.3034958, 38.5935192], [-75.3034873, 38.5934565], [-75.3035455, 38.5934517], [-75.3035396, 38.5934077], [-75.3035941, 38.5934032], [-75.3035887, 38.5933634], [-75.3035323, 38.593368], [-75.3035309, 38.5933579]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000011000000d434de0c6dd352c060a9d326f34b434070d1c9526bd352c0f5c4ce6ff34b4340823cbb7c6bd352c070500cdaf54b43406a172e066ad352c0e1f14817f64b43408ebffe356ad352c069119bd9f84b4340d599d6016bd352c027220db8f84b4340a0104b146bd352c0c85b53c5f94b4340cf328b506cd352c027367a90f94b43403a5cab3d6cd352c022c1f979f84b43404bdea5796cd352c028c6e86ff84b43401610ff556cd352c0a08cf161f64b434045d61a4a6dd352c0b8a0ad39f64b43409ec25b316dd352c0e85894c8f44b43408cb0f2156ed352c0beabd4a2f44b4340da7b4cff6dd352c05ad2f654f34b4340e671bd126dd352c0183f8d7bf34b4340d434de0c6dd352c060a9d326f34b4340",-75.3034820117647,38.593449029411765)
T,_th=uv_transform(ANG)

def gambrel(s,u0,u1,v0,v1,eave,mid,ridge,axis="u"):
    # steep lower slope + shallow upper slope, gable ends in wall mat
    if axis=="u":
        vm=(v0+v1)/2; ins=(v1-v0)*0.28  # pronounced gambrel break, Photos pp.1,3
        for va,vb,sgn in ((v0,vm-ins,1),(v1,vm+ins,-1)):
            s.B.roof_quad("roof",(s.T(u0-0.3,va-0.3*sgn),eave),(s.T(u1+0.3,va-0.3*sgn),eave),(s.T(u1+0.3,vb),mid),(s.T(u0-0.3,vb),mid))
            s.B.roof_quad("roof",(s.T(u1+0.3,vb),mid),(s.T(u0-0.3,vb),mid),(s.T(u0-0.3,vm),ridge),(s.T(u1+0.3,vm),ridge)) if sgn>0 else s.B.roof_quad("roof",(s.T(u0-0.3,vb),mid),(s.T(u1+0.3,vb),mid),(s.T(u1+0.3,vm),ridge),(s.T(u0-0.3,vm),ridge))
        for u in (u0,u1):
            s.B.g.triangle("wall",P(s.T(u,v0),eave),P(s.T(u,v1),eave),P(s.T(u,vm),ridge))
            s.B.g.triangle("wall",P(s.T(u,v0),eave),P(s.T(u,vm-ins),mid),P(s.T(u,vm),ridge))
            s.B.g.triangle("wall",P(s.T(u,v1),eave),P(s.T(u,vm),ridge),P(s.T(u,vm+ins),mid))
    else:
        um=(u0+u1)/2; ins=(u1-u0)*0.28
        for ua,ub,sgn in ((u0,um-ins,1),(u1,um+ins,-1)):
            s.B.roof_quad("roof",(s.T(ua-0.3*sgn,v1+0.3),eave),(s.T(ua-0.3*sgn,v0-0.3),eave),(s.T(ub,v0-0.3),mid),(s.T(ub,v1+0.3),mid))
            s.B.roof_quad("roof",(s.T(ub,v0-0.3),mid),(s.T(ub,v1+0.3),mid),(s.T(um,v1+0.3),ridge),(s.T(um,v0-0.3),ridge)) if sgn>0 else s.B.roof_quad("roof",(s.T(ub,v1+0.3),mid),(s.T(ub,v0-0.3),mid),(s.T(um,v0-0.3),ridge),(s.T(um,v1+0.3),ridge))
        for v in (v0,v1):
            s.B.g.triangle("wall",P(s.T(u0,v),eave),P(s.T(u1,v),eave),P(s.T(um,v),ridge))
            s.B.g.triangle("wall",P(s.T(u0,v),eave),P(s.T(um-ins,v),mid),P(s.T(um,v),ridge))
            s.B.g.triangle("wall",P(s.T(u1,v),eave),P(s.T(um,v),ridge),P(s.T(um+ins,v),mid))
def massing(s):
    # Re-split inside the two offset footprint blocks: mill + stepped-back
    # south-end shed share the south block (ends u~4.9); stable shifted east
    # into the north block (to u~11.8). NW lobe of merged outline unmodelled.
    s.box(-9.5,4.7,-9.7,-0.7,0,0.3,mat='trim')  # mill+shed concrete foundation/spillway slab
    s.box(1.9,11.3,0.2,9.3,0,0.25,mat='trim')  # stable slab
    s.walls(-9.3,-0.2,-9.4,-1.0,0,4.6)  # mill, west part of south block
    gambrel(s,-9.3,-0.2,-9.4,-1.0,4.6,6.7,8.6,axis="u")
    s.walls(-0.2,4.3,-8.9,-2.0,0,2.7)  # south-end shed, facade stepped back (text)
    s.roof_gable(-0.2,4.3,-8.9,-2.0,2.7,4.3,axis="v",over=0.25)
    s.walls(2.2,11.2,0.5,9.0,0,3.4)  # rear perpendicular stable, east/north block
    gambrel(s,2.2,11.2,0.5,9.0,3.4,5.0,6.2,axis="v")
def openings(s):
    W=lambda p,q,ts,w,h0,h1,k="rect": [s.win((p,q),t,w,h0,h1,k) for t in ts]
    W((-9.3,-9.4),(-0.2,-9.4),[0.18,0.68],1.25,0.3,2.7,"door")  # two board facade doors
    W((-9.3,-9.4),(-0.2,-9.4),[0.05,0.38,0.48,0.85],0.85,1.15,2.75)  # irregular 6/6 facade, Photos pp.1,3
    W((-0.2,-1.0),(-9.3,-1.0),[0.18,0.42,0.82],0.85,1.15,2.75)  # rear windows
    W((-0.2,-1.0),(-9.3,-1.0),[0.62],1.5,2.9,4.5,"door")  # rear upper double grain door, Photo p.5
    W((-9.3,-1.0),(-9.3,-9.4),[0.28,0.72],0.85,1.1,2.7); W((-9.3,-1.0),(-9.3,-9.4),[0.28,0.72],0.85,3.1,4.45)
    W((-9.3,-1.0),(-9.3,-9.4),[0.38,0.62],0.65,5.6,6.5)  # end: four 6/6 + two 6-pane above
    W((-0.2,-9.4),(-0.2,-1.0),[0.28,0.72],0.85,1.1,2.7); W((-0.2,-9.4),(-0.2,-1.0),[0.28,0.72],0.85,3.1,4.45)
    W((-0.2,-9.4),(-0.2,-1.0),[0.38,0.62],0.65,5.6,6.5)
    W((-9.3,-1.0),(-9.3,-9.4),[0.5],1.15,0.3,2.6,"door")  # end board door (east end abuts shed)
    # clear shed-roofed dormers piercing steep gambrel (text; Photos pp.1,3,5):
    # solid cheeks, wide 6-pane front, shallow shed cap proud of the slope
    for u in (-6.8,-2.6):
        s.box(u-0.8,u+0.8,-9.05,-7.3,4.85,6.25,mat='wall')
        s.roof_shed_v(u-0.95,u+0.95,-9.3,-7.15,6.55,6.3,over=0.05)
        W((u-0.8,-9.05),(u+0.8,-9.05),[0.5],1.05,5.05,6.05)
    for u in (-5.6,-1.8):
        s.box(u-0.8,u+0.8,-3.1,-1.35,4.85,6.25,mat='wall')
        s.roof_shed_v(u-0.95,u+0.95,-3.25,-1.1,6.3,6.55,over=0.05)
        W((u+0.8,-1.35),(u-0.8,-1.35),[0.5],1.05,5.05,6.05)
    W((-0.2,-8.9),(4.3,-8.9),[0.42],1.7,0.25,2.45,"door"); W((-0.2,-8.9),(4.3,-8.9),[0.42],0.75,3.05,3.75)  # shed board door + loft light (not open front)
    W((4.3,-8.9),(4.3,-2.0),[0.5],0.75,1.2,2.4)  # shed side window, Photo p.1
    W((2.2,0.5),(11.2,0.5),[0.28,0.72],1.3,0.25,2.5,"door")  # stable stall doors
    W((11.2,0.5),(11.2,9.0),[0.3,0.7],0.75,1.2,2.5); W((2.2,9.0),(2.2,0.5),[0.3,0.7],0.75,1.2,2.5)
def refine(s):
    s.band(-9.3,-0.2,-9.4,-1.0,4.35,4.6,mat='trim',off=0.08)  # exposed eave line
    s.band(2.2,11.2,0.5,9.0,0.25,1.6,mat='roof',off=0.04)  # stable vertical-board lower walls
    s.band(2.2,11.2,0.5,9.0,1.6,1.85,mat='trim',off=0.09)  # board/clapboard break
    s.box(-5.3,-3.8,-1.0,0.25,0,1.15,mat='trim'); s.roof_shed_v(-5.3,-3.8,-1.0,0.25,1.5,1.15,over=0.1)  # enclosed cellarway, rear
    s.box(-8.8,-6.5,-10.1,-9.35,0,0.55,mat='trim'); s.box(-4.3,-2.0,-10.1,-9.35,0,0.55,mat='trim')  # loading platforms at facade doors

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Mill eave 4.6/gambrel break 7.0/ridge 8.6 m from Photos pp.1,3,5 proportions (two full stories + basement, no attic); stable eave 3.4/ridge 6.2 m. Overture height 3.90 m below eave, not used.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
