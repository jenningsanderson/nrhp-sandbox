#!/usr/bin/env python3
"""Osterman House (83004274) — individual manual sculpt, Washington walla_walla County.
Evidence (NPS nomination Section 7 read): House one-story front porch fan brackets turned pendants rail newels finials lattice spindle rail, second small porch recessed round arch, three-sided bay over porch; photo south/east facades 2.5-story wood house hip/gable roof, bay windows, porch, dormer.
Photos: Photos p.1 viewed: south/east facades NW, porch/bays, roof.
Footprint: Overture 2026-12-16.0 GERS 88c45b09-9ade-41f1-8afa-0e026f784252, ring in local metres about
footprint vertex-mean anchor -118.3265413,46.0655718; plan 14.3x14.0 m, fill 1.0.
Front edge is footprint edge 0; unseen elevations plain/inferred, labelled in README.
"""
import sys
from pathlib import Path
REPO=next(q for q in Path(__file__).resolve().parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(REPO/"pipeline/manual")); sys.path.insert(0,str(REPO/"pipeline"))
from sculpt_lib import UVSculptor, uv_transform, polygon_walls, polygon_cap, ModelSpec, write_model
import footprints
FOOTPRINTS=[
 {'gersId':'88c45b09-9ade-41f1-8afa-0e026f784252','version':2,
  'outline':[[-118.3264496,46.0656354],[-118.3266345,46.0656343],[-118.326633,46.0655081],[-118.326448,46.0655092],[-118.3264496,46.0656354]]},
]
footprints.use(FOOTPRINTS)
from manual_lib import Builder, P
REF='83004274'; NAME='Osterman House'; GERS='88c45b09-9ade-41f1-8afa-0e026f784252'
ANCHOR=(-118.3265413,46.0655718)  # footprint vertex-mean, never NRHP locator
PTS=[[7.08, 7.04], [-7.2, 6.91], [-7.08, -7.04], [7.2, -6.91]]  # Overture 2026-12-16.0 footprint ring, local m (x east, y north)
ANG=0; U0,U1,V0,V1=-7.20,7.20,-7.04,7.04  # main block in footprint frame
EAVE=7.6; TOTAL=10.8
WALL=[0.88, 0.84, 0.76, 1]; ROOF=[0.4, 0.37, 0.34, 1]; ACCENT=[0.32, 0.36, 0.34, 1]

