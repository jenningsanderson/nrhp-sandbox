#!/usr/bin/env python3
"""St. Charles-Muller's Hotel (302-304-310 S. Carson St., Carson City).
Evidence: St. Charles-Muller's Hotel, 302-310 S Carson. NPS Text Section 7 + Photos viewed. Two adjoining brick hotels: S Muller's (306-310) two-story, four segmental-arch street openings, five segmental-arch 2nd windows, flat roof false parapet; N St. Charles (302-304) three-story rectangular brick, 34x80 ft lot, E elevation four openings (two recessed doorways, two fixed windows, granite base), four 2nd + four 3rd windows large wooden lintels angled as pediments, N elevation smaller 6/6 sash same lintels. Porches/cornices removed.
MATCH: REASSIGNED to named 6e9d482d 'St Charles Historic Hotel' (332 m2, N section) by name convergence; top 78a989dd (295 m2, score 34.8, 5.2 m) is the S Muller's section fragment and 75733480 the middle fragment - complex fragmented into three footprints, model is N St. Charles section only, Muller's flagged not modelled. Duplicate/fragment flag.
Frame u at 0 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="82003209"; NAME="St. Charles-Muller's Hotel"; GERS="6e9d482d-6107-403e-ab5c-cec7fad0a547"
ANG=0; EAVE=11.0; TOTAL=11.8
WALL=[0.68, 0.44, 0.36, 1]; ROOF=[0.4, 0.37, 0.34, 1]; ACCENT=[0.3, 0.24, 0.2, 1]; TEXTURE="brick"
ANCHOR=(-119.76731333333333,39.16247605)
FOOTPRINTS=[
 {'gersId': '6e9d482d-6107-403e-ab5c-cec7fad0a547', 'version': 1, 'outline': [[-119.7671322, 39.1624048], [-119.7671315, 39.1625222], [-119.7673668, 39.162523], [-119.7673669, 39.1625001], [-119.767441, 39.1625003], [-119.7674416, 39.1624059], [-119.7671322, 39.1624048]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000700000059ada7b118f15dc0515b34aec9944340d00eb8ae18f15dc0deef0687cd9443405182a3891cf15dc085ecbc8dcd9443401be20e8a1cf15dc0628ca3cdcc9443400327dbc01df15dc08b0b51cfcc944340c1655fc31df15dc0b7966eb7c994434059ada7b118f15dc0515b34aec9944340",-119.76731333333333,39.16247605)
T,_th=uv_transform(ANG)

def build():
    s=UVSculptor(PTS,T,_th)
    def W(p,q,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win((p,q),t,w,h0,h1,kind)
    def lintelsE(x,ys,h):
        for y in ys:
            s.box(x-0.02,x+0.16,y-0.72,y+0.72,h,h+0.16,mat='trim')
            s.box(x-0.02,x+0.16,y-0.42,y+0.42,h+0.16,h+0.32,mat='trim')
    def lintelsN(y,xs,h):
        for x in xs:
            s.box(x-0.72,x+0.72,y-0.02,y+0.16,h,h+0.16,mat='trim')
            s.box(x-0.42,x+0.42,y-0.02,y+0.16,h+0.16,h+0.32,mat='trim')
    # Stage 5 fix: chosen GERS is the N St Charles fragment only (complex in
    # three footprints; S Muller's is a separate fragment, NOT in this GERS).
    # Ship explicitly partial: St Charles 3-story block filling footprint L
    # (E front x=15.7, 13.1 m; depth to x=-4.6) + lower W rear addition.
    s.box(-4.8,15.9,-8.1,5.4,0,0.6,mat='trim'); s.box(-11.3,-4.4,-8.1,2.9,0,0.6,mat='trim')
    s.walls(-4.6,15.7,-7.9,5.2,0.6,11.0)  # St Charles, three-story brick
    s.walls(-11.1,-4.6,-7.9,2.7,0.6,7.6)  # two-story rear addition (W)
    s.box(-4.8,15.9,-8.1,5.4,11.0,11.28,mat='roof'); s.walls(-4.6,15.7,-7.9,5.2,11.0,11.8)
    s.roof_shed_u(-11.1,-4.6,-7.9,2.7,7.0,7.9,over=0.3)  # shed-roofed rear addition
    s.walls(-11.1,-4.6,-7.9,2.7,7.6,8.1)  # parapet strip
    # E street front: 4 ground (2 recessed doors + 2 fixed), 4 + 4 above
    W((15.7,-7.9),(15.7,5.2),[0.16,0.84],1.35,0.7,3.85,'door')
    W((15.7,-7.9),(15.7,5.2),[0.39,0.61],1.5,1.05,3.85)
    for h0,h1 in ((4.7,7.2),(8.2,10.5)):
        W((15.7,-7.9),(15.7,5.2),[0.16,0.39,0.61,0.84],1.1,h0,h1)
        lintelsE(15.7,[-5.8,-2.79,0.09,3.1],h1)
    s.band(15.55,15.85,-7.9,5.2,0.55,1.2,mat='accent',off=0.05)  # granite base E
    # Long N elevation: smaller 6/6 sash, angled lintels, three floors
    xs=[-2.6,0.4,3.4,6.4,9.4,12.4]
    for h0,h1 in ((1.3,3.9),(4.7,7.2),(8.2,10.5)):
        W((-4.6,5.2),(15.7,5.2),[(x+4.6)/20.3 for x in xs],1.0,h0,h1)
        lintelsN(5.2,xs,h1)
    # S elevation (party wall to Muller's, sparse) + W rear addition openings
    for h0,h1 in ((4.7,7.2),(8.2,10.5)):
        W((15.7,-7.9),(-4.6,-7.9),[0.2,0.5,0.8],1.05,h0,h1)
    for h0,h1 in ((1.2,3.7),(4.55,6.95)):
        W((-11.1,2.7),(-11.1,-7.9),[0.3,0.7],1.05,h0,h1,'arch')
        W((-4.6,-7.9),(-11.1,-7.9),[0.3,0.7],1.05,h0,h1,'arch')
    for h in (4.2,7.65,10.6): s.band(-4.6,15.7,-7.9,5.2,h,h+0.35,mat='trim',off=0.13)
    s.band(-11.1,-4.6,-7.9,2.7,4.05,4.4,mat='trim',off=0.13)
    s.chimney(2,-1.3,11.28,12.7,0.9,mat='accent'); s.chimney(11,-1.3,11.28,12.7,0.9,mat='accent')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 11.0 m three stories / parapet 11.8 m photo proportion; no Overture height on named footprint.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
