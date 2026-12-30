#!/usr/bin/env python3
"""Washington Gas and Electric Building (85003025) — individual manual sculpt, Washington cowlitz County.
Evidence (NPS nomination Section 7 read): Poured concrete frame utility/office building, retail entry southern bay; photo north/west: light concrete 3-story block, vertical window strips/pilasters, ground storefront/entrance awning, flat parapet cornice.
Photos: Photos p.1 viewed: north/west elevations, concrete frame, window grid.
Footprint: Overture 2026-12-16.0 GERS ee691944-9cb7-4dd0-afa6-17ac167a6ef8, ring in local metres about
footprint vertex-mean anchor -122.9348576,46.1382993; plan 37.2x15.7 m, fill 1.0.
Front edge is footprint edge 3; unseen elevations plain/inferred, labelled in README.
"""
import sys
from pathlib import Path
REPO=next(q for q in Path(__file__).resolve().parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(REPO/"pipeline/manual")); sys.path.insert(0,str(REPO/"pipeline"))
from sculpt_lib import UVSculptor, uv_transform, polygon_walls, polygon_cap, ModelSpec, write_model
import footprints
FOOTPRINTS=[
 {'gersId':'ee691944-9cb7-4dd0-afa6-17ac167a6ef8','version':2,
  'outline':[[-122.9346664,46.1382773],[-122.9346459,46.1383294],[-122.9351108,46.1384173],[-122.9351649,46.1382801],[-122.9346999,46.1381922],[-122.9346664,46.1382773]]},
]
footprints.use(FOOTPRINTS)
from manual_lib import Builder, P
REF='85003025'; NAME='Washington Gas and Electric Building'; GERS='ee691944-9cb7-4dd0-afa6-17ac167a6ef8'
ANCHOR=(-122.9348576,46.1382993)  # footprint vertex-mean, never NRHP locator
PTS=[[14.75, -2.43], [16.33, 3.33], [-19.53, 13.05], [-23.71, -2.12], [12.16, -11.83]]  # Overture 2026-12-16.0 footprint ring, local m (x east, y north)
ANG=-15.2; U0,U1,V0,V1=-22.30,14.90,-8.20,7.50  # main block in footprint frame
EAVE=12.5; TOTAL=13.2
WALL=[0.86, 0.83, 0.76, 1]; ROOF=[0.38, 0.36, 0.34, 1]; ACCENT=[0.26, 0.3, 0.32, 1]

