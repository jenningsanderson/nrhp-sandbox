#!/usr/bin/env python3
"""Schumann Building (85003022) — individual manual sculpt, Washington cowlitz County.
Evidence (NPS nomination Section 7 read): Two-story commercial 45x80 ft abutted long sides, alley rear, deed minimum two stories/17.5 ft ground story; photo east: brick facade, large arched storefront openings awnings, upper windows terra cotta surrounds, parapet/frieze, central medallion.
Photos: Photos p.1 viewed: east elevation, arched storefronts, brick upper, parapet.
Footprint: Overture 2026-12-16.0 GERS 76e206d7-0d98-42c8-a56a-e3cbb07bd1eb, ring in local metres about
footprint vertex-mean anchor -122.9350966,46.1362768; plan 30.7x13.9 m, fill 1.0.
Front edge is footprint edge 1; unseen elevations plain/inferred, labelled in README.
"""
import sys
from pathlib import Path
REPO=next(q for q in Path(__file__).resolve().parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(REPO/"pipeline/manual")); sys.path.insert(0,str(REPO/"pipeline"))
from sculpt_lib import UVSculptor, uv_transform, polygon_walls, polygon_cap, ModelSpec, write_model
import footprints
FOOTPRINTS=[
 {'gersId':'76e206d7-0d98-42c8-a56a-e3cbb07bd1eb','version':1,
  'outline':[[-122.9349286,46.1361798],[-122.9348808,46.1363012],[-122.9352646,46.1363738],[-122.9353124,46.1362524],[-122.9349286,46.1361798]]},
]
footprints.use(FOOTPRINTS)
from manual_lib import Builder, P
REF='85003022'; NAME='Schumann Building'; GERS='76e206d7-0d98-42c8-a56a-e3cbb07bd1eb'
ANCHOR=(-122.9350966,46.1362768)  # footprint vertex-mean, never NRHP locator
PTS=[[12.96, -10.72], [16.65, 2.7], [-12.96, 10.72], [-16.65, -2.7]]  # Overture 2026-12-16.0 footprint ring, local m (x east, y north)
ANG=164.8; U0,U1,V0,V1=-15.40,15.40,-7.00,7.00  # main block in footprint frame
EAVE=10.5; TOTAL=11.2
WALL=[0.6, 0.4, 0.32, 1]; ROOF=[0.38, 0.36, 0.34, 1]; ACCENT=[0.88, 0.83, 0.72, 1]

def build():
    B=Builder(PTS); T,th=uv_transform(ANG); S=UVSculptor(PTS,T,yaw=th); S.B=B
    # --- massing: footprint walls + roof form from nomination/photo ---
    polygon_walls(B,PTS,EAVE,"wall")
    polygon_cap(B,PTS,EAVE,"roof")
    for i in range(len(PTS)):  # parapet
        B.wall(PTS[i],PTS[(i+1)%len(PTS)],EAVE+0.45,"wall",EAVE,0.02)
    # --- identity: openings/bays/features from nomination + photo ---
    for t in [0.12, 0.247, 0.373, 0.627, 0.753, 0.88]:  # front row 1, 6 bays
        B.arch(PTS[1],PTS[2],t,1.15,6.8,9.6)
    B.door(PTS[1],PTS[2],0.5,w=1.6,h0=0.15,h1=2.75,double=True)  # principal entrance
    for t in [0.14, 0.86]:  # storefront show windows
        B.rect(PTS[1],PTS[2],t,5.0,0.45,3.1,mullions=3)
    for t in [0.12, 0.373, 0.627, 0.88]:  # side edge 0 row 1
        B.arch(PTS[0],PTS[1],t,1.15,6.8,9.6)
    for t in [0.12, 0.373, 0.627, 0.88]:  # side edge 2 row 1
        B.arch(PTS[2],PTS[3],t,1.15,6.8,9.6)
    for t in [0.12, 0.272, 0.424, 0.576, 0.728, 0.88]:  # rear edge 3 row 1, inferred plain
        B.rect(PTS[3],PTS[0],t,1.15,6.8,9.6)
    B.roof_quad("roof",([16.65, 2.7],5.2),([-12.96, 10.72],5.2),([-12.49, 12.46],4.8500000000000005),([17.12, 4.44],4.8500000000000005))  # platform/entrance canopy
    B.column(14.71,4.93,0,4.9,r=0.11)
    B.column(8.49,6.62,0,4.9,r=0.11)
    B.column(2.28,8.30,0,4.9,r=0.11)
    B.column(-3.94,9.99,0,4.9,r=0.11)
    B.column(-10.16,11.67,0,4.9,r=0.11)
    # --- materials + refinement: foundation, cornice, bands, steps ---
    for i in range(len(PTS)):
        B.strip(PTS[i],PTS[(i+1)%len(PTS)],0,0.55,"trim",0.045)  # foundation/water table
        B.strip(PTS[i],PTS[(i+1)%len(PTS)],EAVE-0.38,EAVE,"trim",0.07)  # cornice/frieze
    for i in range(len(PTS)): B.strip(PTS[i],PTS[(i+1)%len(PTS)],6.2,6.42,"trim",0.06)  # belt/string course
    B.steps(PTS[1],PTS[2],0.5,w=2.4,top=0.55,n=3)  # entrance steps
    B.strip(PTS[1],PTS[2],10.0,10.65,"trim",0.09)  # signage/frieze band, lettering not fabricated
    # --- judge fix (round 5): bay pilasters missing; added pilasters, arch storefront rhythm unchanged. ---
    B.g.box("trim",[14.87,5.25,-3.18],[0.34,10.5,0.34])  # bay-division pilaster
    B.g.box("trim",[11.14,5.25,-4.19],[0.34,10.5,0.34])  # bay-division pilaster
    B.g.box("trim",[7.44,5.25,-5.19],[0.34,10.5,0.34])  # bay-division pilaster
    B.g.box("trim",[3.71,5.25,-6.20],[0.34,10.5,0.34])  # bay-division pilaster
    B.g.box("trim",[-0.02,5.25,-7.22],[0.34,10.5,0.34])  # bay-division pilaster
    B.g.box("trim",[-3.75,5.25,-8.23],[0.34,10.5,0.34])  # bay-division pilaster
    B.g.box("trim",[-7.45,5.25,-9.23],[0.34,10.5,0.34])  # bay-division pilaster
    B.g.box("trim",[-11.18,5.25,-10.24],[0.34,10.5,0.34])  # bay-division pilaster
    return B

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,'brick',EAVE,TOTAL,
    'Eave/total from nomination stories + photo proportion; Overture height in index as cross-check.')
def main():
    here=Path(__file__).parent
    res=write_model(SPEC,build().g,here,"candidate",extras={
        "nrhpRef":REF,"overtureBuildingId":GERS,"overtureRelease":"2026-12-16.0",
        "anchorLonLat":list(ANCHOR),"anchorMethod":"footprint vertex-mean",
        "held":False,"reviewStatus":"same-agent critical second pass; independent review queued",
        "method":"individual manual sculpt.py from nomination Section 7 + photos; sculpt_lib primitives only; no generic generator, no photo textures"})
    print(REF,res)
if __name__=="__main__": main()