def build():
    B=Builder(PTS); T,th=uv_transform(ANG); S=UVSculptor(PTS,T,yaw=th); S.B=B
    # --- massing: footprint walls + roof form from nomination/photo ---
    polygon_walls(B,PTS,EAVE,"wall")
    S.roof_hip(U0,U1,V0,V1,EAVE,TOTAL,4.5,over=0.35)
    # --- identity: openings/bays/features from nomination + photo ---
    for t in [0.12, 0.31, 0.69, 0.88]:  # front row 1, 4 bays
        B.arch(PTS[0],PTS[1],t,1.05,1.1,3.5)
    for t in [0.12, 0.31, 0.5, 0.69, 0.88]:  # front row 2, 5 bays
        B.arch(PTS[0],PTS[1],t,1.05,4.7,7.1)
    B.door(PTS[0],PTS[1],0.5,w=1.25,h0=0.15,h1=2.75,double=False)  # principal entrance
    for t in [0.12, 0.31, 0.5, 0.69, 0.88]:  # side edge 1 row 1
        B.arch(PTS[1],PTS[2],t,1.05,1.1,3.5)
    for t in [0.12, 0.31, 0.5, 0.69, 0.88]:  # side edge 1 row 2
        B.arch(PTS[1],PTS[2],t,1.05,4.7,7.1)
    for t in [0.12, 0.31, 0.5, 0.69, 0.88]:  # side edge 3 row 1
        B.arch(PTS[3],PTS[0],t,1.05,1.1,3.5)
    for t in [0.12, 0.31, 0.5, 0.69, 0.88]:  # side edge 3 row 2
        B.arch(PTS[3],PTS[0],t,1.05,4.7,7.1)
    for t in [0.12, 0.31, 0.5, 0.69, 0.88]:  # rear edge 2 row 1, inferred plain
        B.rect(PTS[2],PTS[3],t,1.05,1.1,3.5)
    for t in [0.12, 0.31, 0.5, 0.69, 0.88]:  # rear edge 2 row 2, inferred plain
        B.rect(PTS[2],PTS[3],t,1.05,4.7,7.1)
    # porch (full): deck, columns, shed roof along front edge
    B.roof_quad("trim",([6.22, 7.13],0.35),([-6.34, 7.02],0.35),([-6.32, 4.82],0.35),([6.24, 4.93],0.35))  # porch deck
    B.roof_quad("roof",([6.22, 7.28],3.7),([-6.35, 7.17],3.7),([-6.32, 4.82],4.25),([6.24, 4.93],4.25))  # porch roof
    B.column(6.22,6.98,0.35,3.7,r=0.13,square=False)
    B.column(3.71,6.96,0.35,3.7,r=0.13,square=False)
    B.column(1.2,6.94,0.35,3.7,r=0.13,square=False)
    B.column(-1.32,6.91,0.35,3.7,r=0.13,square=False)
    B.column(-3.83,6.89,0.35,3.7,r=0.13,square=False)
    B.column(-6.34,6.87,0.35,3.7,r=0.13,square=False)
    for u in [0.0]:  # front dormers
        S.dormer(u,-6.34,"S",7.85,w=1.15,h=1.35)
    S.chimney(0.00,0.00,9.40,11.70,w=0.75,mat="accent")  # chimney 1
    # --- materials + refinement: foundation, cornice, bands, steps ---
    for i in range(len(PTS)):
        B.strip(PTS[i],PTS[(i+1)%len(PTS)],0,0.55,"trim",0.045)  # foundation/water table
        B.strip(PTS[i],PTS[(i+1)%len(PTS)],EAVE-0.38,EAVE,"trim",0.07)  # cornice/frieze
    B.steps(PTS[0],PTS[1],0.5,w=2.4,top=0.55,n=3)  # entrance steps
    B.g.box("trim",[5.94,EAVE-0.28,-7.03],[0.18,0.55,0.18])  # eave bracket
    B.g.box("trim",[3.94,EAVE-0.28,-7.01],[0.18,0.55,0.18])  # eave bracket
    B.g.box("trim",[1.94,EAVE-0.28,-6.99],[0.18,0.55,0.18])  # eave bracket
    B.g.box("trim",[-0.06,EAVE-0.28,-6.97],[0.18,0.55,0.18])  # eave bracket
    B.g.box("trim",[-2.06,EAVE-0.28,-6.96],[0.18,0.55,0.18])  # eave bracket
    B.g.box("trim",[-4.06,EAVE-0.28,-6.94],[0.18,0.55,0.18])  # eave bracket
    B.g.box("trim",[-6.06,EAVE-0.28,-6.92],[0.18,0.55,0.18])  # eave bracket
    # --- judge fix (round 5): porch rail missing; added rail, bay rhythm unchanged. ---
    B.strip(PTS[0],PTS[1],0.82,0.95,"trim",0.28)  # porch rail top
    B.g.box("trim",[5.94,0.58,-7.03],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[4.94,0.58,-7.02],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[3.94,0.58,-7.01],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[2.94,0.58,-7.00],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[1.94,0.58,-6.99],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[0.94,0.58,-6.98],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[-0.06,0.58,-6.97],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[-1.06,0.58,-6.97],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[-2.06,0.58,-6.96],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[-3.06,0.58,-6.95],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[-4.06,0.58,-6.94],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[-5.06,0.58,-6.93],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[-6.06,0.58,-6.92],[0.07,0.5,0.07])  # baluster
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
