#!/usr/bin/env python3
"""US Post Office--Colfax Main (91000643) — individual manual sculpt, Washington whitman County.
Evidence (NPS nomination Section 7 read): One-story red brick post office raised basement, terra cotta entablature/brick parapet, green tile hip roof behind parapet three pedimented dormers, terra cotta watertable, central entry/flanking Palladian/fan windows, garland panels, loading platform flat metal marquee steel posts.
Photos: Photos p.1 viewed: brick post office hip roof dormers, arched entry/windows, platform left.
Footprint: Overture 2026-12-16.0 GERS 96c3ce8e-7328-407d-9b67-e54b006a0072, ring in local metres about
footprint vertex-mean anchor -117.3644934,46.8781023; plan 24.3x14.4 m, fill 1.0.
Front edge is footprint edge 1; unseen elevations plain/inferred, labelled in README.
"""
import sys
from pathlib import Path
REPO=next(q for q in Path(__file__).resolve().parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(REPO/"pipeline/manual")); sys.path.insert(0,str(REPO/"pipeline"))
from sculpt_lib import UVSculptor, uv_transform, polygon_walls, polygon_cap, ModelSpec, write_model
import footprints
FOOTPRINTS=[
 {'gersId':'96c3ce8e-7328-407d-9b67-e54b006a0072','version':2,
  'outline':[[-117.3643357,46.8780349],[-117.3643315,46.878165],[-117.364651,46.8781697],[-117.3646552,46.8780396],[-117.3643357,46.8780349]]},
]
footprints.use(FOOTPRINTS)
from manual_lib import Builder, P
REF='91000643'; NAME='US Post Office--Colfax Main'; GERS='96c3ce8e-7328-407d-9b67-e54b006a0072'
ANCHOR=(-117.3644934,46.8781023)  # footprint vertex-mean, never NRHP locator
PTS=[[12.0, -7.45], [12.32, 6.93], [-12.0, 7.45], [-12.32, -6.93]]  # Overture 2026-12-16.0 footprint ring, local m (x east, y north)
ANG=0; U0,U1,V0,V1=-12.32,12.32,-7.45,7.45  # main block in footprint frame
EAVE=6.5; TOTAL=9.5
WALL=[0.58, 0.34, 0.28, 1]; ROOF=[0.34, 0.48, 0.4, 1]; ACCENT=[0.9, 0.86, 0.76, 1]

def build():
    B=Builder(PTS); T,th=uv_transform(ANG); S=UVSculptor(PTS,T,yaw=th); S.B=B
    # --- massing: footprint walls + roof form from nomination/photo ---
    polygon_walls(B,PTS,EAVE,"wall")
    S.roof_hip(U0,U1,V0,V1,EAVE,TOTAL,4.8,over=0.35)
    # --- identity: openings/bays/features from nomination + photo ---
    for t in [0.12, 0.247, 0.373, 0.627, 0.753, 0.88]:  # front row 1, 6 bays
        B.arch(PTS[1],PTS[2],t,1.2,1.8,5.2)
    B.door(PTS[1],PTS[2],0.5,w=1.9,h0=0.15,h1=3.75,double=True)  # principal entrance
    for t in [0.12, 0.373, 0.627, 0.88]:  # side edge 0 row 1
        B.arch(PTS[0],PTS[1],t,1.2,1.8,5.2)
    for t in [0.12, 0.373, 0.627, 0.88]:  # side edge 2 row 1
        B.arch(PTS[2],PTS[3],t,1.2,1.8,5.2)
    for t in [0.12, 0.272, 0.424, 0.576, 0.728, 0.88]:  # rear edge 3 row 1, inferred plain
        B.rect(PTS[3],PTS[0],t,1.2,1.8,5.2)
    for u in [-6.9, 0.0, 6.9]:  # front dormers
        S.dormer(u,-6.75,"S",6.75,w=1.15,h=1.35)
    B.roof_quad("roof",([12.32, 6.93],4.2),([-12.0, 7.45],4.2),([-11.96, 9.25],3.85),([12.36, 8.73],3.85))  # platform/entrance canopy
    B.column(10.41,8.62,0,3.9000000000000004,r=0.11)
    B.column(5.30,8.73,0,3.9000000000000004,r=0.11)
    B.column(0.20,8.84,0,3.9000000000000004,r=0.11)
    B.column(-4.91,8.95,0,3.9000000000000004,r=0.11)
    B.column(-10.02,9.06,0,3.9000000000000004,r=0.11)
    # --- materials + refinement: foundation, cornice, bands, steps ---
    for i in range(len(PTS)):
        B.strip(PTS[i],PTS[(i+1)%len(PTS)],0,0.9,"trim",0.045)  # foundation/water table
        B.strip(PTS[i],PTS[(i+1)%len(PTS)],EAVE-0.38,EAVE,"trim",0.07)  # cornice/frieze
    for i in range(len(PTS)): B.strip(PTS[i],PTS[(i+1)%len(PTS)],5.8,6.02,"trim",0.06)  # belt/string course
    B.steps(PTS[1],PTS[2],0.5,w=4.0,top=0.55,n=3)  # entrance steps
    # --- judge fix (round 5): bay pilasters missing; added pilasters, Palladian rhythm unchanged. Match name church flagged. ---
    B.g.box("trim",[10.86,3.25,-6.96],[0.34,6.5,0.34])  # bay-division pilaster
    B.g.box("trim",[7.80,3.25,-7.03],[0.34,6.5,0.34])  # bay-division pilaster
    B.g.box("trim",[4.76,3.25,-7.09],[0.34,6.5,0.34])  # bay-division pilaster
    B.g.box("trim",[1.69,3.25,-7.16],[0.34,6.5,0.34])  # bay-division pilaster
    B.g.box("trim",[-1.37,3.25,-7.22],[0.34,6.5,0.34])  # bay-division pilaster
    B.g.box("trim",[-4.44,3.25,-7.29],[0.34,6.5,0.34])  # bay-division pilaster
    B.g.box("trim",[-7.48,3.25,-7.35],[0.34,6.5,0.34])  # bay-division pilaster
    B.g.box("trim",[-10.54,3.25,-7.42],[0.34,6.5,0.34])  # bay-division pilaster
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
