#!/usr/bin/env python3
"""Longview Women's Clubhouse (85003018) — individual manual sculpt, Washington cowlitz County.
Evidence (NPS nomination Section 7 read): One-story wood frame clubhouse, concrete foundation partial basement, larger wing + projecting fireside room, stone chimney breaks ridge at collar-truss room end; photo east/north: low gabled wings, shingle/wood walls, stone chimney, cottage windows.
Photos: Photos p.1 viewed: east/north elevations, gabled clubhouse, chimney.
Footprint: Overture 2026-12-16.0 GERS 7d527cef-12e4-43f6-beea-6cd65a13fd90, ring in local metres about
footprint vertex-mean anchor -122.9477225,46.1319420; plan 27.9x17.3 m, fill 0.75.
Front edge is footprint edge 0; unseen elevations plain/inferred, labelled in README.
"""
import sys
from pathlib import Path
REPO=next(q for q in Path(__file__).resolve().parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(REPO/"pipeline/manual")); sys.path.insert(0,str(REPO/"pipeline"))
from sculpt_lib import UVSculptor, uv_transform, polygon_walls, polygon_cap, ModelSpec, write_model
import footprints
FOOTPRINTS=[
 {'gersId':'7d527cef-12e4-43f6-beea-6cd65a13fd90','version':2,
  'outline':[[-122.94763,46.131904],[-122.947583,46.132065],[-122.947697,46.13208],[-122.947714,46.13202],[-122.947774,46.132028],[-122.947793,46.131962],[-122.947754,46.131956],[-122.94776,46.131935],[-122.947804,46.131941],[-122.947823,46.131877],[-122.947786,46.131872],[-122.947796,46.131838],[-122.947613,46.131812],[-122.947588,46.131898],[-122.94763,46.131904]]},
]
footprints.use(FOOTPRINTS)
from manual_lib import Builder, P
REF='85003018'; NAME="Longview Women's Clubhouse"; GERS='7d527cef-12e4-43f6-beea-6cd65a13fd90'
ANCHOR=(-122.9477225,46.1319420)  # footprint vertex-mean, never NRHP locator
PTS=[[7.14, -4.2], [10.76, 13.6], [1.97, 15.25], [0.66, 8.62], [-3.97, 9.51], [-5.44, 2.21], [-2.43, 1.55], [-2.89, -0.77], [-6.29, -0.11], [-7.75, -7.19], [-4.9, -7.74], [-5.67, -11.5], [8.45, -14.37], [10.38, -4.86]]  # Overture 2026-12-16.0 footprint ring, local m (x east, y north)
ANG=78.5; U0,U1,V0,V1=-12.40,15.50,-11.10,6.20  # main block in footprint frame
EAVE=4.2; TOTAL=7.0
WALL=[0.76, 0.68, 0.56, 1]; ROOF=[0.4, 0.37, 0.34, 1]; ACCENT=[0.42, 0.38, 0.34, 1]

def build():
    B=Builder(PTS); T,th=uv_transform(ANG); S=UVSculptor(PTS,T,yaw=th); S.B=B
    # --- massing: footprint walls + roof form from nomination/photo ---
    polygon_walls(B,PTS,EAVE,"wall")
    polygon_cap(B,PTS,EAVE,"roof")  # wing/addition caps under main roof
    S.roof_gable(U0,U1,V0,V1,EAVE,TOTAL,axis="u",over=0.35)
    # --- identity: openings/bays/features from nomination + photo ---
    for t in [0.12, 0.247, 0.373, 0.627, 0.753, 0.88]:  # front row 1, 6 bays
        B.rect(PTS[0],PTS[1],t,1.05,1.2,3.2)
    B.door(PTS[0],PTS[1],0.5,w=1.3,h0=0.15,h1=2.75,double=False)  # principal entrance
    for t in [0.12, 0.373, 0.627, 0.88]:  # side edge 11 row 1
        B.rect(PTS[11],PTS[12],t,1.05,1.2,3.2)
    for t in [0.12, 0.373, 0.627, 0.88]:  # side edge 1 row 1
        B.rect(PTS[1],PTS[2],t,1.05,1.2,3.2)
    for t in [0.12, 0.272, 0.424, 0.576, 0.728, 0.88]:  # rear edge 4 row 1, inferred plain
        B.rect(PTS[4],PTS[5],t,1.05,1.2,3.2)
    # porch (center): deck, columns, shed roof along front edge
    B.roof_quad("trim",([8.4, 1.48],0.35),([9.7, 7.88],0.35),([7.54, 8.32],0.35),([6.24, 1.91],0.35))  # porch deck
    B.roof_quad("roof",([8.54, 1.45],3.3),([9.85, 7.85],3.3),([7.54, 8.32],3.8499999999999996),([6.24, 1.91],3.8499999999999996))  # porch roof
    B.column(8.25,1.51,0.35,3.3,r=0.13,square=False)
    B.column(8.68,3.64,0.35,3.3,r=0.13,square=False)
    B.column(9.12,5.78,0.35,3.3,r=0.13,square=False)
    B.column(9.55,7.91,0.35,3.3,r=0.13,square=False)
    S.chimney(9.55,-2.45,5.60,7.90,w=1.0,mat="accent")  # chimney 1
    # --- materials + refinement: foundation, cornice, bands, steps ---
    for i in range(len(PTS)):
        B.strip(PTS[i],PTS[(i+1)%len(PTS)],0,0.55,"trim",0.045)  # foundation/water table
        B.strip(PTS[i],PTS[(i+1)%len(PTS)],EAVE-0.38,EAVE,"trim",0.07)  # cornice/frieze
    B.steps(PTS[0],PTS[1],0.5,w=2.4,top=0.55,n=3)  # entrance steps
    # --- judge fix (round 5): porch rail missing; added rail, cottage rhythm unchanged. ---
    B.strip(PTS[0],PTS[1],0.82,0.95,"trim",0.28)  # porch rail top
    B.g.box("trim",[7.43,0.58,2.78],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[7.68,0.58,1.53],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[7.94,0.58,0.28],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[8.19,0.58,-0.96],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[8.44,0.58,-2.21],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[8.70,0.58,-3.45],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[8.95,0.58,-4.70],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[9.20,0.58,-5.95],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[9.46,0.58,-7.19],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[9.71,0.58,-8.44],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[9.96,0.58,-9.68],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[10.22,0.58,-10.93],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[10.47,0.58,-12.18],[0.07,0.5,0.07])  # baluster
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
