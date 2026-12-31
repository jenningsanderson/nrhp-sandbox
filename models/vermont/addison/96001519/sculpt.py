#!/usr/bin/env python3
"""Chipman's Point (96001519), Orwell, Addison County, VT.
Evidence: Chipman's Point warehouse: four-story, two-story limestone foundation + two-story common-bond brick upper, three bays gable walls, four bays south eaves, three north (Sec.7).
Evidence: Ashlar stone, 6/6 and 2/2 sash, white trim, small brick tapered chimney, grey/green/red slate gable roof.
Evidence: Second stone warehouse taller/narrower and inn ruins/ferry landing in complex are separate/not modelled; chosen footprint is larger warehouse.
Match: confident (score 53.6, 5.9m, polygon overlap). Chosen dda7dfa8-808a-40fc-88c8-3c51ea028190 score 90.0 dist 0.0m.
Footprint problem: complex: one warehouse only; second warehouse/inn ruins/landing not modelled
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 52.0 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement, stage-5 judge fix (candidate)."""
import sys
from pathlib import Path
REF="96001519"; NAME="Chipman's Point"; GERS="dda7dfa8-808a-40fc-88c8-3c51ea028190"
ANG=52.0; EAVE=10.6; TOTAL=13.6
WALL=[0.55, 0.3, 0.22]; ROOF=[0.4, 0.42, 0.44]; ACCENT=[0.62, 0.55, 0.47]; TEXTURE="brick"
ANCHOR=(-73.3751359, 43.799835900000005)
FOOTPRINTS=[
 {'gersId': 'dda7dfa8-808a-40fc-88c8-3c51ea028190', 'version': 1, 'outline': [[-73.3751334, 43.7997699], [-73.3750464, 43.7998509], [-73.3751384, 43.7999019], [-73.3752254, 43.7998209], [-73.3751334, 43.7997699]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000c928852f025852c0a0692edc5ee64540e29e9dc2005852c08d96a88361e6454052de7d44025852c00f417a2f63e645403a6865b1035852c02214008860e64540c928852f025852c0a0692edc5ee64540",-73.3751359,43.799835900000005)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # stage-1 massing/footprint lock
    s.walls(-6.5,6.5,-4.0,4.0,0,10.6)  # stage-5: walls fit 106m2 footprint
    s.roof_gable(-6.5,6.5,-4.0,4.0,10.6,13.6,axis='u')
    # stage-2 identity/openings
    W(((-6.5,-4.0),(6.5,-4.0)),[0.167, 0.5, 0.833],1.05,1.2,3.2,'rect')
    W(((6.5,4.0),(-6.5,4.0)),[0.167, 0.5, 0.833],1.05,1.2,3.2,'rect')
    W(((-6.5,4.0),(-6.5,-4.0)),[0.125, 0.375, 0.625, 0.875],1.05,1.2,3.2,'rect')
    W(((6.5,-4.0),(6.5,4.0)),[0.125, 0.375, 0.625, 0.875],1.05,1.2,3.2,'rect')
    W(((-6.5,-4.0),(6.5,-4.0)),[0.167, 0.5, 0.833],1.05,4.0,6.0,'rect')
    W(((6.5,4.0),(-6.5,4.0)),[0.167, 0.5, 0.833],1.05,4.0,6.0,'rect')
    W(((-6.5,4.0),(-6.5,-4.0)),[0.125, 0.375, 0.625, 0.875],1.05,4.0,6.0,'rect')
    W(((6.5,-4.0),(6.5,4.0)),[0.125, 0.375, 0.625, 0.875],1.05,4.0,6.0,'rect')
    W(((-6.5,-4.0),(6.5,-4.0)),[0.167, 0.5, 0.833],1.05,7.2,9.2,'rect')
    W(((6.5,4.0),(-6.5,4.0)),[0.167, 0.5, 0.833],1.05,7.2,9.2,'rect')
    W(((-6.5,4.0),(-6.5,-4.0)),[0.125, 0.375, 0.625, 0.875],1.05,7.2,9.2,'rect')
    W(((6.5,-4.0),(6.5,4.0)),[0.125, 0.375, 0.625, 0.875],1.05,7.2,9.2,'rect')
    W(((-6.5,-4.0),(6.5,-4.0)),[0.167, 0.5, 0.833],1.05,9.6,10.4,'rect')
    W(((6.5,4.0),(-6.5,4.0)),[0.167, 0.5, 0.833],1.05,9.6,10.4,'rect')
    W(((-6.5,4.0),(-6.5,-4.0)),[0.125, 0.375, 0.625, 0.875],1.05,9.6,10.4,'rect')
    W(((6.5,-4.0),(6.5,4.0)),[0.125, 0.375, 0.625, 0.875],1.05,9.6,10.4,'rect')
    s.win(((-6.5,4.0),(-6.5,-4.0)),0.5,1.35,0.2,2.9,'door')
    s.band(-6.5,6.5,-4.0,4.0,0,5.4,mat='accent',off=0.14)
    s.chimney(6.0,0,12.8,14.6,w=0.8,mat='wall')
    # stage-3 materials/refinement
    s.band(-6.5,6.5,-4.0,4.0,10.15,10.6,mat='trim',off=0.11)
    def POLY(seg,t,w,pts,mat='accent'): s.B.poly(s.T(*seg[0]),s.T(*seg[1]),t,w,pts,mat,0.10)

    # stage-5 fix: limestone courses, documented bay rhythm (4S/3N/3 gable)
    for z in (0.9,1.8,2.7,3.6,4.5):
        s.band(-6.5,6.5,-4.0,4.0,z,z+0.14,mat='trim',off=0.17)
    s.band(-6.5,6.5,-4.0,4.0,5.32,5.62,mat='trim',off=0.18)
    for t in (0.125,0.375,0.625,0.875):
        for z0,z1 in ((1.2,3.2),(4.0,6.0),(7.2,9.2)):
            s.win(((-6.5,-4.0),(6.5,-4.0)),t,1.05,z0,z1)
    for t in (0.167,0.5,0.833):
        for z0,z1 in ((7.2,9.2),):
            s.win(((6.5,4.0),(-6.5,4.0)),t,1.05,z0,z1)
    for seg in [((-6.5,4.0),(-6.5,-4.0)),((6.5,-4.0),(6.5,4.0))]:
        for t in (0.167,0.5,0.833):
            s.win(seg,t,1.05,7.2,9.2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 10.6m/ridge 13.6m from four stories; Overture height 11.4m.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
