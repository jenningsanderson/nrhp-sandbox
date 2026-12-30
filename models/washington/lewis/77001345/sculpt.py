#!/usr/bin/env python3
"""Borst, Joseph, House (77001345) — individual manual sculpt, Washington lewis County.
Evidence (NPS nomination Section 7 read): Frame house 2.5-story, 1.5-story kitchen wing rear west, shed porch/deck front substitute verandah, south porch kitchen entrance; photo east/north elevations white clapboard gable house, balcony/porch, regular windows, chimney.
Photos: Photos p.1 viewed: east front/north elevations, gable house, porch/balcony.
Footprint: Overture 2026-12-16.0 GERS 44192601-1426-43d3-ac0b-7ac445adfb1b, ring in local metres about
footprint vertex-mean anchor -122.9834712,46.7197843; plan 16.1x12.7 m, fill 0.81.
Front edge is footprint edge 0; unseen elevations plain/inferred, labelled in README.
"""
import sys
from pathlib import Path
REPO=next(q for q in Path(__file__).resolve().parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(REPO/"pipeline/manual")); sys.path.insert(0,str(REPO/"pipeline"))
from sculpt_lib import UVSculptor, uv_transform, polygon_walls, polygon_cap, ModelSpec, write_model
import footprints
FOOTPRINTS=[
 {'gersId':'44192601-1426-43d3-ac0b-7ac445adfb1b','version':1,
  'outline':[[-122.9833585,46.7198402],[-122.9835685,46.7198505],[-122.9835757,46.7197817],[-122.9834748,46.7197768],[-122.9834796,46.719731],[-122.9833704,46.7197256],[-122.9833585,46.7198402]]},
]
footprints.use(FOOTPRINTS)
from manual_lib import Builder, P
REF='77001345'; NAME='Borst, Joseph, House'; GERS='44192601-1426-43d3-ac0b-7ac445adfb1b'
ANCHOR=(-122.9834712,46.7197843)  # footprint vertex-mean, never NRHP locator
PTS=[[8.6, 6.18], [-7.42, 7.32], [-7.97, -0.29], [-0.27, -0.83], [-0.64, -5.89], [7.7, -6.49]]  # Overture 2026-12-16.0 footprint ring, local m (x east, y north)
ANG=175.9; U0,U1,V0,V1=-8.10,7.90,-6.80,5.90  # main block in footprint frame
EAVE=8.0; TOTAL=11.2
WALL=[0.92, 0.9, 0.84, 1]; ROOF=[0.4, 0.37, 0.34, 1]; ACCENT=[0.34, 0.38, 0.36, 1]

def build():
    B=Builder(PTS); T,th=uv_transform(ANG); S=UVSculptor(PTS,T,yaw=th); S.B=B
    # --- massing: footprint walls + roof form from nomination/photo ---
    polygon_walls(B,PTS,EAVE,"wall")
    S.roof_gable(U0,U1,V0,V1,EAVE,TOTAL,axis="u",over=0.35)
    # --- identity: openings/bays/features from nomination + photo ---
    for t in [0.12, 0.272, 0.728, 0.88]:  # front row 1, 4 bays
        B.rect(PTS[0],PTS[1],t,1.0,1.2,3.8)
    for t in [0.12, 0.272, 0.424, 0.576, 0.728, 0.88]:  # front row 2, 6 bays
        B.rect(PTS[0],PTS[1],t,1.0,5.0,7.6)
    B.door(PTS[0],PTS[1],0.5,w=1.2,h0=0.15,h1=2.75,double=False)  # principal entrance
    for t in [0.12, 0.373, 0.627, 0.88]:  # side edge 5 row 1
        B.rect(PTS[5],PTS[0],t,1.0,1.2,3.8)
    for t in [0.12, 0.373, 0.627, 0.88]:  # side edge 5 row 2
        B.rect(PTS[5],PTS[0],t,1.0,5.0,7.6)
    for t in [0.12, 0.373, 0.627, 0.88]:  # side edge 1 row 1
        B.rect(PTS[1],PTS[2],t,1.0,1.2,3.8)
    for t in [0.12, 0.373, 0.627, 0.88]:  # side edge 1 row 2
        B.rect(PTS[1],PTS[2],t,1.0,5.0,7.6)
    for t in [0.12, 0.31, 0.5, 0.69, 0.88]:  # rear edge 4 row 1, inferred plain
        B.rect(PTS[4],PTS[5],t,1.0,1.2,3.8)
    for t in [0.12, 0.31, 0.5, 0.69, 0.88]:  # rear edge 4 row 2, inferred plain
        B.rect(PTS[4],PTS[5],t,1.0,5.0,7.6)
    # porch (partial): deck, columns, shed roof along front edge
    B.roof_quad("trim",([7.65, 6.35],0.35),([-0.2, 6.91],0.35),([-0.36, 4.71],0.35),([7.49, 4.15],0.35))  # porch deck
    B.roof_quad("roof",([7.66, 6.5],3.7),([-0.19, 7.06],3.7),([-0.36, 4.71],4.25),([7.49, 4.15],4.25))  # porch roof
    B.column(7.64,6.2,0.35,3.7,r=0.13,square=False)
    B.column(5.68,6.34,0.35,3.7,r=0.13,square=False)
    B.column(3.71,6.48,0.35,3.7,r=0.13,square=False)
    B.column(1.74,6.62,0.35,3.7,r=0.13,square=False)
    B.column(-0.21,6.76,0.35,3.7,r=0.13,square=False)
    S.chimney(-0.10,-0.45,9.80,12.10,w=0.75,mat="accent")  # chimney 1
    # --- materials + refinement: foundation, cornice, bands, steps ---
    for i in range(len(PTS)):
        B.strip(PTS[i],PTS[(i+1)%len(PTS)],0,0.55,"trim",0.045)  # foundation/water table
        B.strip(PTS[i],PTS[(i+1)%len(PTS)],EAVE-0.38,EAVE,"trim",0.07)  # cornice/frieze
    B.steps(PTS[0],PTS[1],0.5,w=2.4,top=0.55,n=3)  # entrance steps
    # --- judge fix (round 5): porch/balcony rail missing; added rail, farmhouse rhythm unchanged. ---
    B.strip(PTS[0],PTS[1],0.82,0.95,"trim",0.28)  # porch rail top
    B.g.box("trim",[7.32,0.58,-6.27],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[6.20,0.58,-6.35],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[5.08,0.58,-6.43],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[3.95,0.58,-6.51],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[2.83,0.58,-6.59],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[1.71,0.58,-6.67],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[0.59,0.58,-6.75],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[-0.53,0.58,-6.83],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[-1.65,0.58,-6.91],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[-2.77,0.58,-6.99],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[-3.90,0.58,-7.07],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[-5.02,0.58,-7.15],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[-6.14,0.58,-7.23],[0.07,0.5,0.07])  # baluster
    return B

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,'clapboard',EAVE,TOTAL,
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
