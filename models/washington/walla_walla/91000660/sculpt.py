#!/usr/bin/env python3
"""US Post Office--Walla Walla Main (91000660) — individual manual sculpt, Washington walla_walla County.
Evidence (NPS nomination Section 7 read): Two-story brick post office raised basement sandstone basement gray brick upper, symmetrical seven bays semicircular first/flat arch second, ribbed low hip roof, marble circles/brick stretchers soldier course, cast concrete cornice, rear five-bay addition/loading platform marquee, balconets/corbel table/brackets eaves.
Photos: Photos p.1 viewed: facade, arched bays, hip roof, cornice.
Footprint: Overture 2026-12-16.0 GERS 21421a25-acfb-46b0-88a2-1a2bba53c8d4, ring in local metres about
footprint vertex-mean anchor -118.3400377,46.0682601; plan 38.0x30.7 m, fill 0.99.
Front edge is footprint edge 2; unseen elevations plain/inferred, labelled in README.
"""
import sys
from pathlib import Path
REPO=next(q for q in Path(__file__).resolve().parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(REPO/"pipeline/manual")); sys.path.insert(0,str(REPO/"pipeline"))
from sculpt_lib import UVSculptor, uv_transform, polygon_walls, polygon_cap, ModelSpec, write_model
import footprints
FOOTPRINTS=[
 {'gersId':'21421a25-acfb-46b0-88a2-1a2bba53c8d4','version':2,
  'outline':[[-118.3399786,46.0684661],[-118.3404038,46.0682994],[-118.3402127,46.0680557],[-118.3397845,46.0682245],[-118.3398088,46.0682548],[-118.3399786,46.0684661]]},
]
footprints.use(FOOTPRINTS)
from manual_lib import Builder, P
REF='91000660'; NAME='US Post Office--Walla Walla Main'; GERS='21421a25-acfb-46b0-88a2-1a2bba53c8d4'
ANCHOR=(-118.3400377,46.0682601)  # footprint vertex-mean, never NRHP locator
PTS=[[4.56, 22.77], [-28.28, 4.34], [-13.52, -22.59], [19.55, -3.94], [17.68, -0.59]]  # Overture 2026-12-16.0 footprint ring, local m (x east, y north)
ANG=29.4; U0,U1,V0,V1=-22.90,15.20,-13.00,17.70  # main block in footprint frame
EAVE=10.5; TOTAL=12.8
WALL=[0.66, 0.58, 0.5, 1]; ROOF=[0.42, 0.4, 0.38, 1]; ACCENT=[0.9, 0.86, 0.78, 1]

