#!/usr/bin/env python3
"""St. Georges Presbyterian Church (Main St., St. Georges).
Evidence: NPS Text Section 7 + Photos viewed. 1844 brick one-story temple-form Greek Revival, frame steeple; main 43'6 wide x 77'8 long, rear brick wing as wide x 25'2, frame lean-to 25 x 9'8; facade low pediment, four pilasters, plain entablature, central door, granite steps; five 3'9 x ~13 ft windows each side; wing door+two windows each side, four rear windows; steeple base, square louvered belfry, six-sided spire (Photos 1-2). Manse (separate candidate) not modelled.
MATCH: Top candidate exact name, dist 1.0 m, score 89. Footprint length includes main+wing+lean-to; width slightly over 13.3 m documented (lean-to offset). Anchor = footprint ring vertex-mean, unverified.
Frame u at 47.7 deg from east, v 90 deg CCW. No procedural generator;
explicit dimensions from evidence above. Uncertainties: Steeple height from photo proportion; lean-to offset side inferred from Photo 2; roof covering colour not stated."""
import math, sys
from pathlib import Path
REF="84000263"; NAME='St. Georges Presbyterian Church'; GERS="277d3173-e441-42e3-886f-5d183a1947a9"
ANG=47.7; EAVE=6.2; TOTAL=19.0
WALL=[0.52, 0.3, 0.24, 1]; ROOF=[0.3, 0.3, 0.32, 1]; ACCENT=[0.18, 0.22, 0.3, 1]; TEXTURE="brick"
ANCHOR=(-75.6519107625, 39.555715875)
FOOTPRINTS=[
 {'gersId': '277d3173-e441-42e3-886f-5d183a1947a9', 'version': 2, 'outline': [[-75.651926, 39.5556417], [-75.651918, 39.5556354], [-75.6516675, 39.5558232], [-75.6517831, 39.5559149], [-75.6520309, 39.5557292], [-75.6519862, 39.5556938], [-75.6520187, 39.5556694], [-75.6519557, 39.5556194], [-75.651926, 39.5556417]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000009000000605ad427b9e952c09de568441fc743401e6b4606b9e952c0fcbf8f0f1fc743406e179aebb4e952c0d52df13625c7434079a576d0b6e952c0f76d2d3828c74340d0decfdfbae952c054b7692222c743405f9c5324bae952c084cb74f920c743405938a4acbae952c0a831c62c20c74340367c66a4b9e952c0f60258891ec74340605ad427b9e952c09de568441fc74340",-75.6519107625,39.555715875)
T,_th=uv_transform(ANG)

def massing(s):
    s.walls(0,23.6,-6.6,6.6,0,6.2); s.roof_gable(0,23.6,-6.6,6.6,6.2,9.0,axis="u",over=0.35)
    s.walls(-7.7,0,-6.6,6.6,0,5.2); s.roof_gable(-7.7,0,-6.6,6.6,5.2,7.4,axis="u",over=0.3)
    s.walls(-10.6,-7.7,-6.0,1.6,0,3.4,mat="trim"); s.roof_shed_u(-10.6,-7.7,-6.0,1.6,3.0,3.9)
    s.box(19.8,23.2,-1.7,1.7,8.2,11.0,mat="trim")  # steeple base above facade
    s.walls(20.1,22.9,-1.4,1.4,11.0,14.0,mat="trim")
    s.cone(21.5,0,1.9,14.0,19.0,mat="trim",seg=6)  # six-sided spire
def openings(s):
    s.win(((23.6,-6.6),(23.6,6.6)),0.5,2.2,0.35,3.9,"door")
    for v in (-6.6,6.6):
        for u in (3.5,7.5,11.5,15.5,19.5): s.win(((u-1,v),(u+1,v)),0.5,1.15,1.2,5.2)
        for u in (-6.0,-3.2): s.win(((u-1,v),(u+1,v)),0.5,1.0,1.3,4.2)
        s.win(((-1.6,v),(-0.4,v)),0.5,1.0,0.2,2.6,"door")
    for t in (0.2,0.4,0.6,0.8): s.win(((-7.7,-6.6),(-7.7,6.6)),t,1.0,1.3,4.2)
    for seg in [((20.1,-1.4),(22.9,-1.4)),((22.9,1.4),(20.1,1.4)),((22.9,-1.4),(22.9,1.4)),((20.1,1.4),(20.1,-1.4))]:
        s.win(seg,0.5,0.9,11.5,13.6,"arch")
def refine(s):
    s.band(0,23.6,-6.6,6.6,5.85,6.2,mat="trim",off=0.1)
    for v in (-5.2,-1.8,1.8,5.2): s.box(23.55,23.85,v-0.35,v+0.35,0,6.2,mat="wall")  # facade pilasters
    s.steps(((23.6,-6.6),(23.6,6.6)),0.5,w=2.6,top=0.35,n=3)
    s.chimney(-0.4,0,6.5,9.6,w=0.9); s.chimney(8,-6.8,0,7.2,w=0.7)
    s.band(20.1,22.9,-1.4,1.4,13.75,14.05,mat="trim",off=0.12)

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Main eave 6.2/ridge 9.0 m, steeple spire 19.0 m from Photos 1-2 proportions; nomination gives plan 43'6x77'8 main + 25'2 rear wing, windows ~13 ft tall. Overture height 5.03 m below ridge, not total.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
