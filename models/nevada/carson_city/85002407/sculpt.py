#!/usr/bin/env python3
"""Leport-Toupin House (503 E. Telegraph St., Carson City).
Evidence: Leport-Toupin House, 503 E Telegraph (1879). NPS Text Section 7 + Photos viewed. Second Empire symmetrical two-story frame, oriented N, rubble/coursed sandstone foundation, mansard roof red cedar shingles, hipped-roof dormers, narrow shiplap painted yellow, cornerboards/board cornice, 1/1 double-hung board surrounds, first-story deeply projecting window cornices, central N entrance splayed reveal, sidelights/transom, open 6x12 ft hipped porch square posts panelled bases. Rear solarium 1907 + rear classroom building non-contributing, NOT modelled.
MATCH: Assumptive flagged: top score 26.8, dist 13.2 m (<=25 m), margin 4.9 over 8f571e37 S (rear classroom/solarium mass, rejected); chosen N footprint 113 m2 at Telegraph frontage. Anchor unverified.
Frame u at 0 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="85002407"; NAME="Leport-Toupin House"; GERS="5d7881d7-95ca-4db4-b23d-a42064e8bcc0"
ANG=0; EAVE=6.4; TOTAL=9.6
WALL=[0.88, 0.76, 0.42, 1]; ROOF=[0.52, 0.3, 0.22, 1]; ACCENT=[0.92, 0.9, 0.84, 1]; TEXTURE="clapboard"
ANCHOR=(-119.76258949999999,39.1660596)
FOOTPRINTS=[
 {'gersId': '5d7881d7-95ca-4db4-b23d-a42064e8bcc0', 'version': 4, 'outline': [[-119.7625391, 39.1661174], [-119.7626421, 39.1661162], [-119.7626399, 39.1660018], [-119.7625369, 39.166003], [-119.7625391, 39.1661174]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000f61acc70cdf05dc0f525c055439543406083cf20cff05dc0fb2aaf4b43954340fb479517cff05dc0df09078c3f95434091df9167cdf05dc0da0418963f954340f61acc70cdf05dc0f525c05543954340",-119.76258949999999,39.1660596)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(p,q,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win((p,q),t,w,h0,h1,kind)
    # Round 1: footprint lock + massing
    s.box(-4.8,4.8,-6.7,6.7,0,0.6,mat='trim')
    s.walls(-4.5,4.5,-6.4,6.4,0.6,6.4)
    s.roof_hip(-4.5,4.5,-6.4,6.4,6.4,8.7,2.3,over=0.35)  # mansard lower slope
    s.roof_hip(-2.2,2.2,-4.1,4.1,8.7,9.6,1.6,over=0.15)  # mansard upper roof
    # Round 2: openings / identity features
    for u in (-1.6,1.6): s.column(u,8.1,0.6,3.6,0.16)  # N porch 6x12 ft
    s.roof_hip(-2.1,2.1,6.4,8.5,3.6,4.4,1.1,over=0.3)
    W((-4.5,6.4),(4.5,6.4),[0.5],1.3,0.7,3.6,'door'); W((-4.5,6.4),(4.5,6.4),[0.18,0.82],1.05,1.3,3.9); W((-4.5,6.4),(4.5,6.4),[0.18,0.5,0.82],1.05,4.4,6.0)
    W((4.5,-6.4),(-4.5,-6.4),[0.2,0.5,0.8],1.05,1.3,3.9); W((4.5,-6.4),(-4.5,-6.4),[0.2,0.5,0.8],1.05,4.4,6.0)
    W((4.5,-6.4),(4.5,6.4),[0.2,0.5,0.8],1.05,1.3,3.9); W((4.5,-6.4),(4.5,6.4),[0.2,0.5,0.8],1.05,4.4,6.0)
    W((-4.5,6.4),(-4.5,-6.4),[0.2,0.5,0.8],1.05,1.3,3.9); W((-4.5,6.4),(-4.5,-6.4),[0.2,0.5,0.8],1.05,4.4,6.0)
    s.dormer(-2.4,5.6,'N',h_base=6.5,w=1.1,h=1.5,depth=1.2); s.dormer(2.4,5.6,'N',h_base=6.5,w=1.1,h=1.5,depth=1.2)
    s.dormer(-2.4,-5.6,'S',h_base=6.5,w=1.1,h=1.5,depth=1.2); s.dormer(2.4,-5.6,'S',h_base=6.5,w=1.1,h=1.5,depth=1.2)
    s.dormer(3.7,0,'E',h_base=6.5,w=1.1,h=1.5,depth=1.2); s.dormer(-3.7,0,'W',h_base=6.5,w=1.1,h=1.5,depth=1.2)
    s.steps(((-2.1,8.5),(2.1,8.5)),0.5,w=2.2,top=0.6,n=3)
    # Round 3: materials / refinement (candidate, pending judge)
    s.band(-4.5,4.5,-6.4,6.4,6.05,6.4,mat='trim',off=0.12)
    s.band(-4.5,4.5,-6.4,6.4,4.05,4.3,mat='trim',off=0.09)
    s.chimney(0,-2,9.0,10.4,0.75,mat='accent')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.4 m / mansard total 9.6 m photo proportion; Overture 4.59 m ML rejected.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
