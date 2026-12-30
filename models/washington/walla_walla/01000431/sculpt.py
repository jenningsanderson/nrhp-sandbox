#!/usr/bin/env python3
"""Waitsburg High School (01000431) — individual manual sculpt, Washington walla_walla County.
Evidence (NPS nomination Section 7 read): Renaissance Revival brick high school white terra cotta door/window/cornice Beaux-Arts trim, white concrete foundation basement windows, frieze/projecting cornice door crown, terra cotta belt course/parapet coping, wings/auditorium/1964 addition; photo long brick school arched windows, parapet, entries.
Photos: Photos p.1 viewed: school facade, arched grid, parapet.
Footprint: Overture 2026-12-16.0 GERS b7dd69fb-3b4a-459f-ac3f-6f345bbca1a0, ring in local metres about
footprint vertex-mean anchor -118.1527550,46.2672528; plan 44.5x39.9 m, fill 0.81.
Front edge is footprint edge 6; unseen elevations plain/inferred, labelled in README.
"""
import sys
from pathlib import Path
REPO=next(q for q in Path(__file__).resolve().parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(REPO/"pipeline/manual")); sys.path.insert(0,str(REPO/"pipeline"))
from sculpt_lib import UVSculptor, uv_transform, polygon_walls, polygon_cap, ModelSpec, write_model
import footprints
FOOTPRINTS=[
 {'gersId':'b7dd69fb-3b4a-459f-ac3f-6f345bbca1a0','version':3,
  'outline':[[-118.1526889,46.267414],[-118.1529201,46.2674117],[-118.1529187,46.2673429],[-118.1528885,46.2673432],[-118.1528841,46.2671271],[-118.1529298,46.2671266],[-118.1529282,46.2670505],[-118.1523497,46.2670562],[-118.1523553,46.2673295],[-118.1526871,46.2673262],[-118.1526889,46.267414]]},
]
footprints.use(FOOTPRINTS)
from manual_lib import Builder, P
REF='01000431'; NAME='Waitsburg High School'; GERS='b7dd69fb-3b4a-459f-ac3f-6f345bbca1a0'
ANCHOR=(-118.1527550,46.2672528)  # footprint vertex-mean, never NRHP locator
PTS=[[5.09, 17.82], [-12.7, 17.57], [-12.59, 9.96], [-10.27, 9.99], [-9.93, -13.89], [-13.45, -13.95], [-13.33, -22.36], [31.19, -21.73], [30.76, 8.48], [5.23, 8.11]]  # Overture 2026-12-16.0 footprint ring, local m (x east, y north)
ANG=0; U0,U1,V0,V1=-13.45,31.19,-22.36,17.82  # main block in footprint frame
EAVE=12.5; TOTAL=13.3
WALL=[0.58, 0.38, 0.3, 1]; ROOF=[0.38, 0.36, 0.34, 1]; ACCENT=[0.92, 0.89, 0.82, 1]

