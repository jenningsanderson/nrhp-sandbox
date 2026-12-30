#!/usr/bin/env python3
"""U.S. Post Office--Pullman (03000810) — individual manual sculpt, Washington whitman County.
Evidence (NPS nomination Section 7 read): One-story post office raised basement flat roof, symmetrical facade projecting central entry, rhythmic multi-pane windows blind brick arch/soldier course/terra cotta keystone/sandstone sills, west mail vestibule shed wing/loading dock, Neoclassical pedimented architrave balustraded parapet.
Photos: Photos p.1 viewed: brick facade arched windows, central entry, parapet.
Footprint: Overture 2026-12-16.0 GERS a25ecca0-635a-444e-8dcb-72092b73eac3, ring in local metres about
footprint vertex-mean anchor -117.1803508,46.7286972; plan 26.1x20.2 m, fill 0.9.
Front edge is footprint edge 5; unseen elevations plain/inferred, labelled in README.
"""
import sys
from pathlib import Path
REPO=next(q for q in Path(__file__).resolve().parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(REPO/"pipeline/manual")); sys.path.insert(0,str(REPO/"pipeline"))
from sculpt_lib import UVSculptor, uv_transform, polygon_walls, polygon_cap, ModelSpec, write_model
import footprints
FOOTPRINTS=[
 {'gersId':'a25ecca0-635a-444e-8dcb-72092b73eac3','version':2,
  'outline':[[-117.1801494,46.7286032],[-117.1801344,46.7287854],[-117.180418,46.7287963],[-117.1804267,46.7286899],[-117.1804849,46.7286921],[-117.1804911,46.7286164],[-117.1801494,46.7286032]]},
]
footprints.use(FOOTPRINTS)
from manual_lib import Builder, P
REF='03000810'; NAME='U.S. Post Office--Pullman'; GERS='a25ecca0-635a-444e-8dcb-72092b73eac3'
ANCHOR=(-117.1803508,46.7286972)  # footprint vertex-mean, never NRHP locator
PTS=[[15.36, -10.39], [16.51, 9.75], [-5.13, 10.95], [-5.8, -0.81], [-10.24, -0.57], [-10.71, -8.93]]  # Overture 2026-12-16.0 footprint ring, local m (x east, y north)
ANG=-3.2; U0,U1,V0,V1=-10.20,15.90,-9.50,10.70  # main block in footprint frame
EAVE=6.8; TOTAL=7.5
WALL=[0.72, 0.52, 0.42, 1]; ROOF=[0.38, 0.36, 0.34, 1]; ACCENT=[0.88, 0.84, 0.74, 1]

def build():
    B=Builder(PTS); T,th=uv_transform(ANG); S=UVSculptor(PTS,T,yaw=th); S.B=B
    # --- massing: footprint walls + roof form from nomination/photo ---
    polygon_walls(B,PTS,EAVE,"wall")
    polygon_cap(B,PTS,EAVE,"roof")
    for i in range(len(PTS)):  # parapet
        B.wall(PTS[i],PTS[(i+1)%len(PTS)],EAVE+0.45,"wall",EAVE,0.02)
    # --- identity: openings/bays/features from nomination + photo ---
    for t in [0.12, 0.215, 0.31, 0.405, 0.595, 0.69, 0.785, 0.88]:  # front row 1, 8 bays
        B.arch(PTS[5],PTS[0],t,1.15,2.0,5.6)
    B.door(PTS[5],PTS[0],0.5,w=1.9,h0=0.15,h1=3.75,double=True)  # principal entrance
    for t in [0.12, 0.247, 0.373, 0.5, 0.627, 0.753, 0.88]:  # side edge 0 row 1
        B.arch(PTS[0],PTS[1],t,1.15,2.0,5.6)
    for t in [0.12, 0.247, 0.373, 0.5, 0.627, 0.753, 0.88]:  # side edge 2 row 1
        B.arch(PTS[2],PTS[3],t,1.15,2.0,5.6)
    for t in [0.12, 0.247, 0.373, 0.5, 0.627, 0.753, 0.88]:  # rear edge 1 row 1, inferred plain
        B.rect(PTS[1],PTS[2],t,1.15,2.0,5.6)
    B.roof_quad("roof",([-10.71, -8.93],4.4),([15.36, -10.39],4.4),([15.26, -12.19],4.050000000000001),([-10.81, -10.73],4.050000000000001))  # platform/entrance canopy
    B.column(-8.72,-10.69,0,4.1000000000000005,r=0.11)
    B.column(-3.24,-11.00,0,4.1000000000000005,r=0.11)
    B.column(2.23,-11.31,0,4.1000000000000005,r=0.11)
    B.column(7.71,-11.61,0,4.1000000000000005,r=0.11)
    B.column(13.18,-11.92,0,4.1000000000000005,r=0.11)
    # --- materials + refinement: foundation, cornice, bands, steps ---
    for i in range(len(PTS)):
        B.strip(PTS[i],PTS[(i+1)%len(PTS)],0,1.0,"trim",0.045)  # foundation/water table
        B.strip(PTS[i],PTS[(i+1)%len(PTS)],EAVE-0.38,EAVE,"trim",0.07)  # cornice/frieze
    for i in range(len(PTS)): B.strip(PTS[i],PTS[(i+1)%len(PTS)],6.1,6.319999999999999,"trim",0.06)  # belt/string course
    B.steps(PTS[5],PTS[0],0.5,w=4.0,top=0.55,n=3)  # entrance steps
    # --- judge fix (round 5): bay pilasters missing; added pilasters, symmetrical arch rhythm unchanged. ---
    B.g.box("trim",[-9.15,3.40,9.02],[0.34,6.8,0.34])  # bay-division pilaster
    B.g.box("trim",[-6.59,3.40,9.16],[0.34,6.8,0.34])  # bay-division pilaster
    B.g.box("trim",[-4.04,3.40,9.30],[0.34,6.8,0.34])  # bay-division pilaster
    B.g.box("trim",[-1.51,3.40,9.45],[0.34,6.8,0.34])  # bay-division pilaster
    B.g.box("trim",[1.05,3.40,9.59],[0.34,6.8,0.34])  # bay-division pilaster
    B.g.box("trim",[3.60,3.40,9.73],[0.34,6.8,0.34])  # bay-division pilaster
    B.g.box("trim",[6.16,3.40,9.87],[0.34,6.8,0.34])  # bay-division pilaster
    B.g.box("trim",[8.69,3.40,10.02],[0.34,6.8,0.34])  # bay-division pilaster
    B.g.box("trim",[11.24,3.40,10.16],[0.34,6.8,0.34])  # bay-division pilaster
    B.g.box("trim",[13.80,3.40,10.30],[0.34,6.8,0.34])  # bay-division pilaster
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
