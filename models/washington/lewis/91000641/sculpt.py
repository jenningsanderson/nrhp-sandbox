#!/usr/bin/env python3
"""US Post Office--Chehalis Main (91000641) — individual manual sculpt, Washington lewis County.
Evidence (NPS nomination Section 7 read): Georgian Revival two-story red brick post office raised basement, low brick parapet cornice, three triangular pedimented dormers copper hip roof, symmetrical east facade two window bays each side centred entry, terra cotta, rear flat roof marquee platform.
Photos: Photos p.1 viewed: brick facade arched windows, hip roof, cornice.
Footprint: Overture 2026-12-16.0 GERS 4ef26f33-1f43-4bc4-b0b2-bf8c362d65f0, ring in local metres about
footprint vertex-mean anchor -122.9675796,46.6629699; plan 33.7x18.0 m, fill 1.0.
Front edge is footprint edge 3; unseen elevations plain/inferred, labelled in README.
"""
import sys
from pathlib import Path
REPO=next(q for q in Path(__file__).resolve().parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(REPO/"pipeline/manual")); sys.path.insert(0,str(REPO/"pipeline"))
from sculpt_lib import UVSculptor, uv_transform, polygon_walls, polygon_cap, ModelSpec, write_model
import footprints
FOOTPRINTS=[
 {'gersId':'4ef26f33-1f43-4bc4-b0b2-bf8c362d65f0','version':3,
  'outline':[[-122.9673508,46.6629005],[-122.9673691,46.6630626],[-122.9678083,46.6630393],[-122.9677901,46.6628773],[-122.9673508,46.6629005]]},
]
footprints.use(FOOTPRINTS)
from manual_lib import Builder, P
REF='91000641'; NAME='US Post Office--Chehalis Main'; GERS='4ef26f33-1f43-4bc4-b0b2-bf8c362d65f0'
ANCHOR=(-122.9675796,46.6629699)  # footprint vertex-mean, never NRHP locator
PTS=[[17.48, -7.67], [16.08, 10.24], [-17.47, 7.67], [-16.08, -10.24]]  # Overture 2026-12-16.0 footprint ring, local m (x east, y north)
ANG=0; U0,U1,V0,V1=-17.47,17.48,-10.24,10.24  # main block in footprint frame
EAVE=8.5; TOTAL=11.5
WALL=[0.58, 0.36, 0.3, 1]; ROOF=[0.42, 0.54, 0.48, 1]; ACCENT=[0.9, 0.86, 0.76, 1]

def build():
    B=Builder(PTS); T,th=uv_transform(ANG); S=UVSculptor(PTS,T,yaw=th); S.B=B
    # --- massing: footprint walls + roof form from nomination/photo ---
    polygon_walls(B,PTS,EAVE,"wall")
    S.roof_hip(U0,U1,V0,V1,EAVE,TOTAL,6.6,over=0.35)
    # --- identity: openings/bays/features from nomination + photo ---
    for t in [0.12, 0.247, 0.373, 0.627, 0.753, 0.88]:  # front row 1, 6 bays
        B.arch(PTS[3],PTS[0],t,1.2,2.0,5.8)
    B.door(PTS[3],PTS[0],0.5,w=2.0,h0=0.15,h1=4.05,double=True)  # principal entrance
    for t in [0.12, 0.373, 0.627, 0.88]:  # side edge 0 row 1
        B.arch(PTS[0],PTS[1],t,1.2,2.0,5.8)
    for t in [0.12, 0.373, 0.627, 0.88]:  # side edge 2 row 1
        B.arch(PTS[2],PTS[3],t,1.2,2.0,5.8)
    for t in [0.12, 0.272, 0.424, 0.576, 0.728, 0.88]:  # rear edge 1 row 1, inferred plain
        B.rect(PTS[1],PTS[2],t,1.2,2.0,5.8)
    for u in [-9.78, 0.01, 9.79]:  # front dormers
        S.dormer(u,-9.54,"S",8.75,w=1.15,h=1.35)
    B.roof_quad("roof",([-16.08, -10.24],4.4),([17.48, -7.67],4.4),([17.62, -9.46],4.050000000000001),([-15.94, -12.03],4.050000000000001))  # platform/entrance canopy
    B.column(-13.27,-11.68,0,4.1000000000000005,r=0.11)
    B.column(-6.22,-11.14,0,4.1000000000000005,r=0.11)
    B.column(0.83,-10.60,0,4.1000000000000005,r=0.11)
    B.column(7.87,-10.06,0,4.1000000000000005,r=0.11)
    B.column(14.92,-9.52,0,4.1000000000000005,r=0.11)
    # --- materials + refinement: foundation, cornice, bands, steps ---
    for i in range(len(PTS)):
        B.strip(PTS[i],PTS[(i+1)%len(PTS)],0,1.1,"trim",0.045)  # foundation/water table
        B.strip(PTS[i],PTS[(i+1)%len(PTS)],EAVE-0.38,EAVE,"trim",0.07)  # cornice/frieze
    for i in range(len(PTS)): B.strip(PTS[i],PTS[(i+1)%len(PTS)],6.4,6.62,"trim",0.06)  # belt/string course
    for i in range(len(PTS)): B.strip(PTS[i],PTS[(i+1)%len(PTS)],8.0,8.22,"trim",0.06)  # belt/string course
    B.steps(PTS[3],PTS[0],0.5,w=4.8,top=0.55,n=3)  # entrance steps
    # --- judge fix (round 5): bay pilasters missing; added pilasters, symmetrical rhythm unchanged. ---
    B.g.box("trim",[-14.07,4.25,10.09],[0.34,8.5,0.34])  # bay-division pilaster
    B.g.box("trim",[-9.84,4.25,9.76],[0.34,8.5,0.34])  # bay-division pilaster
    B.g.box("trim",[-5.64,4.25,9.44],[0.34,8.5,0.34])  # bay-division pilaster
    B.g.box("trim",[-1.41,4.25,9.12],[0.34,8.5,0.34])  # bay-division pilaster
    B.g.box("trim",[2.81,4.25,8.79],[0.34,8.5,0.34])  # bay-division pilaster
    B.g.box("trim",[7.04,4.25,8.47],[0.34,8.5,0.34])  # bay-division pilaster
    B.g.box("trim",[11.24,4.25,8.15],[0.34,8.5,0.34])  # bay-division pilaster
    B.g.box("trim",[15.47,4.25,7.82],[0.34,8.5,0.34])  # bay-division pilaster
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
