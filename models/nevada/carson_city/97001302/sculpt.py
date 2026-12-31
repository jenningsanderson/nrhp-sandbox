#!/usr/bin/env python3
"""Belknap House (1206 N. Nevada St., Carson City).
Evidence: Belknap House, 1206 N Nevada (1875, W wing c.1890). NPS Text Section 7 + Photos viewed. Two-story wood frame shiplap, concave second-level mansard roof arched hooded dormers, sandstone block foundation, four risers to porch/first level, one-story porch primary facade four bracketed posts arched brackets, ribboned decorative arched vergeboard below porch cornice, front door offset + two 2/2 double-hung first level symmetrical, two rectangular bay windows S facade, 1/1 fenestration + 2/2 on 1875 structure, one-level W wing gabled roof mirroring materials, two dormers symmetrically each mansard elevation. Garages W + fallout shelter separate, NOT modelled.
MATCH: Assumptive flagged: top score 27.0, dist 13.0 m (<=25 m), margin 1.5 over a85169d9 N (268 m2) - adjacent-house ambiguity flag; chosen 154 m2 ML footprint at NRHP point latitude. Anchor unverified.
Frame u at 0 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="97001302"; NAME="Belknap House"; GERS="8b65ed74-bcf5-4b91-9780-cb5889eee53f"
ANG=0; EAVE=5.9; TOTAL=8.9
WALL=[0.88, 0.82, 0.7, 1]; ROOF=[0.4, 0.37, 0.34, 1]; ACCENT=[0.32, 0.27, 0.21, 1]; TEXTURE="clapboard"
ANCHOR=(-119.7689017,39.1689839375)
FOOTPRINTS=[
 {'gersId': '8b65ed74-bcf5-4b91-9780-cb5889eee53f', 'version': 4, 'outline': [[-119.7690098, 39.1689813], [-119.7689349, 39.1689838], [-119.7689317, 39.1689278], [-119.7688447, 39.1689308], [-119.7688477, 39.1689827], [-119.7688142, 39.1689838], [-119.7688176, 39.169044], [-119.769013, 39.1690373], [-119.7690098, 39.1689813]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000090000006d53e17437f15dc05a91e22da19543403210ba3a36f15dc0e346db42a1954340e4164e2d36f15dc04f31186d9f954340fd8c66c034f15dc0c0a442869f954340b5c6fbcc34f15dc07e0ba139a1954340d36c794034f15dc0e346db42a1954340b625bc4e34f15dc0e2cad93ba3954340ba4c4d8237f15dc0eea6a503a39543406d53e17437f15dc05a91e22da1954340",-119.7689017,39.1689839375)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(p,q,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win((p,q),t,w,h0,h1,kind)
    # Stage 5: arched dormer hoods, ribbon vergeboard, S bays detailed,
    # W wing junction; footprint kept (margin flag in README).
    s.box(-8.9,8.9,-6.7,6.7,0,0.7,mat='trim')
    s.walls(-3.5,6.0,-6.2,6.2,0.7,5.9)
    s.walls(-8.6,-3.5,-5.2,3.2,0.7,3.9)
    s.roof_hip(-3.5,6.0,-6.2,6.2,5.9,8.2,2.4,over=0.35)
    s.roof_hip(-1.1,3.6,-3.8,3.8,8.2,8.9,1.7,over=0.15)
    s.roof_gable(-8.6,-3.5,-5.2,3.2,3.9,6.0,axis='u',over=0.45)
    s.box(-3.75,-3.25,-5.4,3.4,0.7,4.15,mat='trim')  # W wing junction pier/band
    s.walls(-1.5,1.5,-7.6,-6.2,0.7,4.9,sides='ESW'); s.walls(3.0,5.6,-7.6,-6.2,0.7,4.9,sides='ESW')
    s.roof_hip(-1.5,1.5,-7.6,-6.2,4.9,5.6,0.9,over=0.25); s.roof_hip(3.0,5.6,-7.6,-6.2,4.9,5.6,0.9,over=0.25)
    for cx in (0.0,4.3):
        s.band(cx-1.5,cx+1.3,-7.6,-6.2,4.55,4.9,mat='trim',off=0.1)
    for v in (-5.4,-1.8,1.8,5.4):
        s.column(8.4,v,0.7,3.9,0.16)
        s.box(8.15,8.65,v-0.3,v+0.3,3.45,3.9,mat='accent')  # arched bracket blocks
    s.roof_shed_u(6.0,8.8,-6.4,6.4,4.45,3.9,over=0.3)
    s.box(8.55,8.85,-6.5,6.5,3.55,3.92,mat='trim')  # porch cornice
    for i in range(17):  # ribboned arched vergeboard scallops
        v=-6.1+0.76*i; s.box(8.62,8.82,v-0.26,v+0.26,3.18,3.55,mat='accent')
    s.rail(((8.4,-5.4),(8.4,-2.6)),0.7,1.6,n=5); s.rail(((8.4,2.6),(8.4,5.4)),0.7,1.6,n=5)
    W((6,-6.2),(6,6.2),[0.36],1.2,0.8,3.6,'door')
    W((6,-6.2),(6,6.2),[0.14,0.62,0.86],1.05,1.4,3.9); W((6,-6.2),(6,6.2),[0.2,0.5,0.8],1.05,4.3,5.6)
    W((-1.5,-7.6),(1.5,-7.6),[0.22,0.5,0.78],0.78,1.25,4.25)
    W((3.0,-7.6),(5.6,-7.6),[0.22,0.5,0.78],0.78,1.25,4.25)
    W((6,6.2),(-3.5,6.2),[0.25,0.55,0.85],1.05,1.4,3.9); W((6,6.2),(-3.5,6.2),[0.25,0.55,0.85],1.05,4.3,5.6)
    W((-8.6,3.2),(-8.6,-5.2),[0.3,0.7],1.0,1.3,3.5)
    W((-8.6,-5.2),(-3.5,-5.2),[0.35,0.75],1.0,1.3,3.5)
    # Arched hooded dormers, two symmetrically each mansard elevation
    for u,v,f in ((5.0,-3.0,'E'),(5.0,3.0,'E'),(-1.5,-5.4,'S'),(3.5,-5.4,'S'),(-1.5,5.4,'N'),(3.5,5.4,'N'),(-2.7,-3.0,'W'),(-2.7,3.0,'W')):
        s.dormer(u,v,f,h_base=6.0,w=1.1,h=1.5,depth=1.2)
    s.steps(((8.8,-6.4),(8.8,6.4)),0.36,w=2.4,top=0.7,n=4)
    s.band(-3.5,6.0,-6.2,6.2,5.55,5.9,mat='trim',off=0.13)
    s.band(-3.5,6.0,-6.2,6.2,3.95,4.2,mat='trim',off=0.1)
    s.chimney(1,0,8.2,9.7,0.8,mat='accent')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.9 m / mansard total 8.9 m photo proportion; Overture 5.40 m ML close to eave.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
