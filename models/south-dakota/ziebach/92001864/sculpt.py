#!/usr/bin/env python3
"""Ziebach County Courthouse (92001864), ziebach County, South Dakota. Nomination Section 7 read + photos viewed 2026-12-31 (NPS cache). Classical Revival 3-story brick courthouse facing west on Main St, centre of square block: 3-bay facade with slightly projecting centre bay as portico, stone pediment + entablature incised ZIEBACH COUNTY COURT HOUSE, flat brick piers paired outside/single inside with stone capitals/bases, rusticated podium 1st floor, stone entry surround with cornice on consoles + cartouche, metal balustrade, heavy stone cornice around sides, paired 6/6 windows with transoms (replaced smaller), side/rear plain. MATCH: top candidate 7e3dd3ba named Ziebach County Courthouse, 21.4x26.1m, accepted. No Mapillary used. Held pending independent judge; candidate = stage 3."""
FOOTPRINTS=[
 {'gersId': '7e3dd3ba-6bea-415d-a18b-ca2366355e66', 'version': 1, 'outline': [[-101.6022315, 45.0472163], [-101.6025039, 45.0472159], [-101.6025032, 45.04698], [-101.6022308, 45.0469804], [-101.6022315, 45.0472163]]},
]
import math, sys
from pathlib import Path
REF='92001864'; NAME='Ziebach County Courthouse'
GERS='7e3dd3ba-6bea-415d-a18b-ca2366355e66'
ANG=0; EAVE=11.4; TOTAL=12.7
WALL=[0.52, 0.36, 0.3, 1]; ROOF=[0.32, 0.31, 0.3, 1]; ACCENT=[0.17, 0.15, 0.14, 1]; TEXTURE='brick'
ANCHOR=(-101.60236735000001, 45.04709815)
WKB='01030000000100000005000000bf47fdf58a6659c0482b082f0b864640998d846c8f6659c0f42cad2b0b86464010ef94698f6659c075c8cd700386464036a90df38a6659c0c9c6287403864640bf47fdf58a6659c0482b082f0b864640'
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization
from manual_lib import Builder
install_panelization(Builder,[True,2.4])
PTS=footprint_from_wkb(WKB,*ANCHOR)
T,_th=uv_transform(ANG)

def build(stage=3):
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.4); s.B.c=s.T(0,0)
    # Stage 1 massing: depth E-W x -10.7..10.7, facade width N-S y -13..13, front west
    s.prism([(-10.55,-12.9),(10.55,-12.9),(10.55,12.9),(-10.55,12.9)],0,EAVE,mat="wall")
    s.prism([(-11.25,-3.6),(-10.55,-3.6),(-10.55,3.6),(-11.25,3.6)],0,EAVE,mat="wall")  # centre bay projection
    s.box(-10.85,10.85,-13.2,13.2,EAVE,EAVE+0.4,"roof")                               # flat roof
    s.box(-11.45,-10.45,-3.85,3.85,10.55,11.35,"trim")                                # stone entablature
    s.roof_gable(-11.45,-10.45,-3.85,3.85,11.35,12.65,axis="u",over=0.12,gable="trim")  # pediment
    if stage<2: return s
    # Stage 2 openings/features
    W=((-10.55,12.9),(-10.55,-12.9))
    for t in (0.08,0.19,0.31,0.69,0.81,0.92):
        for z0,z1 in ((1.15,3.15),(4.55,7.05),(7.95,10.35)): s.win(W,t,1.25,z0,z1,"rect")
    C=((-11.25,3.6),(-11.25,-3.6))
    s.win(C,0.5,1.9,0.35,3.35,"door")                                                 # paired entry
    for z0,z1 in ((4.55,7.05),(7.95,10.35)):
        for t in (0.24,0.5,0.76): s.win(C,t,1.15,z0,z1,"rect")
    for seg in (((-10.55,12.9),(10.55,12.9)),((10.55,-12.9),(-10.55,-12.9))):
        for t in (0.14,0.32,0.5,0.68,0.86):
            for z0,z1 in ((1.15,3.15),(4.55,7.05),(7.95,10.35)): s.win(seg,t,1.2,z0,z1,"rect")
    E=((10.55,-12.9),(10.55,12.9))
    s.win(E,0.5,1.4,0.35,3.1,"door")
    for t in (0.12,0.28,0.72,0.88):
        for z0,z1 in ((1.15,3.15),(4.55,7.05),(7.95,10.35)): s.win(E,t,1.2,z0,z1,"rect")
    if stage<3: return s
    # Stage 3 refinement: podium rustication, piers, cornice, entry surround, balustrade
    s.band(-10.55,10.55,-12.9,12.9,0,3.65,mat="wall",off=0.06)
    for z in (0.75,1.5,2.25,3.0): s.band(-10.55,10.55,-12.9,12.9,z,z+0.1,mat="accent",off=0.08)
    s.band(-10.55,10.55,-12.9,12.9,10.75,11.4,mat="trim",off=0.14)                     # heavy stone cornice
    s.band(-10.55,10.55,-12.9,12.9,0,0.65,mat="trim",off=0.08)                         # stone foundation
    for v in (-12.55,-11.55,-3.85,3.85,11.55,12.55):                                   # brick piers W
        s.box(-10.85,-10.45,v-0.32,v+0.32,3.65,10.75,"wall")
        s.box(-10.92,-10.4,v-0.42,v+0.42,10.35,10.75,"trim")
        s.box(-10.92,-10.4,v-0.42,v+0.42,3.65,4.05,"trim")
    s.box(-11.55,-11.1,-1.55,1.55,3.35,3.85,"trim")                                    # entry cornice
    s.win(((-11.62,1.2),(-11.62,-1.2)),0.5,0.8,3.95,4.75,"disc")                       # cartouche approx
    s.rail(((-11.5,-1.7),(-11.5,1.7)),3.85,4.7,n=9)                                    # metal balustrade
    s.steps(((-11.25,3.6),(-11.25,-3.6)),0.5,w=3.0,top=0.35,n=3)
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Heights photo-estimated (see README); held pending independent judge.")
if __name__=="__main__":
    print(write_model(SPEC,build(3).B.g,HERE,"candidate",stage=3,extras={"held":True,"stage":3,"heldReason":'pending judge'}))