def build():
    B=Builder(PTS); T,th=uv_transform(ANG); S=UVSculptor(PTS,T,yaw=th); S.B=B
    # --- massing: footprint walls + roof form from nomination/photo ---
    polygon_walls(B,PTS,EAVE,"wall")
    polygon_cap(B,PTS,EAVE,"roof")
    for i in range(len(PTS)):  # parapet
        B.wall(PTS[i],PTS[(i+1)%len(PTS)],EAVE+0.45,"wall",EAVE,0.02)
    # --- identity: openings/bays/features from nomination + photo ---
    for t in [0.12, 0.174, 0.229, 0.283, 0.337, 0.391, 0.609, 0.663, 0.717, 0.771, 0.826, 0.88]:  # front row 1, 12 bays
        B.arch(PTS[6],PTS[7],t,1.15,1.8,5.0)
    for t in [0.12, 0.174, 0.229, 0.283, 0.337, 0.391, 0.446, 0.5, 0.554, 0.609, 0.663, 0.717, 0.771, 0.826, 0.88]:  # front row 2, 15 bays
        B.arch(PTS[6],PTS[7],t,1.15,6.6,10.6)
    B.door(PTS[6],PTS[7],0.5,w=2.4,h0=0.15,h1=4.3500000000000005,double=True)  # principal entrance
    for t in [0.12, 0.183, 0.247, 0.31, 0.373, 0.437, 0.5, 0.563, 0.627, 0.69, 0.753, 0.817, 0.88]:  # side edge 7 row 1
        B.arch(PTS[7],PTS[8],t,1.15,1.8,5.0)
    for t in [0.12, 0.183, 0.247, 0.31, 0.373, 0.437, 0.5, 0.563, 0.627, 0.69, 0.753, 0.817, 0.88]:  # side edge 7 row 2
        B.arch(PTS[7],PTS[8],t,1.15,6.6,10.6)
    for t in [0.12, 0.183, 0.247, 0.31, 0.373, 0.437, 0.5, 0.563, 0.627, 0.69, 0.753, 0.817, 0.88]:  # side edge 3 row 1
        B.arch(PTS[3],PTS[4],t,1.15,1.8,5.0)
    for t in [0.12, 0.183, 0.247, 0.31, 0.373, 0.437, 0.5, 0.563, 0.627, 0.69, 0.753, 0.817, 0.88]:  # side edge 3 row 2
        B.arch(PTS[3],PTS[4],t,1.15,6.6,10.6)
    for t in [0.12, 0.183, 0.247, 0.31, 0.373, 0.437, 0.5, 0.563, 0.627, 0.69, 0.753, 0.817, 0.88]:  # rear edge 8 row 1, inferred plain
        B.rect(PTS[8],PTS[9],t,1.15,1.8,5.0)
    for t in [0.12, 0.183, 0.247, 0.31, 0.373, 0.437, 0.5, 0.563, 0.627, 0.69, 0.753, 0.817, 0.88]:  # rear edge 8 row 2, inferred plain
        B.rect(PTS[8],PTS[9],t,1.15,6.6,10.6)
    # --- materials + refinement: foundation, cornice, bands, steps ---
    for i in range(len(PTS)):
        B.strip(PTS[i],PTS[(i+1)%len(PTS)],0,0.9,"trim",0.045)  # foundation/water table
        B.strip(PTS[i],PTS[(i+1)%len(PTS)],EAVE-0.38,EAVE,"trim",0.07)  # cornice/frieze
    for i in range(len(PTS)): B.strip(PTS[i],PTS[(i+1)%len(PTS)],5.8,6.02,"trim",0.06)  # belt/string course
    for i in range(len(PTS)): B.strip(PTS[i],PTS[(i+1)%len(PTS)],11.4,11.620000000000001,"trim",0.06)  # belt/string course
    B.steps(PTS[6],PTS[7],0.5,w=5.0,top=0.55,n=3)  # entrance steps
    B.strip(PTS[6],PTS[7],12.0,12.65,"trim",0.09)  # signage/frieze band, lettering not fabricated
    # --- judge fix (round 5): bay pilasters missing; added pilasters, school grid unchanged. ---
    B.g.box("trim",[-10.66,6.25,22.32],[0.34,12.5,0.34])  # bay-division pilaster
    B.g.box("trim",[-8.03,6.25,22.29],[0.34,12.5,0.34])  # bay-division pilaster
    B.g.box("trim",[-5.45,6.25,22.25],[0.34,12.5,0.34])  # bay-division pilaster
    B.g.box("trim",[-2.82,6.25,22.21],[0.34,12.5,0.34])  # bay-division pilaster
    B.g.box("trim",[-0.20,6.25,22.17],[0.34,12.5,0.34])  # bay-division pilaster
    B.g.box("trim",[2.39,6.25,22.14],[0.34,12.5,0.34])  # bay-division pilaster
    B.g.box("trim",[5.01,6.25,22.10],[0.34,12.5,0.34])  # bay-division pilaster
    B.g.box("trim",[7.64,6.25,22.06],[0.34,12.5,0.34])  # bay-division pilaster
    B.g.box("trim",[10.22,6.25,22.03],[0.34,12.5,0.34])  # bay-division pilaster
    B.g.box("trim",[12.85,6.25,21.99],[0.34,12.5,0.34])  # bay-division pilaster
    B.g.box("trim",[15.47,6.25,21.95],[0.34,12.5,0.34])  # bay-division pilaster
    B.g.box("trim",[18.06,6.25,21.92],[0.34,12.5,0.34])  # bay-division pilaster
    B.g.box("trim",[20.68,6.25,21.88],[0.34,12.5,0.34])  # bay-division pilaster
    B.g.box("trim",[23.31,6.25,21.84],[0.34,12.5,0.34])  # bay-division pilaster
    B.g.box("trim",[25.89,6.25,21.80],[0.34,12.5,0.34])  # bay-division pilaster
    B.g.box("trim",[28.52,6.25,21.77],[0.34,12.5,0.34])  # bay-division pilaster
    return B

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,'brick',EAVE,TOTAL,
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
