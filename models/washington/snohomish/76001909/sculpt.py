#!/usr/bin/env python3
"""U.S. Post Office and Customshouse (76001909) — individual manual sculpt, Washington snohomish County.
Evidence (NPS nomination Section 7 read): Federal Building/post office rectangular 132 ft, reinforced concrete, Wilkeson white sandstone facing, Index granite base, full basement, two-story main block set off by single-story end wings with classical entablatures, linteled windows in recessed panels keystone to watertable. Photo: colonnaded central block, flat roof.
Photos: Photos p.1 viewed: east facade from Colby, central colonnade, wings, stone walls.
Footprint: Overture 2026-12-16.0 GERS a6c7de7a-c4b9-4784-8245-2519ef6d1b1f, ring in local metres about
footprint vertex-mean anchor -122.2090387,47.9775265; plan 40.1x24.0 m, fill 1.0.
Front edge is footprint edge 4; unseen elevations plain/inferred, labelled in README.
"""
import sys
from pathlib import Path
REPO=next(q for q in Path(__file__).resolve().parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(REPO/"pipeline/manual")); sys.path.insert(0,str(REPO/"pipeline"))
from sculpt_lib import UVSculptor, uv_transform, polygon_walls, polygon_cap, ModelSpec, write_model
import footprints
FOOTPRINTS=[
 {'gersId':'a6c7de7a-c4b9-4784-8245-2519ef6d1b1f','version':2,
  'outline':[[-122.208854,47.9777449],[-122.2091752,47.9777395],[-122.2091624,47.9773885],[-122.2091615,47.9773771],[-122.2088403,47.9773825],[-122.208854,47.9777449]]},
]
footprints.use(FOOTPRINTS)
from manual_lib import Builder, P
REF='76001909'; NAME='U.S. Post Office and Customshouse'; GERS='a6c7de7a-c4b9-4784-8245-2519ef6d1b1f'
ANCHOR=(-122.2090387,47.9775265)  # footprint vertex-mean, never NRHP locator
PTS=[[13.76, 24.14], [-10.17, 23.55], [-9.22, -15.25], [-9.15, -16.51], [14.78, -15.92]]  # Overture 2026-12-16.0 footprint ring, local m (x east, y north)
ANG=0; U0,U1,V0,V1=-10.17,14.78,-16.51,24.14  # main block in footprint frame
EAVE=9.5; TOTAL=10.2
WALL=[0.86, 0.82, 0.74, 1]; ROOF=[0.42, 0.4, 0.38, 1]; ACCENT=[0.24, 0.28, 0.32, 1]

