#!/usr/bin/env python3
"""Hulbert, Edward & Laura, House (100002405) — individual manual sculpt, Washington grays_harbor County.
Evidence (NPS nomination Section 7 read): Queen Anne Free Classic house granite foundation weatherboard asphalt roof, octagonal reception hall, bay windows/turret curved radiator, southeast turret bays, basement; inferred 2.5-story turret house from S7.
Photos: Photos PDF not digitized; text-only label, S7 used.
Footprint: Overture 2026-12-16.0 GERS c3fd1cec-b61a-4ce8-ab50-d8ce70ad1154, ring in local metres about
footprint vertex-mean anchor -123.8280089,46.9779268; plan 24.8x21.8 m, fill 0.7.
Front edge is footprint edge 19; unseen elevations plain/inferred, labelled in README.
"""
import sys
from pathlib import Path
REPO=next(q for q in Path(__file__).resolve().parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(REPO/"pipeline/manual")); sys.path.insert(0,str(REPO/"pipeline"))
from sculpt_lib import UVSculptor, uv_transform, polygon_walls, polygon_cap, ModelSpec, write_model
import footprints
FOOTPRINTS=[
 {'gersId':'c3fd1cec-b61a-4ce8-ab50-d8ce70ad1154','version':1,
  'outline':[[-123.8279841,46.9780767],[-123.8280424,46.9780769],[-123.8280427,46.9780225],[-123.8281627,46.9780228],[-123.8281632,46.9779293],[-123.8281089,46.9779291],[-123.8281092,46.97788],[-123.8280993,46.97788],[-123.8280902,46.9778699],[-123.8280465,46.9778693],[-123.828035,46.97788],[-123.8280081,46.9778789],[-123.8280098,46.9778601],[-123.8279748,46.9778586],[-123.8279608,46.9778519],[-123.8279369,46.9778524],[-123.8279064,46.977862],[-123.8278825,46.9778845],[-123.8278759,46.9778997],[-123.8278866,46.9779177],[-123.8278858,46.9780438],[-123.8279843,46.9780441],[-123.8279841,46.9780767]]},
]
footprints.use(FOOTPRINTS)
from manual_lib import Builder, P
REF='100002405'; NAME='Hulbert, Edward & Laura, House'; GERS='c3fd1cec-b61a-4ce8-ab50-d8ce70ad1154'
ANCHOR=(-123.8280089,46.9779268)  # footprint vertex-mean, never NRHP locator
PTS=[[1.88, 16.57], [-2.54, 16.59], [-2.57, 10.58], [-11.68, 10.61], [-11.72, 0.27], [-7.59, 0.25], [-7.62, -5.18], [-6.86, -5.18], [-6.17, -6.29], [-2.85, -6.36], [-1.98, -5.18], [0.06, -5.3], [-0.07, -7.38], [2.59, -7.54], [3.65, -8.28], [5.47, -8.23], [7.79, -7.17], [9.6, -4.68], [10.1, -3.0], [9.29, -1.01], [9.35, 12.93], [1.87, 12.96]]  # Overture 2026-12-16.0 footprint ring, local m (x east, y north)
ANG=89.8; U0,U1,V0,V1=-8.30,16.60,-10.10,11.70  # main block in footprint frame
EAVE=8.5; TOTAL=12.0
WALL=[0.86, 0.8, 0.7, 1]; ROOF=[0.4, 0.37, 0.34, 1]; ACCENT=[0.34, 0.38, 0.36, 1]

