#!/usr/bin/env python3
"""Vergennes Station House (100006640), Ferrisburgh, Addison County, VT.
Evidence: c.1851 Italianate Vergennes Station House, moved 2001 to Ferrisburgh park-and-ride: 2-story frame centre with gabled roof and 1.5-story gabled side wings (substitute).
Evidence: Front dominated by three arches, outer blind/clapboarded, centre main entrance; smaller three-part windows centred in gables.
Evidence: Standing-seam metal roof, reproduced Italianate bracketing at eaves/gable edges, poured concrete foundation, restored historic sash.
Match: confident (point-in-footprint, named Vergennes Station House, score 115). Chosen 8212a157-3c1f-44e7-aa46-13e5ffa2242c score 115.0 dist 0.0m.
Footprint problem: none; footprint centre bump is main block, wings either side
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at -63.7 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement (candidate)."""
import sys
from pathlib import Path
REF="100006640"; NAME='Vergennes Station House'; GERS="8212a157-3c1f-44e7-aa46-13e5ffa2242c"
ANG=-63.7; EAVE=6.2; TOTAL=9.2
WALL=[0.97, 0.97, 0.95]; ROOF=[0.50, 0.52, 0.53]; ACCENT=[0.32, 0.44, 0.52]; TEXTURE="clapboard"
ANCHOR=(-73.24887955, 44.1809077375)
FOOTPRINTS=[
 {'gersId': '8212a157-3c1f-44e7-aa46-13e5ffa2242c', 'version': 1, 'outline': [[-73.248765, 44.1808565], [-73.2488656, 44.1810037], [-73.2489473, 44.180975], [-73.2489223, 44.1809383], [-73.2489352, 44.1809338], [-73.2488853, 44.1808606], [-73.2488706, 44.1808657], [-73.2488451, 44.1808283], [-73.248765, 44.1808565]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000edd808c4eb4f52c06f62484e261746405d46fb69ed4f52c03dfa15212b1746405cfba7c0ee4f52c0613255302a174640b06fcc57ee4f52c0038c78fc28174640b0b4e78dee4f52c0d9deb8d62817464021fd9bbced4f52c04611ad7026174640e6fbf37eed4f52c0ec3b759b261746404591ff13ed4f52c07c58b96125174640edd808c4eb4f52c06f62484e26174640",-73.24887955,44.1809077375)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # massing/footprint lock
    s.walls(-4.5,4.5,-5.7,2.7,0,6.2)
    s.roof_gable(-4.5,4.5,-5.7,2.7,6.2,9.2,axis='v')
    s.walls(-9.1,-4.5,-5.7,1.6,0,4.4)
    s.roof_gable(-9.1,-4.5,-5.7,1.6,4.4,6.8,axis='v')
    s.walls(4.5,9.1,-5.7,1.6,0,4.4)
    s.roof_gable(4.5,9.1,-5.7,1.6,4.4,6.8,axis='v')
    # identity/openings
    W(((-4.5,-5.7),(4.5,-5.7)),[0.167, 0.833],1.70,0.75,4.55,'arch')
    W(((4.5,2.7),(-4.5,2.7)),[0.167, 0.5, 0.833],1.22,1.0,3.0,'arch')
    W(((-4.5,2.7),(-4.5,-5.7)),[0.25, 0.75],1.22,1.0,3.0,'arch')
    W(((4.5,-5.7),(4.5,2.7)),[0.25, 0.75],1.22,1.0,3.0,'arch')
    W(((-4.5,-5.7),(4.5,-5.7)),[0.167, 0.5, 0.833],1.22,4.2,5.9,'arch')
    W(((4.5,2.7),(-4.5,2.7)),[0.167, 0.5, 0.833],1.22,4.2,5.9,'arch')
    W(((-4.5,2.7),(-4.5,-5.7)),[0.25, 0.75],1.22,4.2,5.9,'arch')
    W(((4.5,-5.7),(4.5,2.7)),[0.25, 0.75],1.22,4.2,5.9,'arch')
    W(((-9.1,-5.7),(-4.5,-5.7)),[0.25, 0.75],1.22,1.0,3.0,'arch')
    W(((-4.5,1.6),(-9.1,1.6)),[0.25, 0.75],1.22,1.0,3.0,'arch')
    W(((-9.1,1.6),(-9.1,-5.7)),[0.25, 0.75],1.22,1.0,3.0,'arch')
    W(((-4.5,-5.7),(-4.5,1.6)),[0.25, 0.75],1.22,1.0,3.0,'arch')
    W(((4.5,-5.7),(9.1,-5.7)),[0.25, 0.75],1.22,1.0,3.0,'arch')
    W(((9.1,1.6),(4.5,1.6)),[0.25, 0.75],1.22,1.0,3.0,'arch')
    W(((4.5,1.6),(4.5,-5.7)),[0.25, 0.75],1.22,1.0,3.0,'arch')
    W(((9.1,-5.7),(9.1,1.6)),[0.25, 0.75],1.22,1.0,3.0,'arch')
    s.win(((-4.5,-5.7),(4.5,-5.7)),0.5,1.85,0.7,4.55,'arch'); s.win(((-4.5,-5.7),(4.5,-5.7)),0.5,1.6,0.12,3.3,'door')
    s.brackets(((-9.1,-5.7),(9.1,-5.7)),4.3,n=18); s.brackets(((-4.5,-5.7),(4.5,-5.7)),6.1,n=10)
    # materials/refinement + stage-5 fix round (judge-addison-a HELD)
    s.band(-4.5,4.5,-5.7,2.7,0,0.5,mat='trim',off=0.07); s.steps(((-4.5,-5.7),(4.5,-5.7)),0.5,w=2.0,top=0.45,n=2)
    for t in (0.167,0.833): s.win(((-4.5,-5.7),(4.5,-5.7)),t,1.45,0.95,4.3,'arch',mat='wall')
    for u in (-0.85,0,0.85): s.win(((-4.5,-5.7),(4.5,-5.7)),(u+4.5)/9.0,0.62,6.9,8.15,'rect')
    s.band(-9.1,-4.5,-5.7,1.6,4.05,4.4,mat='trim',off=0.12); s.band(4.5,9.1,-5.7,1.6,4.05,4.4,mat='trim',off=0.12); s.band(-4.5,4.5,-5.7,2.7,5.85,6.2,mat='trim',off=0.12)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.2m/ridge 9.2m from 2 stories; Overture height 9.6m.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
