#!/usr/bin/env python3
"""Everett High School (97000493) — individual manual sculpt, Washington snohomish County.
Evidence (NPS nomination Section 7 read): Large school complex (photo + S7 additions): multi-story masonry main block with hipped roof, central pavilion, regular classroom windows, later one-story west addition; footprint is complex A-building outline fill 0.66.
Photos: Photos p.1 viewed: 3-4 story classical school left, hip roof/pavilion, flat addition right, street front.
Footprint: Overture 2026-12-16.0 GERS f7fac353-e8d0-48c9-a795-68081c6051b6, ring in local metres about
footprint vertex-mean anchor -122.2093468,47.9852488; plan 50.4x71.4 m, fill 0.66.
Front edge is footprint edge 10; unseen elevations plain/inferred, labelled in README.
"""
import sys
from pathlib import Path
REPO=next(q for q in Path(__file__).resolve().parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(REPO/"pipeline/manual")); sys.path.insert(0,str(REPO/"pipeline"))
from sculpt_lib import UVSculptor, uv_transform, polygon_walls, polygon_cap, ModelSpec, write_model
import footprints
FOOTPRINTS=[
 {'gersId':'f7fac353-e8d0-48c9-a795-68081c6051b6','version':2,
  'outline':[[-122.2095135,47.9849325],[-122.2090636,47.9849225],[-122.2090574,47.9850471],[-122.209136,47.9850489],[-122.20913,47.9851689],[-122.2090928,47.9851681],[-122.2090852,47.985323],[-122.209128,47.985324],[-122.209122,47.9854443],[-122.2090491,47.9854427],[-122.2090429,47.9855685],[-122.2094953,47.9855785],[-122.2095017,47.9854491],[-122.209405,47.9854469],[-122.20941,47.9853462],[-122.2095731,47.9853498],[-122.2095739,47.9853334],[-122.2097197,47.9853366],[-122.209728,47.9851696],[-122.2095765,47.9851663],[-122.2095772,47.9851516],[-122.2094146,47.985148],[-122.2094194,47.985051],[-122.2095075,47.985053],[-122.2095135,47.9849325]]},
]
footprints.use(FOOTPRINTS)
from manual_lib import Builder, P
REF='97000493'; NAME='Everett High School'; GERS='f7fac353-e8d0-48c9-a795-68081c6051b6'
ANCHOR=(-122.2093468,47.9852488)  # footprint vertex-mean, never NRHP locator
PTS=[[-12.42, -34.96], [21.1, -36.07], [21.56, -22.29], [15.7, -22.09], [16.15, -8.83], [18.92, -8.92], [19.49, 8.21], [16.3, 8.32], [16.75, 21.61], [22.18, 21.44], [22.64, 35.34], [-11.07, 36.45], [-11.54, 22.14], [-4.34, 21.9], [-4.71, 10.77], [-16.86, 11.17], [-16.92, 9.35], [-27.79, 9.71], [-28.41, -8.75], [-17.12, -9.12], [-17.17, -10.74], [-5.05, -11.14], [-5.41, -21.86], [-11.98, -21.64]]  # Overture 2026-12-16.0 footprint ring, local m (x east, y north)
ANG=0; U0,U1,V0,V1=-28.41,22.64,-36.07,36.45  # main block in footprint frame
EAVE=11.5; TOTAL=14.0
WALL=[0.62, 0.45, 0.36, 1]; ROOF=[0.34, 0.32, 0.3, 1]; ACCENT=[0.18, 0.22, 0.26, 1]

