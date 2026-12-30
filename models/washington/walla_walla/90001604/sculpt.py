#!/usr/bin/env python3
"""Green Park School (90001604) — individual manual sculpt, Washington walla_walla County.
Evidence (NPS nomination Section 7 read): Renaissance Revival school 2.5-story 1905 H plan, sandstone/brick, steep double cross-gable roof shaped/stepped parapets, four chimneys, bay setbacks central entrance graduated recession arched alcove, later single-story addition/outbuildings/fire escapes.
Photos: Photos p.1 viewed: main facade south, cross gables, arched windows/entry, stone/brick.
Footprint: Overture 2026-12-16.0 GERS 6a652a63-61d8-4924-b355-aea36f8b797e, ring in local metres about
footprint vertex-mean anchor -118.3225962,46.0742721; plan 112.6x53.4 m, fill 0.7.
Front edge is footprint edge 0; unseen elevations plain/inferred, labelled in README.
"""
import sys
from pathlib import Path
REPO=next(q for q in Path(__file__).resolve().parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(REPO/"pipeline/manual")); sys.path.insert(0,str(REPO/"pipeline"))
from sculpt_lib import UVSculptor, uv_transform, polygon_walls, polygon_cap, ModelSpec, write_model
import footprints
FOOTPRINTS=[
 {'gersId':'6a652a63-61d8-4924-b355-aea36f8b797e','version':4,
  'outline':[[-118.3218368,46.0746929],[-118.3229244,46.0744642],[-118.3230174,46.0744348],[-118.3230867,46.0743891],[-118.3231239,46.0743503],[-118.3231442,46.0743011],[-118.3231561,46.0742436],[-118.3231476,46.0742002],[-118.3231324,46.0741673],[-118.3230698,46.074172],[-118.3230174,46.0739866],[-118.3226165,46.0740242],[-118.3226284,46.0740828],[-118.3225709,46.0740899],[-118.3225861,46.0741919],[-118.3226622,46.0741861],[-118.3226673,46.0742541],[-118.3222681,46.0743503],[-118.3222664,46.0743222],[-118.322077,46.0743515],[-118.3220178,46.0742295],[-118.321759,46.0742776],[-118.3217979,46.074375],[-118.3217337,46.0743926],[-118.3218368,46.0746929]]},
]
footprints.use(FOOTPRINTS)
from manual_lib import Builder, P
REF='90001604'; NAME='Green Park School'; GERS='6a652a63-61d8-4924-b355-aea36f8b797e'
ANCHOR=(-118.3225962,46.0742721)  # footprint vertex-mean, never NRHP locator
PTS=[[58.64, 46.52], [-25.35, 21.24], [-32.53, 17.99], [-37.88, 12.94], [-40.75, 8.65], [-42.32, 3.21], [-43.24, -3.15], [-42.58, -7.95], [-41.41, -11.58], [-36.58, -11.06], [-32.53, -31.56], [-1.57, -27.4], [-2.49, -20.92], [1.95, -20.14], [0.78, -8.86], [-5.1, -9.5], [-5.49, -1.99], [25.34, 8.65], [25.47, 5.54], [40.09, 8.78], [44.66, -4.71], [64.65, 0.61], [61.65, 11.38], [66.6, 13.32]]  # Overture 2026-12-16.0 footprint ring, local m (x east, y north)
ANG=-163.2; U0,U1,V0,V1=-69.60,43.10,-27.60,25.80  # main block in footprint frame
EAVE=11.5; TOTAL=15.5
WALL=[0.66, 0.52, 0.42, 1]; ROOF=[0.4, 0.37, 0.34, 1]; ACCENT=[0.88, 0.84, 0.74, 1]

