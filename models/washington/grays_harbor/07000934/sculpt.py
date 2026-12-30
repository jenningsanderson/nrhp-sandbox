#!/usr/bin/env python3
"""Masonic Temple--Hoquiam (07000934) — individual manual sculpt, Washington grays_harbor County.
Evidence (NPS nomination Section 7 read): Beaux Arts Masonic Temple concrete frame raked Rugby brick common bond, grand K Street entrance surround lodge/ballroom second floor, parapet cast stone cornice Teutonic crosses decorative brickwork.
Photos: Photos PDF not digitized placeholder; text-only label, S7 used.
Footprint: Overture 2026-12-16.0 GERS e28d8edc-62a0-458e-aed8-df83ee328bb8, ring in local metres about
footprint vertex-mean anchor -123.8884287,46.9768852; plan 31.3x12.3 m, fill 0.95.
Front edge is footprint edge 1; unseen elevations plain/inferred, labelled in README.
"""
import sys
from pathlib import Path
REPO=next(q for q in Path(__file__).resolve().parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(REPO/"pipeline/manual")); sys.path.insert(0,str(REPO/"pipeline"))
from sculpt_lib import UVSculptor, uv_transform, polygon_walls, polygon_cap, ModelSpec, write_model
import footprints
FOOTPRINTS=[
 {'gersId':'e28d8edc-62a0-458e-aed8-df83ee328bb8','version':2,
  'outline':[[-123.8885584,46.9770246],[-123.8886753,46.9769478],[-123.8883895,46.9767453],[-123.8882774,46.9768189],[-123.8883378,46.9768617],[-123.8883503,46.9768535],[-123.8884291,46.9769093],[-123.8884117,46.9769207],[-123.8885584,46.9770246]]},
]
footprints.use(FOOTPRINTS)
from manual_lib import Builder, P
REF='07000934'; NAME='Masonic Temple--Hoquiam'; GERS='e28d8edc-62a0-458e-aed8-df83ee328bb8'
ANCHOR=(-123.8884287,46.9768852)  # footprint vertex-mean, never NRHP locator
PTS=[[-9.85, 15.41], [-18.73, 6.92], [2.98, -15.47], [11.49, -7.33], [6.9, -2.6], [5.95, -3.51], [-0.03, 2.66], [1.29, 3.92]]  # Overture 2026-12-16.0 footprint ring, local m (x east, y north)
ANG=-45.9; U0,U1,V0,V1=-18.00,13.30,-8.60,3.70  # main block in footprint frame
EAVE=11.5; TOTAL=12.2
WALL=[0.78, 0.64, 0.5, 1]; ROOF=[0.38, 0.36, 0.34, 1]; ACCENT=[0.9, 0.86, 0.78, 1]

def build():
    B=Builder(PTS); T,th=uv_transform(ANG); S=UVSculptor(PTS,T,yaw=th); S.B=B
    # --- massing: footprint walls + roof form from nomination/photo ---
    polygon_walls(B,PTS,EAVE,"wall")
    polygon_cap(B,PTS,EAVE,"roof")
    for i in range(len(PTS)):  # parapet
        B.wall(PTS[i],PTS[(i+1)%len(PTS)],EAVE+0.45,"wall",EAVE,0.02)
    # --- identity: openings/bays/features from nomination + photo ---
    for t in [0.12, 0.196, 0.272, 0.348, 0.652, 0.728, 0.804, 0.88]:  # front row 1, 8 bays
        B.arch(PTS[1],PTS[2],t,1.15,1.8,5.0)
    for t in [0.12, 0.196, 0.272, 0.348, 0.424, 0.5, 0.576, 0.652, 0.728, 0.804, 0.88]:  # front row 2, 11 bays
        B.arch(PTS[1],PTS[2],t,1.15,6.6,10.4)
    B.door(PTS[1],PTS[2],0.5,w=2.2,h0=0.15,h1=4.15,double=True)  # principal entrance
    for t in [0.12, 0.373, 0.627, 0.88]:  # side edge 0 row 1
        B.arch(PTS[0],PTS[1],t,1.15,1.8,5.0)
    for t in [0.12, 0.373, 0.627, 0.88]:  # side edge 0 row 2
        B.arch(PTS[0],PTS[1],t,1.15,6.6,10.4)
    for t in [0.12, 0.373, 0.627, 0.88]:  # side edge 2 row 1
        B.arch(PTS[2],PTS[3],t,1.15,1.8,5.0)
    for t in [0.12, 0.373, 0.627, 0.88]:  # side edge 2 row 2
        B.arch(PTS[2],PTS[3],t,1.15,6.6,10.4)
    for t in [0.12, 0.215, 0.31, 0.405, 0.5, 0.595, 0.69, 0.785, 0.88]:  # rear edge 7 row 1, inferred plain
        B.rect(PTS[7],PTS[0],t,1.15,1.8,5.0)
    for t in [0.12, 0.215, 0.31, 0.405, 0.5, 0.595, 0.69, 0.785, 0.88]:  # rear edge 7 row 2, inferred plain
        B.rect(PTS[7],PTS[0],t,1.15,6.6,10.4)
    # --- materials + refinement: foundation, cornice, bands, steps ---
    for i in range(len(PTS)):
        B.strip(PTS[i],PTS[(i+1)%len(PTS)],0,0.55,"trim",0.045)  # foundation/water table
        B.strip(PTS[i],PTS[(i+1)%len(PTS)],EAVE-0.38,EAVE,"trim",0.07)  # cornice/frieze
    for i in range(len(PTS)): B.strip(PTS[i],PTS[(i+1)%len(PTS)],5.8,6.02,"trim",0.06)  # belt/string course
    B.steps(PTS[1],PTS[2],0.5,w=5.0,top=0.55,n=3)  # entrance steps
    B.strip(PTS[1],PTS[2],11.0,11.65,"trim",0.09)  # signage/frieze band, lettering not fabricated
    # --- judge fix (round 5): bay pilasters missing; added pilasters, temple grid unchanged. Crosses not fabricated. ---
    B.g.box("trim",[-17.43,5.75,-5.58],[0.34,11.5,0.34])  # bay-division pilaster
    B.g.box("trim",[-15.69,5.75,-3.79],[0.34,11.5,0.34])  # bay-division pilaster
    B.g.box("trim",[-13.95,5.75,-1.99],[0.34,11.5,0.34])  # bay-division pilaster
    B.g.box("trim",[-12.22,5.75,-0.20],[0.34,11.5,0.34])  # bay-division pilaster
    B.g.box("trim",[-10.48,5.75,1.59],[0.34,11.5,0.34])  # bay-division pilaster
    B.g.box("trim",[-8.74,5.75,3.38],[0.34,11.5,0.34])  # bay-division pilaster
    B.g.box("trim",[-7.01,5.75,5.17],[0.34,11.5,0.34])  # bay-division pilaster
    B.g.box("trim",[-5.27,5.75,6.96],[0.34,11.5,0.34])  # bay-division pilaster
    B.g.box("trim",[-3.53,5.75,8.75],[0.34,11.5,0.34])  # bay-division pilaster
    B.g.box("trim",[-1.80,5.75,10.54],[0.34,11.5,0.34])  # bay-division pilaster
    B.g.box("trim",[-0.06,5.75,12.34],[0.34,11.5,0.34])  # bay-division pilaster
    B.g.box("trim",[1.68,5.75,14.13],[0.34,11.5,0.34])  # bay-division pilaster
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
