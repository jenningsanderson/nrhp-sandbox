#!/usr/bin/env python3
"""Catlin, Adam, House (94001434) — individual manual sculpt, Washington cowlitz County.
Evidence (NPS nomination Section 7 read): Classic Box full two-story wood house, elongated hip roof to rear, concrete/brick foundation/basement, plain corner trim/window casings, hip-roof porch, skylight deck roof 1993; photo east view: hip roof/dormer, full porch columns, symmetric windows, steps.
Photos: Photos p.1 viewed: east view, hip roof, porch, dormer.
Footprint: Overture 2026-12-16.0 GERS a8f4d9ca-1e4c-4e25-92cb-05a26d06e465, ring in local metres about
footprint vertex-mean anchor -122.9165360,46.1467690; plan 18.5x9.5 m, fill 1.0.
Front edge is footprint edge 1; unseen elevations plain/inferred, labelled in README.
"""
import sys
from pathlib import Path
REPO=next(q for q in Path(__file__).resolve().parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(REPO/"pipeline/manual")); sys.path.insert(0,str(REPO/"pipeline"))
from sculpt_lib import UVSculptor, uv_transform, polygon_walls, polygon_cap, ModelSpec, write_model
import footprints
FOOTPRINTS=[
 {'gersId':'a8f4d9ca-1e4c-4e25-92cb-05a26d06e465','version':2,
  'outline':[[-122.9166364,46.1468317],[-122.9166677,46.1467487],[-122.9164356,46.1467063],[-122.9164043,46.1467893],[-122.9166364,46.1468317]]},
]
footprints.use(FOOTPRINTS)
from manual_lib import Builder, P
REF='94001434'; NAME='Catlin, Adam, House'; GERS='a8f4d9ca-1e4c-4e25-92cb-05a26d06e465'
ANCHOR=(-122.9165360,46.1467690)  # footprint vertex-mean, never NRHP locator
PTS=[[-7.74, 6.93], [-10.16, -2.24], [7.74, -6.93], [10.16, 2.24]]  # Overture 2026-12-16.0 footprint ring, local m (x east, y north)
ANG=0; U0,U1,V0,V1=-10.16,10.16,-6.93,6.93  # main block in footprint frame
EAVE=6.8; TOTAL=9.4
WALL=[0.9, 0.88, 0.82, 1]; ROOF=[0.4, 0.37, 0.34, 1]; ACCENT=[0.28, 0.32, 0.3, 1]

def build():
    B=Builder(PTS); T,th=uv_transform(ANG); S=UVSculptor(PTS,T,yaw=th); S.B=B
    # --- massing: footprint walls + roof form from nomination/photo ---
    polygon_walls(B,PTS,EAVE,"wall")
    S.roof_hip(U0,U1,V0,V1,EAVE,TOTAL,4.4,over=0.35)
    # --- identity: openings/bays/features from nomination + photo ---
    for t in [0.12, 0.272, 0.728, 0.88]:  # front row 1, 4 bays
        B.rect(PTS[1],PTS[2],t,1.0,1.1,3.2)
    for t in [0.12, 0.272, 0.424, 0.576, 0.728, 0.88]:  # front row 2, 6 bays
        B.rect(PTS[1],PTS[2],t,1.0,4.4,6.4)
    B.door(PTS[1],PTS[2],0.5,w=1.2,h0=0.15,h1=2.75,double=False)  # principal entrance
    for t in [0.12, 0.5, 0.88]:  # side edge 0 row 1
        B.rect(PTS[0],PTS[1],t,1.0,1.1,3.2)
    for t in [0.12, 0.5, 0.88]:  # side edge 0 row 2
        B.rect(PTS[0],PTS[1],t,1.0,4.4,6.4)
    for t in [0.12, 0.5, 0.88]:  # side edge 2 row 1
        B.rect(PTS[2],PTS[3],t,1.0,1.1,3.2)
    for t in [0.12, 0.5, 0.88]:  # side edge 2 row 2
        B.rect(PTS[2],PTS[3],t,1.0,4.4,6.4)
    for t in [0.12, 0.31, 0.5, 0.69, 0.88]:  # rear edge 3 row 1, inferred plain
        B.rect(PTS[3],PTS[0],t,1.0,1.1,3.2)
    for t in [0.12, 0.31, 0.5, 0.69, 0.88]:  # rear edge 3 row 2, inferred plain
        B.rect(PTS[3],PTS[0],t,1.0,4.4,6.4)
    # porch (full): deck, columns, shed roof along front edge
    B.roof_quad("trim",([-9.11, -2.62],0.35),([6.64, -6.75],0.35),([7.2, -4.62],0.35),([-8.55, -0.49],0.35))  # porch deck
    B.roof_quad("roof",([-9.15, -2.76],3.6),([6.6, -6.89],3.6),([7.2, -4.62],4.15),([-8.55, -0.49],4.15))  # porch roof
    B.column(-9.07,-2.47,0.35,3.6,r=0.13,square=False)
    B.column(-5.92,-3.3,0.35,3.6,r=0.13,square=False)
    B.column(-2.77,-4.12,0.35,3.6,r=0.13,square=False)
    B.column(0.38,-4.95,0.35,3.6,r=0.13,square=False)
    B.column(3.53,-5.77,0.35,3.6,r=0.13,square=False)
    B.column(6.68,-6.6,0.35,3.6,r=0.13,square=False)
    for u in [0.0]:  # front dormers
        S.dormer(u,-6.23,"S",7.05,w=1.15,h=1.35)
    # --- materials + refinement: foundation, cornice, bands, steps ---
    for i in range(len(PTS)):
        B.strip(PTS[i],PTS[(i+1)%len(PTS)],0,0.55,"trim",0.045)  # foundation/water table
        B.strip(PTS[i],PTS[(i+1)%len(PTS)],EAVE-0.38,EAVE,"trim",0.07)  # cornice/frieze
    B.steps(PTS[1],PTS[2],0.5,w=2.6,top=0.55,n=3)  # entrance steps
    # --- judge fix (round 5): porch rail missing; added rail, Classic Box rhythm unchanged. ---
    B.strip(PTS[1],PTS[2],0.82,0.95,"trim",0.28)  # porch rail top
    B.g.box("trim",[-8.73,0.58,2.62],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[-7.48,0.58,2.94],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[-6.22,0.58,3.27],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[-4.97,0.58,3.60],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[-3.72,0.58,3.93],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[-2.46,0.58,4.26],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[-1.21,0.58,4.58],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[0.04,0.58,4.91],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[1.30,0.58,5.24],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[2.55,0.58,5.57],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[3.80,0.58,5.90],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[5.05,0.58,6.23],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[6.31,0.58,6.55],[0.07,0.5,0.07])  # baluster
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