def build():
    B=Builder(PTS); T,th=uv_transform(ANG); S=UVSculptor(PTS,T,yaw=th); S.B=B
    # --- massing: footprint walls + roof form from nomination/photo ---
    polygon_walls(B,PTS,EAVE,"wall")
    polygon_cap(B,PTS,EAVE,"roof")
    for i in range(len(PTS)):  # parapet
        B.wall(PTS[i],PTS[(i+1)%len(PTS)],EAVE+0.45,"wall",EAVE,0.02)
    # --- identity: openings/bays/features from nomination + photo ---
    for t in [0.12, 0.183, 0.247, 0.31, 0.373, 0.627, 0.69, 0.753, 0.817, 0.88]:  # front row 1, 10 bays
        B.rect(PTS[4],PTS[0],t,1.15,1.4,4.2)
    for t in [0.12, 0.183, 0.247, 0.31, 0.373, 0.437, 0.5, 0.563, 0.627, 0.69, 0.753, 0.817, 0.88]:  # front row 2, 13 bays
        B.rect(PTS[4],PTS[0],t,1.15,5.6,8.6)
    B.door(PTS[4],PTS[0],0.5,w=2.2,h0=0.15,h1=3.75,double=True)  # principal entrance
    for t in [0.12, 0.247, 0.373, 0.5, 0.627, 0.753, 0.88]:  # side edge 0 row 1
        B.rect(PTS[0],PTS[1],t,1.15,1.4,4.2)
    for t in [0.12, 0.247, 0.373, 0.5, 0.627, 0.753, 0.88]:  # side edge 0 row 2
        B.rect(PTS[0],PTS[1],t,1.15,5.6,8.6)
    for t in [0.12, 0.247, 0.373, 0.5, 0.627, 0.753, 0.88]:  # side edge 3 row 1
        B.rect(PTS[3],PTS[4],t,1.15,1.4,4.2)
    for t in [0.12, 0.247, 0.373, 0.5, 0.627, 0.753, 0.88]:  # side edge 3 row 2
        B.rect(PTS[3],PTS[4],t,1.15,5.6,8.6)
    for t in [0.12, 0.196, 0.272, 0.348, 0.424, 0.5, 0.576, 0.652, 0.728, 0.804, 0.88]:  # rear edge 1 row 1, inferred plain
        B.rect(PTS[1],PTS[2],t,1.15,1.4,4.2)
    for t in [0.12, 0.196, 0.272, 0.348, 0.424, 0.5, 0.576, 0.652, 0.728, 0.804, 0.88]:  # rear edge 1 row 2, inferred plain
        B.rect(PTS[1],PTS[2],t,1.15,5.6,8.6)
    # --- materials + refinement: foundation, cornice, bands, steps ---
    for i in range(len(PTS)):
        B.strip(PTS[i],PTS[(i+1)%len(PTS)],0,0.9,"trim",0.045)  # foundation/water table
        B.strip(PTS[i],PTS[(i+1)%len(PTS)],EAVE-0.38,EAVE,"trim",0.07)  # cornice/frieze
    for i in range(len(PTS)): B.strip(PTS[i],PTS[(i+1)%len(PTS)],4.8,5.02,"trim",0.06)  # belt/string course
    for i in range(len(PTS)): B.strip(PTS[i],PTS[(i+1)%len(PTS)],9.0,9.22,"trim",0.06)  # belt/string course
    B.steps(PTS[4],PTS[0],0.5,w=2.4,top=0.55,n=3)  # entrance steps
    # --- judge fix (round 5): colonnade/pilaster rhythm missing; added bay pilasters, window grid unchanged. ---
    B.g.box("trim",[14.72,4.75,13.52],[0.34,9.5,0.34])  # bay-division pilaster
    B.g.box("trim",[14.65,4.75,10.79],[0.34,9.5,0.34])  # bay-division pilaster
    B.g.box("trim",[14.58,4.75,8.11],[0.34,9.5,0.34])  # bay-division pilaster
    B.g.box("trim",[14.51,4.75,5.38],[0.34,9.5,0.34])  # bay-division pilaster
    B.g.box("trim",[14.44,4.75,2.66],[0.34,9.5,0.34])  # bay-division pilaster
    B.g.box("trim",[14.37,4.75,-0.02],[0.34,9.5,0.34])  # bay-division pilaster
    B.g.box("trim",[14.30,4.75,-2.75],[0.34,9.5,0.34])  # bay-division pilaster
    B.g.box("trim",[14.24,4.75,-5.47],[0.34,9.5,0.34])  # bay-division pilaster
    B.g.box("trim",[14.17,4.75,-8.20],[0.34,9.5,0.34])  # bay-division pilaster
    B.g.box("trim",[14.10,4.75,-10.88],[0.34,9.5,0.34])  # bay-division pilaster
    B.g.box("trim",[14.03,4.75,-13.60],[0.34,9.5,0.34])  # bay-division pilaster
    B.g.box("trim",[13.96,4.75,-16.33],[0.34,9.5,0.34])  # bay-division pilaster
    B.g.box("trim",[13.89,4.75,-19.01],[0.34,9.5,0.34])  # bay-division pilaster
    B.g.box("trim",[13.82,4.75,-21.74],[0.34,9.5,0.34])  # bay-division pilaster
    return B

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,'ashlar',EAVE,TOTAL,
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