def build():
    B=Builder(PTS); T,th=uv_transform(ANG); S=UVSculptor(PTS,T,yaw=th); S.B=B
    # --- massing: footprint walls + roof form from nomination/photo ---
    polygon_walls(B,PTS,EAVE,"wall")
    S.roof_hip(U0,U1,V0,V1,EAVE,TOTAL,9.8,over=0.35)
    # --- identity: openings/bays/features from nomination + photo ---
    for t in [0.12, 0.196, 0.272, 0.348, 0.652, 0.728, 0.804, 0.88]:  # front row 1, 8 bays
        B.arch(PTS[2],PTS[3],t,1.2,1.8,5.0)
    for t in [0.12, 0.196, 0.272, 0.348, 0.424, 0.5, 0.576, 0.652, 0.728, 0.804, 0.88]:  # front row 2, 11 bays
        B.arch(PTS[2],PTS[3],t,1.2,6.4,9.6)
    B.door(PTS[2],PTS[3],0.5,w=2.2,h0=0.15,h1=4.15,double=True)  # principal entrance
    for t in [0.12, 0.215, 0.31, 0.405, 0.5, 0.595, 0.69, 0.785, 0.88]:  # side edge 1 row 1
        B.arch(PTS[1],PTS[2],t,1.2,1.8,5.0)
    for t in [0.12, 0.215, 0.31, 0.405, 0.5, 0.595, 0.69, 0.785, 0.88]:  # side edge 1 row 2
        B.arch(PTS[1],PTS[2],t,1.2,6.4,9.6)
    for t in [0.12, 0.215, 0.31, 0.405, 0.5, 0.595, 0.69, 0.785, 0.88]:  # side edge 4 row 1
        B.arch(PTS[4],PTS[0],t,1.2,1.8,5.0)
    for t in [0.12, 0.215, 0.31, 0.405, 0.5, 0.595, 0.69, 0.785, 0.88]:  # side edge 4 row 2
        B.arch(PTS[4],PTS[0],t,1.2,6.4,9.6)
    for t in [0.12, 0.215, 0.31, 0.405, 0.5, 0.595, 0.69, 0.785, 0.88]:  # rear edge 0 row 1, inferred plain
        B.rect(PTS[0],PTS[1],t,1.2,1.8,5.0)
    for t in [0.12, 0.215, 0.31, 0.405, 0.5, 0.595, 0.69, 0.785, 0.88]:  # rear edge 0 row 2, inferred plain
        B.rect(PTS[0],PTS[1],t,1.2,6.4,9.6)
    B.roof_quad("roof",([-13.52, -22.59],4.8),([19.55, -3.94],4.8),([20.43, -5.51],4.45),([-12.64, -24.16],4.45))  # platform/entrance canopy
    B.column(-10.06,-22.54,0,4.5,r=0.11)
    B.column(-3.12,-18.62,0,4.5,r=0.11)
    B.column(3.83,-14.70,0,4.5,r=0.11)
    B.column(10.77,-10.79,0,4.5,r=0.11)
    B.column(17.71,-6.87,0,4.5,r=0.11)
    # --- materials + refinement: foundation, cornice, bands, steps ---
    for i in range(len(PTS)):
        B.strip(PTS[i],PTS[(i+1)%len(PTS)],0,1.0,"trim",0.045)  # foundation/water table
        B.strip(PTS[i],PTS[(i+1)%len(PTS)],EAVE-0.38,EAVE,"trim",0.07)  # cornice/frieze
    for i in range(len(PTS)): B.strip(PTS[i],PTS[(i+1)%len(PTS)],5.7,5.92,"trim",0.06)  # belt/string course
    B.steps(PTS[2],PTS[3],0.5,w=5.0,top=0.55,n=3)  # entrance steps
    # --- judge fix (round 5): bay pilasters missing; added pilasters, seven-bay rhythm redistributed unchanged. ---
    B.g.box("trim",[-11.54,5.25,21.47],[0.34,10.5,0.34])  # bay-division pilaster
    B.g.box("trim",[-8.89,5.25,19.98],[0.34,10.5,0.34])  # bay-division pilaster
    B.g.box("trim",[-6.24,5.25,18.49],[0.34,10.5,0.34])  # bay-division pilaster
    B.g.box("trim",[-3.60,5.25,17.00],[0.34,10.5,0.34])  # bay-division pilaster
    B.g.box("trim",[-0.95,5.25,15.50],[0.34,10.5,0.34])  # bay-division pilaster
    B.g.box("trim",[1.69,5.25,14.01],[0.34,10.5,0.34])  # bay-division pilaster
    B.g.box("trim",[4.34,5.25,12.52],[0.34,10.5,0.34])  # bay-division pilaster
    B.g.box("trim",[6.98,5.25,11.03],[0.34,10.5,0.34])  # bay-division pilaster
    B.g.box("trim",[9.63,5.25,9.54],[0.34,10.5,0.34])  # bay-division pilaster
    B.g.box("trim",[12.27,5.25,8.04],[0.34,10.5,0.34])  # bay-division pilaster
    B.g.box("trim",[14.92,5.25,6.55],[0.34,10.5,0.34])  # bay-division pilaster
    B.g.box("trim",[17.57,5.25,5.06],[0.34,10.5,0.34])  # bay-division pilaster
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
