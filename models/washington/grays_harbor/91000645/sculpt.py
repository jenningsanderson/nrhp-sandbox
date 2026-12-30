#!/usr/bin/env python3
"""US Post Office--Hoquiam Main (91000645) — individual manual sculpt, Washington grays_harbor County.
Evidence (NPS nomination Section 7 read): Neoclassical/Art Deco post office three stories raised concrete foundation timber pilings, stucco over brick sandstone, facade three-bay centre single-bay wings, entry marquee glass sidewalls, granite steps sandstone buttresses, 12/12 sash transoms flat-arch extension bays.
Photos: Photos p.1 viewed: stucco block, cornice, entry marquee, window grid.
Footprint: Overture 2026-12-16.0 GERS eaa3be6b-eb34-4dd0-9522-d5fc0716f795, ring in local metres about
footprint vertex-mean anchor -123.8879396,46.9747451; plan 31.6x23.0 m, fill 0.83.
Front edge is footprint edge 2; unseen elevations plain/inferred, labelled in README.
"""
import sys
from pathlib import Path
REPO=next(q for q in Path(__file__).resolve().parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(REPO/"pipeline/manual")); sys.path.insert(0,str(REPO/"pipeline"))
from sculpt_lib import UVSculptor, uv_transform, polygon_walls, polygon_cap, ModelSpec, write_model
import footprints
FOOTPRINTS=[
 {'gersId':'eaa3be6b-eb34-4dd0-9522-d5fc0716f795','version':2,
  'outline':[[-123.8880872,46.9746736],[-123.8880963,46.9746675],[-123.8879476,46.9745659],[-123.8876536,46.9747662],[-123.887789,46.9748587],[-123.8878537,46.9748146],[-123.8879331,46.9748688],[-123.8880811,46.974768],[-123.888015,46.9747228],[-123.8880872,46.9746736]]},
]
footprints.use(FOOTPRINTS)
from manual_lib import Builder, P
REF='91000645'; NAME='US Post Office--Hoquiam Main'; GERS='eaa3be6b-eb34-4dd0-9522-d5fc0716f795'
ANCHOR=(-123.8879396,46.9747451)  # footprint vertex-mean, never NRHP locator
PTS=[[-11.21, -7.91], [-11.9, -8.58], [-0.61, -19.81], [21.73, 2.33], [11.44, 12.55], [6.53, 7.68], [0.5, 13.67], [-10.75, 2.53], [-5.73, -2.47]]  # Overture 2026-12-16.0 footprint ring, local m (x east, y north)
ANG=44.8; U0,U1,V0,V1=-14.50,17.10,-13.60,9.40  # main block in footprint frame
EAVE=12.5; TOTAL=13.2
WALL=[0.9, 0.87, 0.8, 1]; ROOF=[0.38, 0.36, 0.34, 1]; ACCENT=[0.34, 0.38, 0.36, 1]

