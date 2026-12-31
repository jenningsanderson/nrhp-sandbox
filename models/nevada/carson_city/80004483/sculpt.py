#!/usr/bin/env python3
"""Bank Saloon (418 S. Carson St., Carson City).
Evidence: Bank Saloon, 418 S Carson (NW corner Fifth/S Carson). NPS Text Section 7 + Photos viewed. One-story rectangle 30x70 ft, sandstone block (coursed E/S, random W), flat composition roof, low parapet stepping up from rear, three non-functioning chimneys S wall, entrance truncated SE corner single door sidelights/transom, E facade two bays large windows (reduced) cast-iron pilasters with medallions, S facade six openings (two panel doors transoms, four 1/1 double-hung), W single door+window.
MATCH: Top candidate by name-sim 1.00 'Bank Saloon', score 31.7, dist 33.3 m (NRHP point offset S); footprint 21.1x8.9 m = 70x30 ft nomination exactly, truncated corner in outline. Evidence/dimension convergence overrides dist; Ormsby House 4db8921e (4740 m2, 9.8 m) rejected as neighbouring casino block. Flagged.
Frame u at 0 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="80004483"; NAME="Bank Saloon"; GERS="55711280-9b6e-401e-ae15-66f3a8a0ea33"
ANG=0; EAVE=4.6; TOTAL=5.4
WALL=[0.72, 0.6, 0.45, 1]; ROOF=[0.4, 0.37, 0.34, 1]; ACCENT=[0.28, 0.24, 0.2, 1]; TEXTURE="ashlar"
ANCHOR=(-119.76725406,39.161420559999996)
FOOTPRINTS=[
 {'gersId': '55711280-9b6e-401e-ae15-66f3a8a0ea33', 'version': 1, 'outline': [[-119.7671524, 39.1614017], [-119.767152, 39.1614649], [-119.7673955, 39.1614656], [-119.7673959, 39.1613856], [-119.7671745, 39.161385], [-119.7671524, 39.1614017]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000060000001143610619f15dc0688297cfa8944340e7c3b30419f15dc0d879c0e1aa9443403fe603021df15dc0eab69fe7aa9443406865b1031df15dc0ce058948a8944340cff4126319f15dc051888043a89443401143610619f15dc0688297cfa8944340",-119.76725406,39.161420559999996)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(p,q,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win((p,q),t,w,h0,h1,kind)
    # Round 1: footprint lock + massing
    s.prism([(-10.5,-4.45),(8.2,-4.45),(10.5,-2.2),(10.5,4.45),(-10.5,4.45)],0,4.6,mat='wall')  # truncated SE corner
    s.box(-10.7,10.7,-4.65,4.65,4.6,4.85,mat='roof')  # flat roof
    s.walls(-10.5,10.5,-4.45,4.45,4.6,5.15,sides='NESW')  # low parapet
    # Round 2: openings / identity features
    s.win(((8.2,-4.45),(10.5,-2.2)),0.5,1.3,0.1,3.4,'door')  # truncated-corner entrance
    W((10.5,-2.2),(10.5,4.45),[0.28,0.72],1.7,1.1,3.9)  # E two large bays
    W((-10.5,-4.45),(8.2,-4.45),[0.14,0.42,0.72],1.05,1.2,3.7); W((-10.5,-4.45),(8.2,-4.45),[0.28,0.57,0.88],1.15,0.1,3.4,'door')
    W((-10.5,4.45),(-10.5,-4.45),[0.35],1.1,0.1,3.3,'door'); W((-10.5,4.45),(-10.5,-4.45),[0.72],1.0,1.2,3.6)
    W((10.5,4.45),(-10.5,4.45),[0.2,0.5,0.8],1.0,1.3,3.6)
    # Round 3: materials / refinement (candidate, pending judge)
    s.band(-10.5,10.5,-4.45,4.45,4.25,4.6,mat='trim',off=0.12)
    for v in (-1.2,1.4,3.9): s.box(10.35,10.75,v-0.28,v+0.28,0,4.6,mat='accent')  # cast-iron pilasters E
    for u in (-7,-1,5): s.chimney(u,-4.1,4.85,5.9,0.7,mat='accent')  # three S-wall chimneys
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.6 m one tall story / parapet total 5.4 m photo proportion; no Overture height.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
