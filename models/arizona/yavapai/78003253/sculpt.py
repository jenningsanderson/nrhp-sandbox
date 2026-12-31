#!/usr/bin/env python3
"""Sewall House (78003253), 220 N. Mt. Vernon, Prescott.
Evidence: 1893 Queen Anne/Shingle 2.5-story wood frame, 40x45ft, asymmetrical multiple gables not at common crest, round SE turret, shingled/siding walls, front porch + second-story deck. Photo front/side from SE viewed.
MATCH: nearest 18.0m, score22.0; next 46.6m2 fragment and 278m2 long block rejected on size/shape. identity_held: assumptive nearest <=25m on Mt. Vernon; footprint larger than 40x45ft nomination plan, may include porch/turret/additions. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0deg from east, explicit modelled-wall ranges in build(); openings on those walls.
No procedural generator; dimensions/features hand-specified from nomination+photos."""
import math, sys
from pathlib import Path
REF="78003253"; NAME="Sewall House"; GERS="f7ffa2eb-09fa-4394-875e-0e110db841e1"
ANG=0; EAVE=6.6; TOTAL=10.4
WALL=[0.92, 0.9, 0.84, 1]; ROOF=[0.32, 0.28, 0.25, 1]; ACCENT=[0.16, 0.28, 0.22, 1]; TEXTURE="clapboard"
ANCHOR=(-112.463574,34.5440378)
FOOTPRINTS=[{'gersId': 'f7ffa2eb-09fa-4394-875e-0e110db841e1', 'version': 2, 'outline': [[-112.463498, 34.544097], [-112.463688, 34.544097], [-112.463688, 34.543949], [-112.463498, 34.543949], [-112.463498, 34.544097]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000bbf083f3a91d5cc0056d72f8a44541400de36e10ad1d5cc0056d72f8a44541400de36e10ad1d5cc090d8ee1ea0454140bbf083f3a91d5cc090d8ee1ea0454140bbf083f3a91d5cc0056d72f8a4454140",-112.463574,34.5440378)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W_(seg,t,w,h0,h1,kind="rect"): s.win(seg,t,w,h0,h1,kind)
    # Stage 5 fix: documented 40x45ft (12.2x13.7m) plan centred in oversize footprint;
    # compact asymmetrical Queen Anne, differing gable crests, legible SE turret.
    s.walls(-6.1,1.5,-6.85,6.85,0,EAVE); s.roof_gable(-6.1,1.5,-6.85,6.85,EAVE,9.8,axis='u',over=0.35)
    s.walls(1.5,4.8,-0.5,6.85,0,EAVE); s.roof_gable(1.5,4.8,-0.5,6.85,EAVE,8.8,axis='v',over=0.35)
    s.cyl(4.4,-4.9,1.7,0,7.8); s.cyl(4.4,-4.9,1.82,6.9,7.2,mat='trim'); s.cone(4.4,-4.9,2.05,7.8,10.4,seg=16)
    # front porch + second-storey deck, east of cross-gable block, within plan width
    s.box(4.8,6.1,0.5,5.5,0,0.35,mat='trim'); s.box(4.8,6.2,0.4,5.6,3.3,3.55,mat='roof')
    for v in (0.7,2.2,3.7,5.3): s.column(5.95,v,0.35,3.3,0.12)
    s.rail(((6.1,0.5),(6.1,5.5)),3.55,4.45,n=10); s.rail(((4.8,5.5),(6.1,5.5)),3.55,4.45,n=3)
    # openings on modelled walls only
    E=((4.8,-0.5),(4.8,6.85)); S=((1.5,-6.85),(-6.1,-6.85)); N=((-6.1,6.85),(4.8,6.85)); W=((-6.1,6.85),(-6.1,-6.85))
    SE=((4.8,-0.5),(1.5,-0.5))
    W_(E,0.45,1.25,0.35,2.9,'door'); W_(E,0.45,1.0,4.0,5.9,'door')
    for t in (0.12,0.78): W_(E,t,0.95,1.0,2.9); W_(E,t,0.95,4.0,5.9)
    for t in (0.2,0.5,0.82): W_(S,t,0.9,1.0,2.9); W_(S,t,0.9,4.0,5.9)
    for t in (0.15,0.38,0.62,0.86): W_(N,t,0.9,1.0,2.9); W_(N,t,0.9,4.0,5.9)
    for t in (0.3,0.65): W_(W,t,0.9,1.0,2.9); W_(W,t,0.9,4.0,5.9)
    W_(SE,0.5,0.9,1.0,2.9); W_(SE,0.5,0.9,4.0,5.9)
    # turret windows S / SE / E at both floors, on turret surface
    for h0,h1 in ((1.0,2.9),(4.2,6.1)):
        W_(((3.75,-6.62),(5.05,-6.62)),0.5,0.75,h0,h1)
        W_(((6.12,-5.55),(6.12,-4.25)),0.5,0.75,h0,h1)
        W_(((5.15,-6.35),(6.05,-5.45)),0.5,0.7,h0,h1)
    s.steps(E,0.45,w=1.8,top=0.35,n=2)
    s.band(-6.1,1.5,-6.85,6.85,3.55,3.8,mat='trim',off=0.07); s.band(1.5,4.8,-0.5,6.85,3.55,3.8,mat='trim',off=0.07)
    s.band(-6.1,1.5,-6.85,6.85,6.35,6.6,mat='accent',off=0.07)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.6m/total 10.4m from nomination storeys/form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