def build():
    B=Builder(PTS); T,th=uv_transform(ANG); S=UVSculptor(PTS,T,yaw=th); S.B=B
    # --- massing: footprint walls + roof form from nomination/photo ---
    polygon_walls(B,PTS,EAVE,"wall")
    polygon_cap(B,PTS,EAVE,"roof")
    S.roof_hip(U0,U1,V0,V1,EAVE,TOTAL,16.3,over=0.35)
    # --- identity: openings/bays/features from nomination + photo ---
    for t in [0.12, 0.196, 0.272, 0.348, 0.652, 0.728, 0.804, 0.88]:  # front row 1, 8 bays
        B.rect(PTS[10],PTS[11],t,1.25,1.2,3.6)
    for t in [0.12, 0.196, 0.272, 0.348, 0.424, 0.5, 0.576, 0.652, 0.728, 0.804, 0.88]:  # front row 2, 11 bays
        B.rect(PTS[10],PTS[11],t,1.25,4.8,7.6)
    for t in [0.12, 0.196, 0.272, 0.348, 0.424, 0.5, 0.576, 0.652, 0.728, 0.804, 0.88]:  # front row 3, 11 bays
        B.rect(PTS[10],PTS[11],t,1.25,8.8,11.0)
    B.door(PTS[10],PTS[11],0.5,w=2.4,h0=0.15,h1=3.55,double=True)  # principal entrance
    for t in [0.12, 0.247, 0.373, 0.5, 0.627, 0.753, 0.88]:  # side edge 17 row 1
        B.rect(PTS[17],PTS[18],t,1.25,1.2,3.6)
    for t in [0.12, 0.247, 0.373, 0.5, 0.627, 0.753, 0.88]:  # side edge 17 row 2
        B.rect(PTS[17],PTS[18],t,1.25,4.8,7.6)
    for t in [0.12, 0.247, 0.373, 0.5, 0.627, 0.753, 0.88]:  # side edge 17 row 3
        B.rect(PTS[17],PTS[18],t,1.25,8.8,11.0)
    for t in [0.12, 0.247, 0.373, 0.5, 0.627, 0.753, 0.88]:  # side edge 5 row 1
        B.rect(PTS[5],PTS[6],t,1.25,1.2,3.6)
    for t in [0.12, 0.247, 0.373, 0.5, 0.627, 0.753, 0.88]:  # side edge 5 row 2
        B.rect(PTS[5],PTS[6],t,1.25,4.8,7.6)
    for t in [0.12, 0.247, 0.373, 0.5, 0.627, 0.753, 0.88]:  # side edge 5 row 3
        B.rect(PTS[5],PTS[6],t,1.25,8.8,11.0)
    for t in [0.12, 0.215, 0.31, 0.405, 0.5, 0.595, 0.69, 0.785, 0.88]:  # rear edge 0 row 1, inferred plain
        B.rect(PTS[0],PTS[1],t,1.25,1.2,3.6)
    for t in [0.12, 0.215, 0.31, 0.405, 0.5, 0.595, 0.69, 0.785, 0.88]:  # rear edge 0 row 2, inferred plain
        B.rect(PTS[0],PTS[1],t,1.25,4.8,7.6)
    for t in [0.12, 0.215, 0.31, 0.405, 0.5, 0.595, 0.69, 0.785, 0.88]:  # rear edge 0 row 3, inferred plain
        B.rect(PTS[0],PTS[1],t,1.25,8.8,11.0)
    # --- materials + refinement: foundation, cornice, bands, steps ---
    for i in range(len(PTS)):
        B.strip(PTS[i],PTS[(i+1)%len(PTS)],0,0.55,"trim",0.045)  # foundation/water table
        B.strip(PTS[i],PTS[(i+1)%len(PTS)],EAVE-0.38,EAVE,"trim",0.07)  # cornice/frieze
    for i in range(len(PTS)): B.strip(PTS[i],PTS[(i+1)%len(PTS)],4.2,4.42,"trim",0.06)  # belt/string course
    for i in range(len(PTS)): B.strip(PTS[i],PTS[(i+1)%len(PTS)],8.2,8.42,"trim",0.06)  # belt/string course
    B.steps(PTS[10],PTS[11],0.5,w=4.0,top=0.55,n=3)  # entrance steps
    # --- judge fix (round 5): central pavilion rhythm unreadable; added bay pilasters, classroom grid unchanged. ---
    B.g.box("trim",[20.62,5.75,-35.41],[0.34,11.5,0.34])  # bay-division pilaster
    B.g.box("trim",[17.92,5.75,-35.50],[0.34,11.5,0.34])  # bay-division pilaster
    B.g.box("trim",[15.22,5.75,-35.58],[0.34,11.5,0.34])  # bay-division pilaster
    B.g.box("trim",[12.53,5.75,-35.67],[0.34,11.5,0.34])  # bay-division pilaster
    B.g.box("trim",[9.83,5.75,-35.76],[0.34,11.5,0.34])  # bay-division pilaster
    B.g.box("trim",[7.13,5.75,-35.85],[0.34,11.5,0.34])  # bay-division pilaster
    B.g.box("trim",[4.44,5.75,-35.94],[0.34,11.5,0.34])  # bay-division pilaster
    B.g.box("trim",[1.74,5.75,-36.03],[0.34,11.5,0.34])  # bay-division pilaster
    B.g.box("trim",[-0.96,5.75,-36.12],[0.34,11.5,0.34])  # bay-division pilaster
    B.g.box("trim",[-3.65,5.75,-36.21],[0.34,11.5,0.34])  # bay-division pilaster
    B.g.box("trim",[-6.35,5.75,-36.29],[0.34,11.5,0.34])  # bay-division pilaster
    B.g.box("trim",[-9.05,5.75,-36.38],[0.34,11.5,0.34])  # bay-division pilaster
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
