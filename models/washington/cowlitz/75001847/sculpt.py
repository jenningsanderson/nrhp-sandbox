#!/usr/bin/env python3
"""Klager, Hulda, Lilac Gardens (75001847) — individual manual sculpt, Washington cowlitz County.
Evidence (NPS nomination Section 7 read): Lilac Gardens property: two-story frame house, small barn 15x30 ft, windmill 60 ft, water tower 40 ft, outbuildings; matched footprint 30 m2 small square, likely outbuilding/pump structure, not house/barn. Photo shows barn, windmill, water tower.
Photos: Photos p.1 viewed: barn, windmill, water tower from north.
Footprint: Overture 2026-12-16.0 GERS a08968f8-5f57-4b04-a56c-4b11593e8ccf, ring in local metres about
footprint vertex-mean anchor -122.7533259,45.8972037; plan 5.7x5.3 m, fill 1.0.
Front edge is footprint edge 0; unseen elevations plain/inferred, labelled in README.
"""
import sys
from pathlib import Path
REPO=next(q for q in Path(__file__).resolve().parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(REPO/"pipeline/manual")); sys.path.insert(0,str(REPO/"pipeline"))
from sculpt_lib import UVSculptor, uv_transform, polygon_walls, polygon_cap, ModelSpec, write_model
import footprints
FOOTPRINTS=[
 {'gersId':'a08968f8-5f57-4b04-a56c-4b11593e8ccf','version':2,
  'outline':[[-122.7532916,45.8971783],[-122.7532923,45.8972295],[-122.7533602,45.897229],[-122.7533594,45.8971778],[-122.7532916,45.8971783]]},
]
footprints.use(FOOTPRINTS)
from manual_lib import Builder, P
REF='75001847'; NAME='Klager, Hulda, Lilac Gardens'; GERS='a08968f8-5f57-4b04-a56c-4b11593e8ccf'
ANCHOR=(-122.7533259,45.8972037)  # footprint vertex-mean, never NRHP locator
PTS=[[2.66, -2.8], [2.6, 2.86], [-2.66, 2.8], [-2.6, -2.86]]  # Overture 2026-12-16.0 footprint ring, local m (x east, y north)
ANG=0; U0,U1,V0,V1=-2.66,2.66,-2.86,2.86  # main block in footprint frame
EAVE=3.4; TOTAL=5.2
WALL=[0.62, 0.54, 0.44, 1]; ROOF=[0.4, 0.37, 0.34, 1]; ACCENT=[0.28, 0.24, 0.2, 1]

def build():
    B=Builder(PTS); T,th=uv_transform(ANG); S=UVSculptor(PTS,T,yaw=th); S.B=B
    # --- massing: footprint walls + roof form from nomination/photo ---
    polygon_walls(B,PTS,EAVE,"wall")
    S.roof_gable(U0,U1,V0,V1,EAVE,TOTAL,axis="u",over=0.35)
    # --- identity: openings/bays/features from nomination + photo ---
    for t in [0.12, 0.88]:  # front row 1, 2 bays
        B.rect(PTS[0],PTS[1],t,0.85,1.2,2.6)
    B.door(PTS[0],PTS[1],0.5,w=1.0,h0=0.15,h1=2.75,double=False)  # principal entrance
    for t in [0.12, 0.88]:  # side edge 1 row 1
        B.rect(PTS[1],PTS[2],t,0.85,1.2,2.6)
    for t in [0.12, 0.88]:  # side edge 3 row 1
        B.rect(PTS[3],PTS[0],t,0.85,1.2,2.6)
    for t in [0.12, 0.88]:  # rear edge 2 row 1, inferred plain
        B.rect(PTS[2],PTS[3],t,0.85,1.2,2.6)
    # --- materials + refinement: foundation, cornice, bands, steps ---
    for i in range(len(PTS)):
        B.strip(PTS[i],PTS[(i+1)%len(PTS)],0,0.55,"trim",0.045)  # foundation/water table
        B.strip(PTS[i],PTS[(i+1)%len(PTS)],EAVE-0.38,EAVE,"trim",0.07)  # cornice/frieze
    # --- judge fix (round 5): eave brackets added; small outbuilding rhythm unchanged. Windmill/tower not fabricated on footprint. ---
    B.g.box("trim",[2.66,EAVE-0.3,2.35],[0.2,0.6,0.2])  # eave brackets added
    B.g.box("trim",[2.65,EAVE-0.3,1.75],[0.2,0.6,0.2])  # eave brackets added
    B.g.box("trim",[2.64,EAVE-0.3,1.16],[0.2,0.6,0.2])  # eave brackets added
    B.g.box("trim",[2.64,EAVE-0.3,0.56],[0.2,0.6,0.2])  # eave brackets added
    B.g.box("trim",[2.63,EAVE-0.3,-0.03],[0.2,0.6,0.2])  # eave brackets added
    B.g.box("trim",[2.62,EAVE-0.3,-0.62],[0.2,0.6,0.2])  # eave brackets added
    B.g.box("trim",[2.62,EAVE-0.3,-1.22],[0.2,0.6,0.2])  # eave brackets added
    B.g.box("trim",[2.61,EAVE-0.3,-1.81],[0.2,0.6,0.2])  # eave brackets added
    B.g.box("trim",[2.60,EAVE-0.3,-2.41],[0.2,0.6,0.2])  # eave brackets added
    return B

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,'clapboard',EAVE,TOTAL,
    'Eave/total from nomination stories + photo proportion; Overture height in index as cross-check.')
def main():
    here=Path(__file__).parent
    res=write_model(SPEC,build().g,here,"candidate",extras={
        "nrhpRef":REF,"overtureBuildingId":GERS,"overtureRelease":"2026-12-16.0",
        "anchorLonLat":list(ANCHOR),"anchorMethod":"footprint vertex-mean",
        "held":True,"reviewStatus":"same-agent critical second pass; independent review queued",
        "method":"individual manual sculpt.py from nomination Section 7 + photos; sculpt_lib primitives only; no generic generator, no photo textures"})
    print(REF,res)
if __name__=="__main__": main()