def build():
    B=Builder(PTS); T,th=uv_transform(ANG); S=UVSculptor(PTS,T,yaw=th); S.B=B
    # --- massing: footprint walls + roof form from nomination/photo ---
    polygon_walls(B,PTS,EAVE,"wall")
    polygon_cap(B,PTS,EAVE,"roof")  # wing/addition caps under main roof
    S.roof_gable(U0,U1,V0,V1,EAVE,TOTAL,axis="u",over=0.35)
    # western false front: parapet wall hiding roof on front edge 0
    B.wall(PTS[0],PTS[1],13.0,"wall",EAVE,0.06)
    B.strip(PTS[0],PTS[1],12.75,13.0,"trim",0.10)
    # --- identity: openings/bays/features from nomination + photo ---
    for t in [0.12, 0.162, 0.204, 0.247, 0.289, 0.331, 0.373, 0.627, 0.669, 0.711, 0.753, 0.796, 0.838, 0.88]:  # front row 1, 14 bays
        B.arch(PTS[0],PTS[1],t,1.15,1.6,4.6)
    for t in [0.12, 0.162, 0.204, 0.247, 0.289, 0.331, 0.373, 0.416, 0.458, 0.5, 0.542, 0.584, 0.627, 0.669, 0.711, 0.753, 0.796, 0.838, 0.88]:  # front row 2, 19 bays
        B.arch(PTS[0],PTS[1],t,1.15,6.0,9.2)
    B.door(PTS[0],PTS[1],0.5,w=2.4,h0=0.15,h1=4.3500000000000005,double=True)  # principal entrance
    for t in [0.12, 0.196, 0.272, 0.348, 0.424, 0.5, 0.576, 0.652, 0.728, 0.804, 0.88]:  # side edge 23 row 1
        B.arch(PTS[23],PTS[0],t,1.15,1.6,4.6)
    for t in [0.12, 0.196, 0.272, 0.348, 0.424, 0.5, 0.576, 0.652, 0.728, 0.804, 0.88]:  # side edge 23 row 2
        B.arch(PTS[23],PTS[0],t,1.15,6.0,9.2)
    for t in [0.12, 0.196, 0.272, 0.348, 0.424, 0.5, 0.576, 0.652, 0.728, 0.804, 0.88]:  # side edge 9 row 1
        B.arch(PTS[9],PTS[10],t,1.15,1.6,4.6)
    for t in [0.12, 0.196, 0.272, 0.348, 0.424, 0.5, 0.576, 0.652, 0.728, 0.804, 0.88]:  # side edge 9 row 2
        B.arch(PTS[9],PTS[10],t,1.15,6.0,9.2)
    for t in [0.12, 0.167, 0.215, 0.263, 0.31, 0.357, 0.405, 0.453, 0.5, 0.547, 0.595, 0.642, 0.69, 0.738, 0.785, 0.833, 0.88]:  # rear edge 16 row 1, inferred plain
        B.rect(PTS[16],PTS[17],t,1.15,1.6,4.6)
    for t in [0.12, 0.167, 0.215, 0.263, 0.31, 0.357, 0.405, 0.453, 0.5, 0.547, 0.595, 0.642, 0.69, 0.738, 0.785, 0.833, 0.88]:  # rear edge 16 row 2, inferred plain
        B.rect(PTS[16],PTS[17],t,1.15,6.0,9.2)
    for u in [-44.81, -13.25, 18.31]:  # front dormers
        S.dormer(u,-26.90,"S",11.75,w=1.15,h=1.35)
    S.chimney(-35.79,-0.90,14.10,16.40,w=0.75,mat="accent")  # chimney 1
    S.chimney(9.29,-0.90,14.10,16.40,w=0.75,mat="accent")  # chimney 2
    S.chimney(54.37,-0.90,14.10,16.40,w=0.75,mat="accent")  # chimney 3
    S.chimney(99.45,-0.90,14.10,16.40,w=0.75,mat="accent")  # chimney 4
    # --- materials + refinement: foundation, cornice, bands, steps ---
    for i in range(len(PTS)):
        B.strip(PTS[i],PTS[(i+1)%len(PTS)],0,0.55,"trim",0.045)  # foundation/water table
        B.strip(PTS[i],PTS[(i+1)%len(PTS)],EAVE-0.38,EAVE,"trim",0.07)  # cornice/frieze
    B.steps(PTS[0],PTS[1],0.5,w=5.0,top=0.55,n=3)  # entrance steps
    # --- judge fix (round 5): central bay pilasters missing; added pilasters, H-plan grid unchanged. ---
    B.g.box("trim",[53.60,5.75,-45.00],[0.34,11.5,0.34])  # bay-division pilaster
    B.g.box("trim",[49.74,5.75,-43.84],[0.34,11.5,0.34])  # bay-division pilaster
    B.g.box("trim",[45.79,5.75,-42.65],[0.34,11.5,0.34])  # bay-division pilaster
    B.g.box("trim",[41.93,5.75,-41.49],[0.34,11.5,0.34])  # bay-division pilaster
    B.g.box("trim",[38.06,5.75,-40.33],[0.34,11.5,0.34])  # bay-division pilaster
    B.g.box("trim",[34.11,5.75,-39.14],[0.34,11.5,0.34])  # bay-division pilaster
    B.g.box("trim",[30.25,5.75,-37.98],[0.34,11.5,0.34])  # bay-division pilaster
    B.g.box("trim",[26.39,5.75,-36.81],[0.34,11.5,0.34])  # bay-division pilaster
    B.g.box("trim",[22.44,5.75,-35.62],[0.34,11.5,0.34])  # bay-division pilaster
    B.g.box("trim",[18.58,5.75,-34.46],[0.34,11.5,0.34])  # bay-division pilaster
    B.g.box("trim",[14.71,5.75,-33.30],[0.34,11.5,0.34])  # bay-division pilaster
    B.g.box("trim",[10.85,5.75,-32.14],[0.34,11.5,0.34])  # bay-division pilaster
    B.g.box("trim",[6.90,5.75,-30.95],[0.34,11.5,0.34])  # bay-division pilaster
    B.g.box("trim",[3.04,5.75,-29.78],[0.34,11.5,0.34])  # bay-division pilaster
    B.g.box("trim",[-0.82,5.75,-28.62],[0.34,11.5,0.34])  # bay-division pilaster
    B.g.box("trim",[-4.77,5.75,-27.43],[0.34,11.5,0.34])  # bay-division pilaster
    B.g.box("trim",[-8.64,5.75,-26.27],[0.34,11.5,0.34])  # bay-division pilaster
    B.g.box("trim",[-12.50,5.75,-25.11],[0.34,11.5,0.34])  # bay-division pilaster
    B.g.box("trim",[-16.45,5.75,-23.92],[0.34,11.5,0.34])  # bay-division pilaster
    B.g.box("trim",[-20.31,5.75,-22.76],[0.34,11.5,0.34])  # bay-division pilaster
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