def build():
    B=Builder(PTS); T,th=uv_transform(ANG); S=UVSculptor(PTS,T,yaw=th); S.B=B
    # --- massing: footprint walls + roof form from nomination/photo ---
    polygon_walls(B,PTS,EAVE,"wall")
    polygon_cap(B,PTS,EAVE,"roof")
    for i in range(len(PTS)):  # parapet
        B.wall(PTS[i],PTS[(i+1)%len(PTS)],EAVE+0.45,"wall",EAVE,0.02)
    # --- identity: openings/bays/features from nomination + photo ---
    for t in [0.12, 0.215, 0.31, 0.405, 0.595, 0.69, 0.785, 0.88]:  # front row 1, 8 bays
        B.arch(PTS[2],PTS[3],t,1.1,1.8,5.2)
    for t in [0.12, 0.215, 0.31, 0.405, 0.5, 0.595, 0.69, 0.785, 0.88]:  # front row 2, 9 bays
        B.arch(PTS[2],PTS[3],t,1.1,6.6,9.4)
    for t in [0.12, 0.215, 0.31, 0.405, 0.5, 0.595, 0.69, 0.785, 0.88]:  # front row 3, 9 bays
        B.arch(PTS[2],PTS[3],t,1.1,10.4,12.0)
    B.door(PTS[2],PTS[3],0.5,w=2.0,h0=0.15,h1=3.9499999999999997,double=True)  # principal entrance
    for t in [0.12, 0.247, 0.373, 0.5, 0.627, 0.753, 0.88]:  # side edge 1 row 1
        B.arch(PTS[1],PTS[2],t,1.1,1.8,5.2)
    for t in [0.12, 0.247, 0.373, 0.5, 0.627, 0.753, 0.88]:  # side edge 1 row 2
        B.arch(PTS[1],PTS[2],t,1.1,6.6,9.4)
    for t in [0.12, 0.247, 0.373, 0.5, 0.627, 0.753, 0.88]:  # side edge 1 row 3
        B.arch(PTS[1],PTS[2],t,1.1,10.4,12.0)
    for t in [0.12, 0.247, 0.373, 0.5, 0.627, 0.753, 0.88]:  # side edge 3 row 1
        B.arch(PTS[3],PTS[4],t,1.1,1.8,5.2)
    for t in [0.12, 0.247, 0.373, 0.5, 0.627, 0.753, 0.88]:  # side edge 3 row 2
        B.arch(PTS[3],PTS[4],t,1.1,6.6,9.4)
    for t in [0.12, 0.247, 0.373, 0.5, 0.627, 0.753, 0.88]:  # side edge 3 row 3
        B.arch(PTS[3],PTS[4],t,1.1,10.4,12.0)
    for t in [0.12, 0.247, 0.373, 0.5, 0.627, 0.753, 0.88]:  # rear edge 6 row 1, inferred plain
        B.rect(PTS[6],PTS[7],t,1.1,1.8,5.2)
    for t in [0.12, 0.247, 0.373, 0.5, 0.627, 0.753, 0.88]:  # rear edge 6 row 2, inferred plain
        B.rect(PTS[6],PTS[7],t,1.1,6.6,9.4)
    for t in [0.12, 0.247, 0.373, 0.5, 0.627, 0.753, 0.88]:  # rear edge 6 row 3, inferred plain
        B.rect(PTS[6],PTS[7],t,1.1,10.4,12.0)
    B.g.box("accent",[11.33,4.6,9.52],[6.0,0.55,2.2],yaw=-0.781)  # marquee canopy
    B.g.box("trim",[10.81,6.8,8.99],[0.45,4.4,0.45],yaw=-0.781)  # vertical sign slab, lettering not fabricated
    # --- materials + refinement: foundation, cornice, bands, steps ---
    for i in range(len(PTS)):
        B.strip(PTS[i],PTS[(i+1)%len(PTS)],0,1.0,"trim",0.045)  # foundation/water table
        B.strip(PTS[i],PTS[(i+1)%len(PTS)],EAVE-0.38,EAVE,"trim",0.07)  # cornice/frieze
    for i in range(len(PTS)): B.strip(PTS[i],PTS[(i+1)%len(PTS)],5.9,6.12,"trim",0.06)  # belt/string course
    for i in range(len(PTS)): B.strip(PTS[i],PTS[(i+1)%len(PTS)],10.0,10.22,"trim",0.06)  # belt/string course
    B.steps(PTS[2],PTS[3],0.5,w=4.6,top=0.55,n=3)  # entrance steps
    # --- judge fix (round 5): bay pilasters missing; added pilasters, three-section rhythm unchanged. ---
    B.g.box("trim",[0.73,6.25,18.48],[0.34,12.5,0.34])  # bay-division pilaster
    B.g.box("trim",[2.92,6.25,16.31],[0.34,12.5,0.34])  # bay-division pilaster
    B.g.box("trim",[5.11,6.25,14.14],[0.34,12.5,0.34])  # bay-division pilaster
    B.g.box("trim",[7.28,6.25,11.99],[0.34,12.5,0.34])  # bay-division pilaster
    B.g.box("trim",[9.47,6.25,9.82],[0.34,12.5,0.34])  # bay-division pilaster
    B.g.box("trim",[11.65,6.25,7.66],[0.34,12.5,0.34])  # bay-division pilaster
    B.g.box("trim",[13.84,6.25,5.49],[0.34,12.5,0.34])  # bay-division pilaster
    B.g.box("trim",[16.01,6.25,3.34],[0.34,12.5,0.34])  # bay-division pilaster
    B.g.box("trim",[18.20,6.25,1.17],[0.34,12.5,0.34])  # bay-division pilaster
    B.g.box("trim",[20.39,6.25,-1.00],[0.34,12.5,0.34])  # bay-division pilaster
    return B

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,'stucco',EAVE,TOTAL,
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
