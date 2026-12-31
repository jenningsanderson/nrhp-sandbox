#!/usr/bin/env python3
"""Huntington Tithing Granary (65 W. 300 North, Huntington).
Evidence: Huntington Tithing Granary (1902-06): one-and-a-half-story frame rectangular gable-roof granary, balloon frame with interior horizontal siding crib, drop siding exterior (rough planks rear), door centered on east end below small window with pedimental head, shed extension removed leaving exposed frame on south wall. Tithing office/barn/cellar not modelled.
MATCH: Nearest footprint 12.0 m, 180 m2, 9.5x19.0 m; near-identical 161 m2 footprint 16.2 m west rejected as neighbour barn. Score 28, identity held; footprint long axis N-S conflicts documented east-end door, door placed east side and flagged.
Frame u east, v north (ANG=0); anchor = footprint ring vertex-mean,
never the NRHP point. No procedural generator; explicit dimensions
from evidence above. Unseen elevations follow documented bay rhythm;
gaps/inference labelled in Evidence.
Stage 5 fix round (judge HELD): see README stage-5 note."""
import math, sys
from pathlib import Path
REF="85000261"; NAME='Huntington Tithing Granary'; GERS="8f424ef4-7310-4383-a06e-1408aed83d03"
ANG=0; EAVE=3.8; TOTAL=6.4
WALL=[0.6, 0.5, 0.4, 1]; ROOF=[0.45, 0.4, 0.35, 1]; ACCENT=[0.4, 0.33, 0.27, 1]; TEXTURE="clapboard"
ANCHOR=(-110.9657513, 39.331480925)
FOOTPRINTS=[
 {'gersId': '8f424ef4-7310-4383-a06e-1408aed83d03', 'version': 1, 'outline': [[-110.9658063, 39.3313949], [-110.9656963, 39.331395], [-110.9656963, 39.3315669], [-110.9658063, 39.3315669], [-110.9658063, 39.3313949]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000054313ac5cfbd5bc0d5c7e8256baa43409197daf7cdbd5bc06a87bf266baa43409197daf7cdbd5bc0d2f7bfc870aa434054313ac5cfbd5bc0d2f7bfc870aa434054313ac5cfbd5bc0d5c7e8256baa4340",-110.9657513,39.331480925)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(p,q,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win((p,q),t,w,h0,h1,kind)
    s.box(-4.65,4.65,-6.45,6.45,0,0.45,mat='trim')  # foundation at documented granary scale within long trace
    s.walls(-4.4358,4.4358,-6.2,6.2,0.45,3.8)
    s.roof_gable(-4.4358,4.4358,-6.2,6.2,3.8,6.4,axis='v',over=0.4)  # gable ends N/S; trace axis conflict held
    W((4.4358,-6.2),(-4.4358,-6.2),[0.5],1.35,0.45,3.0,'door')  # gable-end door centred (documented east end, rotated in trace)
    W((4.4358,-6.2),(-4.4358,-6.2),[0.5],0.9,4.35,5.35)  # small loft window above door
    W((-4.4358,6.2),(4.4358,6.2),[0.5],0.85,4.35,5.35)
    for v in range(-5,6,1): s.box(4.4358,4.72,v-0.13,v+0.13,0.45,3.8,mat='trim')  # exposed balloon-frame studs, shed-removed side
    s.box(-1.15,1.15,-6.5,-6.18,3.05,3.32,mat='trim'); s.box(-0.8,0.8,-6.48,-6.2,3.32,3.55,mat='trim')  # pedimental door head
    s.band(-4.4358,4.4358,-6.2,6.2,3.62,3.84,mat='trim',off=0.07)  # eave trim
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 3.8/ridge 6.4 m 1.5-story granary photo proportion; no Overture height.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
