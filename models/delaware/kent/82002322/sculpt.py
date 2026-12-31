#!/usr/bin/env python3
"""Milford New Century Club (6 S. Church Ave., Milford).
Evidence: NPS Text K-1691 + Photo viewed. One-story T-shaped frame school/clubhouse 1885/1892, cross-gable wing on street (east) side, entrance on smaller wing to south, gable roof, grooved weatherboarding, vertical-board gables, cornice-head 4/4 windows, double 2-panel door, brick foundation, late Gothic with classical cornice/bargeboard motifs; lot bounded north+west by Avenue Methodist Church.
MATCH: top candidate point-in-footprint score 90 dist 0 area 422.3m2, but footprint is MERGED with Avenue Methodist Church west block (u-14.4..1.9); club is east T block (u1.4..13.4) modelled only. Anchor unverified.
Frame u at -4 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="82002322"; NAME="Milford New Century Club"; GERS="685d6534-89c7-4f7a-980e-d6551b9a10b0"
ANG=-4; EAVE=4.2; TOTAL=8.2
WALL=[0.9, 0.87, 0.8, 1]; ROOF=[0.42, 0.41, 0.4, 1]; ACCENT=[0.18, 0.2, 0.19, 1]; TEXTURE="weatherboard"
ANCHOR=(-75.43107197777778, 38.912388533333335)
FOOTPRINTS=[
 {'gersId': '685d6534-89c7-4f7a-980e-d6551b9a10b0', 'version': 2, 'outline': [[-75.4310761, 38.9124682], [-75.4312326, 38.912459], [-75.4312152, 38.9122814], [-75.4310587, 38.9122907], [-75.4310616, 38.9123208], [-75.4309217, 38.912329], [-75.4309329, 38.9124439], [-75.4310729, 38.9124356], [-75.4310761, 38.9124682]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000900000095e535c096db52c0ebd10ac2cb744340057e9e5099db52c06ef8dd74cb7443407062a30799db52c0e2df0ca3c574434000ca3a7796db52c0f47810f1c5744340efa3648396db52c0f4ba8fedc6744340c0289c3894db52c0a0185932c77443404f11966794db52c0a4f732f6ca74434048ecc9b296db52c063da92b0ca74434095e535c096db52c0ebd10ac2cb744340",-75.43107197777778,38.912388533333335)
T,_th=uv_transform(ANG)
def massing(s):
    # stage-5: tight brick-foundation plinths under each T volume only (no slab filling merged church lot)
    s.box(7.4,13.3,-6.1,6.7,0,0.55,mat='roof'); s.box(1.7,7.6,-3.3,3.7,0,0.55,mat='roof'); s.box(8.7,12.5,-8.1,-5.9,0,0.55,mat='roof')
    s.walls(7.5,13.2,-6.0,6.6,0,4.2)  # cross-gable street wing, facade east
    s.roof_gable(7.5,13.2,-6.0,6.6,4.2,7.9,axis="v",over=0.4)
    s.walls(1.8,7.5,-3.2,3.6,0,4.2)  # hall stem of the T, west
    s.roof_gable(1.8,7.5,-3.2,3.6,4.2,7.5,axis="u",over=0.4)
    s.walls(8.8,12.4,-8.0,-6.0,0,3.5)  # smaller entrance wing, south
    s.roof_gable(8.8,12.4,-8.0,-6.0,3.5,5.6,axis="v",over=0.3)

def openings(s):
    W=lambda p,q,ts,w,h0,h1,k="rect": [s.win((p,q),t,w,h0,h1,k) for t in ts]
    W((13.2,-6.0),(13.2,6.6),[0.16,0.39,0.62,0.85],1.0,1.15,3.55)  # tall 4/4 street windows
    W((7.5,-6.0),(13.2,-6.0),[0.25,0.75],1.0,1.15,3.55)  # south gable wall (photo)
    W((13.2,6.6),(7.5,6.6),[0.3,0.7],1.0,1.15,3.55)  # north gable wall
    W((8.8,-8.0),(12.4,-8.0),[0.5],1.25,0.55,3.1,"door")  # entrance, south wing
    W((12.4,-8.0),(12.4,-6.0),[0.5],0.9,1.15,3.2)
    W((2.2,-3.2),(7.2,-3.2),[0.25,0.55,0.85],1.0,1.15,3.55)  # hall south windows (photo)
    W((7.2,3.6),(2.2,3.6),[0.3,0.7],1.0,1.15,3.55)  # hall north inferred
    W((1.8,-3.2),(1.8,3.6),[0.5],1.0,1.15,3.55)  # hall west gable

def refine(s):
    s.band(7.5,13.2,-6.0,6.6,3.95,4.2,mat='trim',off=0.1)  # full classical cornice
    s.band(1.8,7.5,-3.2,3.6,3.95,4.2,mat='trim',off=0.1)
    s.chimney(5.2,0.2,6.4,8.2,w=0.8,mat='roof')  # brick chimney (mid-tone, not near-black accent)
    for u in (3.45,4.95,6.45):  # dark shutters, hall south windows (photo), regular rhythm
        s.box(u-0.85,u-0.55,-3.32,-3.2,1.15,3.55,mat='accent'); s.box(u+0.55,u+0.85,-3.32,-3.2,1.15,3.55,mat='accent')
    s.steps(((8.8,-8.0),(12.4,-8.0)),0.5,w=2.0,top=0.55,n=3)

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 4.2 m, cross-gable ridge 7.9 m, chimney 8.2 m from Photo (1-story tall hall); Overture height 4.36 m near eave, not total.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
