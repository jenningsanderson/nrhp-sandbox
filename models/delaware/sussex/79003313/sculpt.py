#!/usr/bin/env python3
"""Johnson School (Rt. 24 between CR 309 and 310, Millsboro).
Evidence: Text Sec.7 (item 7, Johnson School / Warwick No.203): early-1920s Colonial Revival school, 'frame structure is covered with wood shingles and features a gable roof with composition shingles, box cornice, and returns. The three-bay facade displays 6/6 double-hung sashes and a pedimented entrance portico supported by doric columns and plain pilasters.' North side of Rt.24 (facade south gable end). Photos PDF not digitized; photo embedded in Text PDF p.5 (view to northwest) viewed: dark wood-shingle walls, white trim, south gable facade with portico, three side windows, brick chimney at far (north) end, louvered gable vent.
MATCH: Top candidate chosen: point-in-footprint, score 90.0, dist 0.0 m, area 189.4 m2, unnamed ML footprint 13.2x15.0 m; next candidate score 7.7 at 32 m. Rectangle fits three-bay gable facade + three side bays in photo.
Frame u at 90 deg from east, v 90 deg CCW; anchor = footprint ring vertex-mean, never the NRHP point. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="79003313"; NAME="Johnson School"; GERS="822d8f51-5202-4e61-8641-0b4e41e9613c"
ANG=90; EAVE=3.9; TOTAL=8.0
WALL=[0.42, 0.34, 0.26, 1]; ROOF=[0.3, 0.28, 0.27, 1]; ACCENT=[0.9, 0.88, 0.82, 1]; TEXTURE="shingle-wall"
ANCHOR=(-75.230177175, 38.6038267)
FOOTPRINTS=[
 {'gersId': '822d8f51-5202-4e61-8641-0b4e41e9613c', 'version': 4, 'outline': [[-75.2302526, 38.6038926], [-75.2302492, 38.6037585], [-75.2301018, 38.6037608], [-75.2301051, 38.6038949], [-75.2302526, 38.6038926]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("010300000001000000050000006ab46675bcce52c0f1a54b5a4c4d434088fb2367bcce52c04c1762f5474d43400c70e6fcb9ce52c0ac4dad08484d434024c9bd0abace52c050dc966d4c4d43406ab46675bcce52c0f1a54b5a4c4d4340",-75.230177175,38.6038267)
T,_th=uv_transform(ANG)

def massing(s):
    s.box(-7.7,7.7,-6.8,6.8,0,0.35,mat='trim')
    s.walls(-7.5,7.5,-6.5,6.5,0,3.9)  # u = south(-) to north(+), v = east(-) to west(+)
    s.roof_gable(-7.5,7.5,-6.5,6.5,3.9,6.8,axis="u",over=0.45)
    s.roof_gable(-9.4,-7.4,-2.2,2.2,3.1,4.3,axis="u",over=0.25)  # pedimented entrance portico (photo, slight protrusion)
def openings(s):
    W=lambda p,q,ts,w,h0,h1,k="rect": [s.win((p,q),t,w,h0,h1,k) for t in ts]
    W((-7.5,-6.5),(-7.5,6.5),[0.5],1.4,0.1,2.7,"door")  # centre bay door behind portico
    W((-7.5,-6.5),(-7.5,6.5),[0.18,0.82],1.1,1.1,3.1)  # flanking 6/6 facade sash (three-bay facade)
    for cu in (-3.8,0,3.8):
        s.win(((cu-0.6,-6.5),(cu+0.6,-6.5)),0.5,1.0,1.1,3.1)  # east side, three windows (photo)
        s.win(((cu+0.6,6.5),(cu-0.6,6.5)),0.5,1.0,1.1,3.1)  # west side inferred
    W((7.5,6.5),(7.5,-6.5),[0.3,0.7],1.0,1.1,3.1)  # rear inferred
    W((-7.5,-6.5),(-7.5,6.5),[0.5],0.8,4.6,5.6)  # louvered gable vent (photo)
def refine(s):
    s.band(-7.5,7.5,-6.5,6.5,3.65,3.92,mat='trim',off=0.1)  # box cornice with returns
    s.column(-9.1,-1.9,0.35,3.1,0.13); s.column(-9.1,1.9,0.35,3.1,0.13)  # doric columns
    s.box(-7.65,-7.45,-2.35,-2.05,0,3.1,mat='trim'); s.box(-7.65,-7.45,2.05,2.35,0,3.1,mat='trim')  # plain pilasters
    s.chimney(6.3,0,4.5,8.0,w=0.95,mat='roof')  # brick chimney, north end (photo); dark roof mat, no brick mat in palette
    s.steps(((-7.5,-6.5),(-7.5,6.5)),0.5,w=2.0,top=0.35,n=2)

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.9/ridge 6.8 m, chimney 8.0 m from Text p.5 photo proportions; Overture height 2.16 m rejected.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
