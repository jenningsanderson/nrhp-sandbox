#!/usr/bin/env python3
"""Sloan House (78003255), 128 N. Mt. Vernon, Prescott.
Evidence: 1900-01 Neo-Classical/Georgian Revival 2.5-story frame, 40ft square, symmetrical, truncated hipped roof with railed deck, central porticos on three facades, dormer over front portico, horizontal siding, corner pilasters. Front photo viewed.
MATCH: nearest de47dd4c 838m2/17.1m rejected as merged complex vs 40ft-square plan; chosen 103.5m2 11.3x9.2m at 25.8m by size/address convergence, score14.2. identity_held: merged 838m2 nearest rejected; size-fit candidate at 25.8m chosen, neighbour risk flagged. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0deg from east, explicit modelled-wall ranges in build(); openings on those walls.
No procedural generator; dimensions/features hand-specified from nomination+photos."""
import math, sys
from pathlib import Path
REF="78003255"; NAME="Sloan House"; GERS="574065a1-6924-4b1f-ae9a-ef8e5dc6c5e2"
ANG=0; EAVE=6.4; TOTAL=8.6
WALL=[0.93, 0.91, 0.86, 1]; ROOF=[0.4, 0.38, 0.36, 1]; ACCENT=[0.25, 0.3, 0.34, 1]; TEXTURE="clapboard"
ANCHOR=(-112.4635072,34.5421642)
FOOTPRINTS=[{'gersId': '574065a1-6924-4b1f-ae9a-ef8e5dc6c5e2', 'version': 2, 'outline': [[-112.463458, 34.542131], [-112.463458, 34.542214], [-112.463581, 34.542214], [-112.463581, 34.542131], [-112.463458, 34.542131]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000007444be4ba91d5cc0ea92718c644541407444be4ba91d5cc078b7b244674541400283a44fab1d5cc078b7b244674541400283a44fab1d5cc0ea92718c644541407444be4ba91d5cc0ea92718c64454140",-112.4635072,34.5421642)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W_(seg,t,w,h0,h1,kind="rect"): s.win(seg,t,w,h0,h1,kind)
    # Stage 5 fix: mass kept within too-small footprint; front dormer made legible
    # (proud of hip slope, paired lights, pediment cap) and porticos given entablature.
    s.walls(-6.8,2.8,-3.7,5.5,0,EAVE); s.roof_hip(-6.8,2.8,-3.7,5.5,EAVE,8.6,inset=2.4,over=0.35)
    s.box(-4.4,0.4,-1.3,3.1,8.35,8.6,mat='roof')
    s.box(2.8,4.5,-0.8,2.6,0,0.35,mat='trim'); s.box(2.8,4.6,-0.9,2.7,3.5,3.8,mat='roof')
    s.box(4.35,4.65,-0.95,2.75,3.8,4.05,mat='trim')
    for v in (-0.5,0.9,2.3): s.column(4.35,v,0.35,3.5,0.15)
    s.box(-3.2,0.2,5.5,6.7,0,0.3,mat='trim'); s.box(-3.3,0.3,5.5,6.8,3.4,3.7,mat='roof')
    s.box(-3.35,0.35,6.55,6.85,3.7,3.95,mat='trim')
    for u in (-2.9,-1.5,-0.1): s.column(u,6.55,0.3,3.4,0.14)
    s.box(-3.2,0.2,-4.9,-3.7,0,0.3,mat='trim'); s.box(-3.3,0.3,-5.0,-3.7,3.4,3.7,mat='roof')
    s.box(-3.35,0.35,-5.05,-4.75,3.7,3.95,mat='trim')
    for u in (-2.9,-1.5,-0.1): s.column(u,-4.75,0.3,3.4,0.14)
    # explicit wide dormer over front (east) portico, face proud of eave line
    s.walls(1.2,3.55,-0.35,2.15,5.85,7.55,sides="NES")
    s.roof_gable(1.2,3.55,-0.35,2.15,7.55,8.45,axis='u',over=0.18)
    s.box(3.5,3.72,-0.5,2.3,7.35,7.6,mat='trim')
    D=((3.55,-0.35),(3.55,2.15))
    for t in (0.28,0.72): W_(D,t,0.8,6.05,7.3)
    E=((2.8,-3.7),(2.8,5.5)); N=((-6.8,5.5),(2.8,5.5)); S=((2.8,-3.7),(-6.8,-3.7)); W=((-6.8,5.5),(-6.8,-3.7))
    W_(E,0.5,1.4,0.35,2.9,'door')
    for t in (0.16,0.84): W_(E,t,1.1,0.9,2.9); W_(E,t,0.95,4.0,5.8)
    for t in (0.22,0.78): W_(N,t,1.0,0.9,2.9); W_(N,t,0.95,4.0,5.8); W_(S,t,1.0,0.9,2.9); W_(S,t,0.95,4.0,5.8)
    for t in (0.3,0.7): W_(W,t,0.95,0.9,2.9); W_(W,t,0.95,4.0,5.8)
    s.rail(((4.5,-0.8),(4.5,2.6)),3.8,4.65,n=7)
    for seg in (((-4.4,3.1),(0.4,3.1)),((0.4,3.1),(0.4,-1.3)),((0.4,-1.3),(-4.4,-1.3)),((-4.4,-1.3),(-4.4,3.1))): s.rail(seg,8.6,9.25,n=8)
    for u,v in ((-6.8,-3.7),(-6.8,5.5),(2.8,-3.7),(2.8,5.5)): s.box(u-0.22,u+0.22,v-0.22,v+0.22,0,EAVE,mat='trim')
    s.band(-6.8,2.8,-3.7,5.5,6.05,6.4,mat='trim',off=0.09); s.steps(E,0.5,w=2.2,top=0.35,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.4m/total 8.6m from nomination storeys/form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
