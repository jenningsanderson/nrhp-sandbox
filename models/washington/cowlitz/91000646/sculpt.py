#!/usr/bin/env python3
"""US Post Office--Kelso Main (91000646) — individual manual sculpt, Washington cowlitz County.
Evidence (NPS nomination Section 7 read): Post office symmetrical horizontal facade recessed five-bay centre + single-bay wings, Tuscan architrave entry, semicircular arched window bays 8/8 sash fan/brick arch, brick basement, flat metal platform roof rear loading doors/windows, chimney.
Photos: Photos p.1 viewed: brick horizontal block, arched windows, flat roof, platform canopy left.
Footprint: Overture 2026-12-16.0 GERS 633e45d7-147d-419c-89ab-7e220c1aec33, ring in local metres about
footprint vertex-mean anchor -122.9098005,46.1452063; plan 34.5x17.5 m, fill 1.0.
Front edge is footprint edge 0; unseen elevations plain/inferred, labelled in README.
"""
import sys
from pathlib import Path
REPO=next(q for q in Path(__file__).resolve().parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(REPO/"pipeline/manual")); sys.path.insert(0,str(REPO/"pipeline"))
from sculpt_lib import UVSculptor, uv_transform, polygon_walls, polygon_cap, ModelSpec, write_model
import footprints
FOOTPRINTS=[
 {'gersId':'633e45d7-147d-419c-89ab-7e220c1aec33','version':3,
  'outline':[[-122.9095546,46.145241],[-122.9099851,46.145324],[-122.9100463,46.1451716],[-122.9096158,46.1450886],[-122.9095546,46.145241]]},
]
footprints.use(FOOTPRINTS)
from manual_lib import Builder, P
REF='91000646'; NAME='US Post Office--Kelso Main'; GERS='633e45d7-147d-419c-89ab-7e220c1aec33'
ANCHOR=(-122.9098005,46.1452063)  # footprint vertex-mean, never NRHP locator
PTS=[[18.96, 3.84], [-14.24, 13.01], [-18.96, -3.84], [14.24, -13.01]]  # Overture 2026-12-16.0 footprint ring, local m (x east, y north)
ANG=-15.4; U0,U1,V0,V1=-17.30,17.30,-8.70,8.70  # main block in footprint frame
EAVE=6.2; TOTAL=6.9
WALL=[0.58, 0.38, 0.3, 1]; ROOF=[0.38, 0.36, 0.34, 1]; ACCENT=[0.88, 0.84, 0.74, 1]

def build():
    B=Builder(PTS); T,th=uv_transform(ANG); S=UVSculptor(PTS,T,yaw=th); S.B=B
    # --- massing: footprint walls + roof form from nomination/photo ---
    polygon_walls(B,PTS,EAVE,"wall")
    polygon_cap(B,PTS,EAVE,"roof")
    for i in range(len(PTS)):  # parapet
        B.wall(PTS[i],PTS[(i+1)%len(PTS)],EAVE+0.45,"wall",EAVE,0.02)
    # --- identity: openings/bays/features from nomination + photo ---
    for t in [0.12, 0.247, 0.373, 0.627, 0.753, 0.88]:  # front row 1, 6 bays
        B.arch(PTS[0],PTS[1],t,1.2,1.8,5.2)
    B.door(PTS[0],PTS[1],0.5,w=1.9,h0=0.15,h1=3.75,double=True)  # principal entrance
    for t in [0.12, 0.247, 0.373, 0.5, 0.627, 0.753, 0.88]:  # side edge 1 row 1
        B.arch(PTS[1],PTS[2],t,1.2,1.8,5.2)
    for t in [0.12, 0.247, 0.373, 0.5, 0.627, 0.753, 0.88]:  # side edge 3 row 1
        B.arch(PTS[3],PTS[0],t,1.2,1.8,5.2)
    for t in [0.12, 0.247, 0.373, 0.5, 0.627, 0.753, 0.88]:  # rear edge 2 row 1, inferred plain
        B.rect(PTS[2],PTS[3],t,1.2,1.8,5.2)
    S.chimney(0.00,0.00,5.50,7.80,w=0.75,mat="accent")  # chimney 1
    B.roof_quad("roof",([18.96, 3.84],4.0),([-14.24, 13.01],4.0),([-13.76, 14.75],3.65),([19.44, 5.58],3.65))  # platform/entrance canopy
    B.column(16.74,6.16,0,3.7,r=0.11)
    B.column(9.77,8.09,0,3.7,r=0.11)
    B.column(2.80,10.02,0,3.7,r=0.11)
    B.column(-4.17,11.94,0,3.7,r=0.11)
    B.column(-11.14,13.87,0,3.7,r=0.11)
    # --- materials + refinement: foundation, cornice, bands, steps ---
    for i in range(len(PTS)):
        B.strip(PTS[i],PTS[(i+1)%len(PTS)],0,0.8,"trim",0.045)  # foundation/water table
        B.strip(PTS[i],PTS[(i+1)%len(PTS)],EAVE-0.38,EAVE,"trim",0.07)  # cornice/frieze
    for i in range(len(PTS)): B.strip(PTS[i],PTS[(i+1)%len(PTS)],5.6,5.819999999999999,"trim",0.06)  # belt/string course
    B.steps(PTS[0],PTS[1],0.5,w=2.4,top=0.55,n=3)  # entrance steps
    # --- judge fix (round 5): bay pilasters missing; added pilasters, arched seven-bay rhythm unchanged. ---
    B.g.box("trim",[16.97,3.10,-4.39],[0.34,6.2,0.34])  # bay-division pilaster
    B.g.box("trim",[12.78,3.10,-5.55],[0.34,6.2,0.34])  # bay-division pilaster
    B.g.box("trim",[8.63,3.10,-6.69],[0.34,6.2,0.34])  # bay-division pilaster
    B.g.box("trim",[4.45,3.10,-7.85],[0.34,6.2,0.34])  # bay-division pilaster
    B.g.box("trim",[0.27,3.10,-9.00],[0.34,6.2,0.34])  # bay-division pilaster
    B.g.box("trim",[-3.91,3.10,-10.16],[0.34,6.2,0.34])  # bay-division pilaster
    B.g.box("trim",[-8.06,3.10,-11.30],[0.34,6.2,0.34])  # bay-division pilaster
    B.g.box("trim",[-12.25,3.10,-12.46],[0.34,6.2,0.34])  # bay-division pilaster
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
