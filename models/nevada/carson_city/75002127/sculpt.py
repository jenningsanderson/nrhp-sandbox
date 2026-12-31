#!/usr/bin/env python3
"""U.S. Mint (600 N. Carson St., Carson City).
Evidence: U.S. Mint (1866-69), 600 N Carson. NPS Text Section 7 (HABS Nev-13-22) + Photos pp.1-3 viewed (1879 SE view, 1974 W annex). Two-story cruciform plan, main 58x88 ft five/seven bays, 12x15 ft entrance porch E, rock-faced random ashlar sandstone, string course at 2nd floor, projecting gabled central pavilions E/W, porch piers of coupled Tuscan pilasters with segmental arches + parapet, eight granite steps, chimneys removed above roof (historic photo shows many). West wing 27x86 ft + modern annexes are separate masses, NOT modelled.
MATCH: Top candidate, score 90, point-in-footprint; margin 55.9 over a23cd971 (west annex complex, rejected as not the main Mint). Accepted; footprint 548 m2 vs main block 58x88 ft.
Frame u at 0 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="75002127"; NAME="U.S. Mint"; GERS="a9897b9f-0b73-4ce8-8c61-7fe45fa63ee2"
ANG=0; EAVE=10.0; TOTAL=12.6
WALL=[0.7, 0.58, 0.44, 1]; ROOF=[0.4, 0.38, 0.36, 1]; ACCENT=[0.24, 0.2, 0.16, 1]; TEXTURE="ashlar"
ANCHOR=(-119.7673160076923,39.16750084615384)
FOOTPRINTS=[
 {'gersId': 'a9897b9f-0b73-4ce8-8c61-7fe45fa63ee2', 'version': 1, 'outline': [[-119.767211, 39.1676265], [-119.7674094, 39.1676253], [-119.767409, 39.1675994], [-119.7674089, 39.1675744], [-119.7674222, 39.1675744], [-119.7674215, 39.1674096], [-119.7674048, 39.1674096], [-119.7674047, 39.1673612], [-119.7672104, 39.1673624], [-119.7672109, 39.1674148], [-119.7671917, 39.1674149], [-119.7671933, 39.1675693], [-119.7672103, 39.1675692], [-119.767211, 39.1676265]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000e0000006a882afc19f15dc0b2b8ffc87495434027e9503c1df15dc0b8bdeebe74954340fd69a33a1df15dc024eaaae573954340330a383a1df15dc0cbd2f313739543405cce00721df15dc0cbd2f31373954340d32f116f1df15dc0aa8482ad6d954340c7b205291df15dc0aa8482ad6d954340fd529a281df15dc0464f80176c954340ab49a6f919f15dc0404a91216c9543409f28bffb19f15dc0e66e21d96d954340cf5037ab19f15dc07a2ef8d96d954340764dedb119f15dc024a82be972954340e1e93af919f15dc090e854e8729543406a882afc19f15dc0b2b8ffc874954340",-119.7673160076923,39.16750084615384)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(p,q,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win((p,q),t,w,h0,h1,kind)
    # Round 1: footprint lock + massing
    s.box(-9.4,9.4,-13.9,13.9,0,1.0,mat='trim')  # raised foundation/water table
    s.walls(-8.8,8.8,-13.4,13.4,1.0,10.0)
    s.walls(8.8,11.0,-4.2,4.2,1.0,10.0)  # E central pavilion
    s.walls(-11.0,-8.8,-4.2,4.2,1.0,10.0)  # W central pavilion
    s.roof_hip(-8.8,8.8,-13.4,13.4,10.0,12.6,6,over=0.45)
    s.roof_gable(8.6,11.4,-4.6,4.6,10.0,12.2,axis='u',over=0.3)
    s.roof_gable(-11.4,-8.6,-4.6,4.6,10.0,12.2,axis='u',over=0.3)
    # Round 2: openings / identity features
    for v in (-3.4,3.4):
        s.box(13.6,14.6,v-0.7,v+0.7,1.0,5.6,mat='trim')  # porch piers, coupled Tuscan pilasters
    s.box(11.0,14.8,-4.4,4.4,5.6,6.1,mat='trim')  # porch cornice/parapet
    s.box(11.0,14.8,-4.4,4.4,6.1,6.7,mat='wall')
    W((11,-4.2),(11,4.2),[0.5],2.0,1.1,4.6,'door'); W((11,-4.2),(11,4.2),[0.5],1.2,7.0,9.4,'arch')
    for sgn in (-1,1):
        W((8.8,sgn*5.5),(8.8,sgn*12.5),[0.25,0.55,0.85],1.15,1.8,4.8,'arch'); W((8.8,sgn*5.5),(8.8,sgn*12.5),[0.25,0.55,0.85],1.15,6.6,9.4,'arch')
        W((-8.8,sgn*12.5),(-8.8,sgn*5.5),[0.25,0.55,0.85],1.15,1.8,4.8,'arch'); W((-8.8,sgn*12.5),(-8.8,sgn*5.5),[0.25,0.55,0.85],1.15,6.6,9.4,'arch')
    W((-7,13.4),(7,13.4),[0.15,0.35,0.5,0.65,0.85],1.15,1.8,4.8,'arch'); W((-7,13.4),(7,13.4),[0.15,0.35,0.5,0.65,0.85],1.15,6.6,9.4,'arch')
    W((7,-13.4),(-7,-13.4),[0.15,0.35,0.5,0.65,0.85],1.15,1.8,4.8,'arch'); W((7,-13.4),(-7,-13.4),[0.15,0.35,0.5,0.65,0.85],1.15,6.6,9.4,'arch')
    s.steps(((14.8,-4.4),(14.8,4.4)),0.5,w=4.5,top=1.0,n=5)
    # Round 3: materials / refinement (candidate, pending judge)
    s.band(-8.8,8.8,-13.4,13.4,5.55,5.95,mat='trim',off=0.14)  # string course
    s.band(-8.8,8.8,-13.4,13.4,9.55,10.0,mat='trim',off=0.16)
    # Stage 5 fix (judge largest): chimneys REMOVED above roof per Section 7
    # (historic-photo chimneys are not the present building); sharpen E/W
    # gabled pavilions + coupled Tuscan porch piers/segmental arches/parapet.
    for sgn in (-1,1):
        u0,u1=(8.8,11.0) if sgn>0 else (-11.0,-8.8)
        s.band(u0,u1,-4.2,4.2,5.55,5.95,mat='trim',off=0.16)  # pavilion string course
        s.band(u0,u1,-4.2,4.2,9.55,10.0,mat='trim',off=0.18)  # pavilion cornice
        for v in (-4.2,4.2): s.box(u1-0.28,u1+0.02,v-0.28,v+0.28,1.0,10.0,mat='trim')  # pavilion corner pilasters
    for v in (-4.05,-2.75,2.75,4.05):
        s.box(14.45,14.75,v-0.22,v+0.22,1.0,5.6,mat='trim')  # coupled Tuscan pilasters on piers
        s.box(14.4,14.8,v-0.3,v+0.3,5.15,5.6,mat='trim')  # capitals
    W((14.6,-3.4),(14.6,3.4),[0.18,0.5,0.82],1.7,3.9,5.55,'arch')  # segmental arches between piers
    s.box(10.9,14.9,-4.55,4.55,6.7,7.05,mat='trim')  # parapet cap
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 10 m / ridge 12.6 m from two tall stories + 1879 photo proportion; no Overture height.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
