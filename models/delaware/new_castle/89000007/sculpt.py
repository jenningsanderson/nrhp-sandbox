#!/usr/bin/env python3
"""John C. Vansant House (110 Possum Hollow Rd., Newark).
Evidence: c.1810 two-story stone-and-frame double-pile side-hall dwelling, uncoursed fieldstone with larger quoining, stuccoed front/rear facades, frame weatherboard rear (north) facade, gable roof fiberglass shingles, moulded box cornice, interior gable-end chimney rebuilt brick above roof, symmetrical three-bay main facade side-hall entrance eastern bay, six-panel door four-light transom, 6/9 first-floor and 6/6 second-floor sash; c.1936 one-and-one-half-story stone/frame wing, three bays, Dutch door western bay, two gabled wall dormers on both facades with 6/6 sash, interior gable-end chimney, front/screened porch (Text Sec.7; Photo 1). Outbuildings not modelled.
MATCH: REASSIGNED: top candidate c29278a3 (score 90, point-in-footprint, 204.1m2, 24.6x8.2m rectangle east) is an agricultural outbuilding, not the L-plan house. Chosen candidate 1 named 'John C. VanSant House', score 23.9, 32.4m, 142.8m2 L-plan (deep main block west, shallower wing east) matching text/photo. Identity confident by name+plan; NRHP point evidently on outbuilding. Anchor unverified.
Frame u at 0 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="89000007"; NAME="John C. Vansant House"; GERS="2fe84c1a-dc3c-4a65-9887-7770829c9218"
ANG=0; EAVE=6.4; TOTAL=9.4
WALL=[0.84, 0.8, 0.72, 1]; ROOF=[0.34, 0.34, 0.36, 1]; ACCENT=[0.18, 0.2, 0.22, 1]; TEXTURE="stucco"
ANCHOR=(-75.72698335, 39.71396253333333)
FOOTPRINTS=[
 {'gersId': '2fe84c1a-dc3c-4a65-9887-7770829c9218', 'version': 2, 'outline': [[-75.7270798, 39.714003], [-75.72708, 39.7139099], [-75.7268965, 39.7139097], [-75.7268964, 39.7139748], [-75.7269737, 39.7139749], [-75.7269737, 39.7140029], [-75.7270798, 39.714003]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000700000043a5b67988ee52c0791f477364db4340d8648d7a88ee52c033654c6661db4340ebc4e57885ee52c00ae69e6461db434021657a7885ee52c08615b88663db434056a3b2bc86ee52c01ad58e8763db434056a3b2bc86ee52c0e45f707264db434043a5b67988ee52c0791f477364db4340",-75.72698335,39.71396253333333)
T,_th=uv_transform(ANG)
def massing(s):
 s.walls(-8.3,0.8,-5.8,4.5,0,6.4); s.roof_gable(-8.3,0.8,-5.8,4.5,6.4,9.4,axis='u',over=0.35)
 s.walls(0.8,7.4,-4.4,1.4,0,4.6,mat='trim'); s.roof_gable(0.8,7.4,-4.4,1.4,4.6,7.7,axis='u',over=0.3,gable='trim')
 s.walls(0.8,7.4,-5.8,-4.4,0,2.9,mat='accent'); s.roof_shed_v(0.8,7.4,-5.95,-4.3,2.95,3.55)  # screened porch
 s.roof_shed_v(-1.6,0.6,-6.7,-5.7,3.0,3.5)  # main entrance canopy/porch

def openings(s):
 for u in (-6.6,-3.9): s.win(((-8.3,-5.8),(0.8,-5.8)),(u+8.3)/9.1,0.95,0.95,3.0); s.win(((-8.3,-5.8),(0.8,-5.8)),(u+8.3)/9.1,0.95,4.25,6.0)
 s.win(((-8.3,-5.8),(0.8,-5.8)),7.7/9.1,1.1,0.15,2.85,'door'); s.win(((-8.3,-5.8),(0.8,-5.8)),7.7/9.1,0.95,4.25,6.0)
 for u in (2.0,4.1,6.2): s.win(((0.8,-4.4),(7.4,-4.4)),(u-0.8)/6.6,0.9,0.9,2.8)
 s.win(((0.8,-4.4),(7.4,-4.4)),1.2/6.6,1.0,0.15,2.8,'door')
 for u in (1.6,3.4,5.2,6.8): s.win(((0.8,-5.8),(7.4,-5.8)),(u-0.8)/6.6,1.25,0.45,2.75)
 for u in (-6.6,-3.9,-1.2): s.win(((0.8,4.5),(-8.3,4.5)),(0.8-u)/9.1,0.9,1.0,2.9); s.win(((0.8,4.5),(-8.3,4.5)),(0.8-u)/9.1,0.9,4.25,6.0)
 for u in (2.2,4.4,6.4): s.win(((7.4,1.4),(0.8,1.4)),(7.4-u)/6.6,0.9,0.9,2.8)
 s.win(((-8.3,4.5),(-8.3,-5.8)),0.5,0.65,7.0,8.1); s.win(((7.4,-4.4),(7.4,1.4)),0.5,0.85,1.0,2.8)

def refine(s):
 for u in (2.6,5.6): s.dormer(u,-4.05,'S',4.35,w=1.05,h=1.5,depth=1.4); s.dormer(u,1.05,'N',4.35,w=1.05,h=1.5,depth=1.4)
 s.chimney(0.25,-0.65,8.0,10.2,0.9,mat='accent'); s.chimney(6.85,-1.5,6.2,8.4,0.8,mat='accent')
 for u in (-1.45,-0.5,0.45): s.column(u,-6.5,0,3.05,0.08)
 s.band(-8.3,0.8,-5.8,4.5,6.12,6.4,mat='trim',off=0.07); s.steps(((-8.3,-5.8),(0.8,-5.8)),7.7/9.1,w=1.8,top=0.3,n=2)

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.4/ridge 9.4m from Photo 1; Overture height 6.80m near eave.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
