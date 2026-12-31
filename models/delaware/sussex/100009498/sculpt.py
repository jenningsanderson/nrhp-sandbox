#!/usr/bin/env python3
"""Prospect A.M.E. Church (Sussex County, Delaware).
Evidence LIMITED: NPS Text+Photos PDFs are both not-digitized placeholders. Delaware HCA (2023): built 1866, expanded over years, facade cornerstones record each renovation/pastor; secondary summary: synthetic siding, replacement windows, heavily altered, Criterion A. Mapillary pano search 300m: none. Stage-5 evidence add: Delaware HCA listing page photo (white siding, brick foundation, red door) + cornerstone dates 1866/1907/1956/1973; full nomination on HCA site was not readable via browser fetch, so form remains PROVISIONAL inference from the 7.7x17.1m rectangular footprint + church type: gable-front nave, north facade to Railroad Ave, center double door, cornerstones flanking, 4 tall windows/side, NO steeple/belfry invented. Needs nomination/photos from HCA to confirm bays, porch, tower, colors.
MATCH: chosen 960c3cd2 score 113.8, point-in-footprint, name 'Prospect AME Church', 130.3m2. Anchor unverified.
Frame u at -14.5 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import sys
from pathlib import Path
REF="100009498"; NAME="Prospect A.M.E. Church"; GERS="960c3cd2-c630-4060-b8b7-b3267112e543"
ANG=-14.5; EAVE=4.2; TOTAL=6.8
WALL=[0.93, 0.92, 0.88, 1]; ROOF=[0.32, 0.32, 0.34, 1]; ACCENT=[0.4, 0.15, 0.11, 1]; TEXTURE="clapboard"
ANCHOR=(-75.380246, 38.690855825)
FOOTPRINTS=[
 {'gersId': '960c3cd2-c630-4060-b8b7-b3267112e543', 'version': 2, 'outline': [[-75.3802639, 38.6909392], [-75.3803134, 38.6907897], [-75.3802281, 38.6907724], [-75.3801786, 38.690922], [-75.3802639, 38.6909392]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000005d96653e56d852c020c319b270584340c2ce030e57d852c0f3f400cc6b5843404ba13da855d852c05e7de13a6b584340e6689fd854d852c0200bd121705843405d96653e56d852c020c319b270584340",-75.380246,38.690855825)
T,_th=uv_transform(ANG)
def _sculptor(): return UVSculptor(PTS,T,_th)

def massing(s):
    s.box(-3.95,3.95,-8.65,8.65,0,0.4,mat='accent')  # brick foundation (HCA photo)
    s.walls(-3.83,3.83,-8.54,8.54,0.4,4.2)
    s.roof_gable(-3.83,3.83,-8.54,8.54,4.2,6.8,axis='v',over=0.35)
def openings(s):
    W=lambda p,q,ts,w,h0,h1,k='rect':[s.win((p,q),t,w,h0,h1,k) for t in ts]
    W((-3.83,8.54),(3.83,8.54),[0.5],1.7,0.4,2.8,'door')
    W((-3.83,8.54),(3.83,8.54),[0.16,0.84],0.9,1.4,3.2)
    # Stage 5: invented gable arch removed (no evidence for it).
    W((3.83,-8.54),(3.83,8.54),[0.18,0.39,0.61,0.82],0.95,1.4,3.4)
    W((-3.83,8.54),(-3.83,-8.54),[0.18,0.39,0.61,0.82],0.95,1.4,3.4)
    s.steps(((-3.83,8.54),(3.83,8.54)),0.5,w=2.2,top=0.4,n=3)
def finish(s):
    s.band(-3.83,3.83,-8.54,8.54,3.92,4.2,mat='trim',off=0.07)
    # Four documented facade cornerstones: 1866, 1907, 1956, 1973 (HCA)
    for u in (-3.1,-2.25,2.25,3.1): s.box(u-0.35,u+0.35,8.54,8.68,0.55,1.35,mat='trim')
    for h in (1.3,2.2,3.1): s.band(-3.83,3.83,-8.54,8.54,h,h+0.06,mat='trim',off=0.03)

def build():
    s=_sculptor(); massing(s); openings(s); finish(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 4.2/ridge 6.8m provisional from nave proportions; Overture height 3.13m implausibly below a church eave, not used.',photo_credit='NPS PDFs not digitized; Delaware HCA summary + footprint (provisional)')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