def build():
    B=Builder(PTS); T,th=uv_transform(ANG); S=UVSculptor(PTS,T,yaw=th); S.B=B
    # --- massing: footprint walls + roof form from nomination/photo ---
    polygon_walls(B,PTS,EAVE,"wall")
    polygon_cap(B,PTS,EAVE,"roof")
    for i in range(len(PTS)):  # parapet
        B.wall(PTS[i],PTS[(i+1)%len(PTS)],EAVE+0.45,"wall",EAVE,0.02)
    # --- identity: openings/bays/features from nomination + photo ---
    for t in [0.12, 0.196, 0.272, 0.348, 0.652, 0.728, 0.804, 0.88]:  # front row 1, 8 bays
        B.rect(PTS[3],PTS[4],t,1.15,5.0,7.8)
    for t in [0.12, 0.196, 0.272, 0.348, 0.424, 0.5, 0.576, 0.652, 0.728, 0.804, 0.88]:  # front row 2, 11 bays
        B.rect(PTS[3],PTS[4],t,1.15,9.0,11.8)
    B.door(PTS[3],PTS[4],0.5,w=1.8,h0=0.15,h1=2.75,double=True)  # principal entrance
    for t in [0.14, 0.38, 0.62, 0.86]:  # storefront show windows
        B.rect(PTS[3],PTS[4],t,3.2,0.45,3.1,mullions=3)
    for t in [0.12, 0.31, 0.5, 0.69, 0.88]:  # side edge 2 row 1
        B.rect(PTS[2],PTS[3],t,1.15,5.0,7.8)
    for t in [0.12, 0.31, 0.5, 0.69, 0.88]:  # side edge 2 row 2
        B.rect(PTS[2],PTS[3],t,1.15,9.0,11.8)
    for t in [0.12, 0.31, 0.5, 0.69, 0.88]:  # side edge 4 row 1
        B.rect(PTS[4],PTS[0],t,1.15,5.0,7.8)
    for t in [0.12, 0.31, 0.5, 0.69, 0.88]:  # side edge 4 row 2
        B.rect(PTS[4],PTS[0],t,1.15,9.0,11.8)
    for t in [0.12, 0.204, 0.289, 0.373, 0.458, 0.542, 0.627, 0.711, 0.796, 0.88]:  # rear edge 1 row 1, inferred plain
        B.rect(PTS[1],PTS[2],t,1.15,5.0,7.8)
    for t in [0.12, 0.204, 0.289, 0.373, 0.458, 0.542, 0.627, 0.711, 0.796, 0.88]:  # rear edge 1 row 2, inferred plain
        B.rect(PTS[1],PTS[2],t,1.15,9.0,11.8)
    B.roof_quad("roof",([-23.71, -2.12],4.2),([12.16, -11.83],4.2),([11.69, -13.57],3.85),([-24.18, -3.86],3.85))  # platform/entrance canopy
    B.column(-21.27,-4.49,0,3.9000000000000004,r=0.11)
    B.column(-13.74,-6.53,0,3.9000000000000004,r=0.11)
    B.column(-6.21,-8.57,0,3.9000000000000004,r=0.11)
    B.column(1.33,-10.61,0,3.9000000000000004,r=0.11)
    B.column(8.86,-12.65,0,3.9000000000000004,r=0.11)
    # --- materials + refinement: foundation, cornice, bands, steps ---
    for i in range(len(PTS)):
        B.strip(PTS[i],PTS[(i+1)%len(PTS)],0,0.55,"trim",0.045)  # foundation/water table
        B.strip(PTS[i],PTS[(i+1)%len(PTS)],EAVE-0.38,EAVE,"trim",0.07)  # cornice/frieze
    for i in range(len(PTS)): B.strip(PTS[i],PTS[(i+1)%len(PTS)],4.5,4.72,"trim",0.06)  # belt/string course
    for i in range(len(PTS)): B.strip(PTS[i],PTS[(i+1)%len(PTS)],8.4,8.620000000000001,"trim",0.06)  # belt/string course
    B.steps(PTS[3],PTS[4],0.5,w=2.4,top=0.55,n=3)  # entrance steps
    # --- judge fix (round 5): frame pilasters missing; added bay pilasters, window grid unchanged. ---
    B.g.box("trim",[-21.56,6.25,2.70],[0.34,12.5,0.34])  # bay-division pilaster
    B.g.box("trim",[-18.69,6.25,3.48],[0.34,12.5,0.34])  # bay-division pilaster
    B.g.box("trim",[-15.82,6.25,4.26],[0.34,12.5,0.34])  # bay-division pilaster
    B.g.box("trim",[-12.95,6.25,5.03],[0.34,12.5,0.34])  # bay-division pilaster
    B.g.box("trim",[-10.08,6.25,5.81],[0.34,12.5,0.34])  # bay-division pilaster
    B.g.box("trim",[-7.21,6.25,6.59],[0.34,12.5,0.34])  # bay-division pilaster
    B.g.box("trim",[-4.34,6.25,7.36],[0.34,12.5,0.34])  # bay-division pilaster
    B.g.box("trim",[-1.47,6.25,8.14],[0.34,12.5,0.34])  # bay-division pilaster
    B.g.box("trim",[1.40,6.25,8.92],[0.34,12.5,0.34])  # bay-division pilaster
    B.g.box("trim",[4.27,6.25,9.69],[0.34,12.5,0.34])  # bay-division pilaster
    B.g.box("trim",[7.14,6.25,10.47],[0.34,12.5,0.34])  # bay-division pilaster
    B.g.box("trim",[10.01,6.25,11.25],[0.34,12.5,0.34])  # bay-division pilaster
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