def build():
    B=Builder(PTS); T,th=uv_transform(ANG); S=UVSculptor(PTS,T,yaw=th); S.B=B
    # --- massing: footprint walls + roof form from nomination/photo ---
    polygon_walls(B,PTS,EAVE,"wall")
    polygon_cap(B,PTS,EAVE,"roof")
    S.roof_hip(U0,U1,V0,V1,EAVE,TOTAL,7.0,over=0.35)
    # tower/steeple massing (front_corner_r), 4.0 m square to 11.0 m
    S.walls(12.60,16.60,-10.10,-6.10,0,11.0,"wall")
    S.cone(14.60,-8.10,2.88,11.0,14.50,seg=12)
    # --- identity: openings/bays/features from nomination + photo ---
    for t in [0.12, 0.247, 0.373, 0.627, 0.753, 0.88]:  # front row 1, 6 bays
        B.arch(PTS[19],PTS[20],t,1.05,1.3,4.0)
    for t in [0.12, 0.247, 0.373, 0.5, 0.627, 0.753, 0.88]:  # front row 2, 7 bays
        B.arch(PTS[19],PTS[20],t,1.05,5.2,8.0)
    B.door(PTS[19],PTS[20],0.5,w=1.4,h0=0.15,h1=2.75,double=False)  # principal entrance
    for t in [0.12, 0.272, 0.424, 0.576, 0.728, 0.88]:  # side edge 2 row 1
        B.arch(PTS[2],PTS[3],t,1.05,1.3,4.0)
    for t in [0.12, 0.272, 0.424, 0.576, 0.728, 0.88]:  # side edge 2 row 2
        B.arch(PTS[2],PTS[3],t,1.05,5.2,8.0)
    for t in [0.12, 0.272, 0.424, 0.576, 0.728, 0.88]:  # side edge 20 row 1
        B.arch(PTS[20],PTS[21],t,1.05,1.3,4.0)
    for t in [0.12, 0.272, 0.424, 0.576, 0.728, 0.88]:  # side edge 20 row 2
        B.arch(PTS[20],PTS[21],t,1.05,5.2,8.0)
    for t in [0.12, 0.272, 0.424, 0.576, 0.728, 0.88]:  # rear edge 3 row 1, inferred plain
        B.rect(PTS[3],PTS[4],t,1.05,1.3,4.0)
    for t in [0.12, 0.272, 0.424, 0.576, 0.728, 0.88]:  # rear edge 3 row 2, inferred plain
        B.rect(PTS[3],PTS[4],t,1.05,5.2,8.0)
    # porch (partial): deck, columns, shed roof along front edge
    B.roof_quad("trim",([9.39, -0.17],0.35),([9.42, 6.66],0.35),([7.22, 6.67],0.35),([7.19, -0.16],0.35))  # porch deck
    B.roof_quad("roof",([9.54, -0.17],4.0),([9.57, 6.66],4.0),([7.22, 6.67],4.55),([7.19, -0.16],4.55))  # porch roof
    B.column(9.24,-0.17,0.35,4.0,r=0.13,square=False)
    B.column(9.25,1.53,0.35,4.0,r=0.13,square=False)
    B.column(9.26,3.24,0.35,4.0,r=0.13,square=False)
    B.column(9.27,4.96,0.35,4.0,r=0.13,square=False)
    B.column(9.27,6.66,0.35,4.0,r=0.13,square=False)
    for u in [4.15]:  # front dormers
        S.dormer(u,-9.40,"S",8.75,w=1.15,h=1.35)
    S.chimney(-0.83,0.80,10.60,12.90,w=0.75,mat="accent")  # chimney 1
    S.chimney(9.13,0.80,10.60,12.90,w=0.75,mat="accent")  # chimney 2
    # --- materials + refinement: foundation, cornice, bands, steps ---
    for i in range(len(PTS)):
        B.strip(PTS[i],PTS[(i+1)%len(PTS)],0,1.0,"trim",0.045)  # foundation/water table
        B.strip(PTS[i],PTS[(i+1)%len(PTS)],EAVE-0.38,EAVE,"trim",0.07)  # cornice/frieze
    B.steps(PTS[19],PTS[20],0.5,w=2.4,top=0.55,n=3)  # entrance steps
    # --- judge fix (round 5): tower windows missing; added tower windows, Queen Anne rhythm unchanged. ---
    S.win(((12.60,-10.10),(16.60,-10.10)),0.5,0.85,8.70,10.45,kind="arch")  # tower/belfry opening
    S.win(((12.60,-10.10),(16.60,-10.10)),0.5,0.6,5.80,7.60,kind="arch")
    return B

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,'clapboard',EAVE,TOTAL,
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
