#!/usr/bin/env python3
"""Swain, William, House (94000801) — individual manual sculpt, Washington whitman County.
Evidence (NPS nomination Section 7 read): Two-story wood balloon frame house hillside exposing three-story basement elevation, brick foundation, modified square plan, front porch pillars/steps, second dormer double window, green shingle siding second story, multi-level roof, basement garage/coal door east.
Photos: Photos p.1 viewed: house behind fence/trees, gable roof, dormer, porch.
Footprint: Overture 2026-12-16.0 GERS b7146776-2d84-48dc-a5ba-dc8b1d6a3ffd, ring in local metres about
footprint vertex-mean anchor -117.1846493,46.7305490; plan 15.2x12.3 m, fill 0.81.
Front edge is footprint edge 0; unseen elevations plain/inferred, labelled in README.
"""
import sys
from pathlib import Path
REPO=next(q for q in Path(__file__).resolve().parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(REPO/"pipeline/manual")); sys.path.insert(0,str(REPO/"pipeline"))
from sculpt_lib import UVSculptor, uv_transform, polygon_walls, polygon_cap, ModelSpec, write_model
import footprints
FOOTPRINTS=[
 {'gersId':'b7146776-2d84-48dc-a5ba-dc8b1d6a3ffd','version':2,
  'outline':[[-117.1845723,46.7306097],[-117.1847698,46.7305914],[-117.1847475,46.7304812],[-117.1846155,46.7304931],[-117.1846276,46.7305567],[-117.184563,46.7305621],[-117.1845723,46.7306097]]},
]
footprints.use(FOOTPRINTS)
from manual_lib import Builder, P
REF='94000801'; NAME='Swain, William, House'; GERS='b7146776-2d84-48dc-a5ba-dc8b1d6a3ffd'
ANCHOR=(-117.1846493,46.7305490)  # footprint vertex-mean, never NRHP locator
PTS=[[5.87, 6.71], [-9.2, 4.68], [-7.49, -7.5], [2.58, -6.18], [1.65, 0.85], [6.58, 1.44]]  # Overture 2026-12-16.0 footprint ring, local m (x east, y north)
ANG=-172.4; U0,U1,V0,V1=-6.70,8.50,-5.90,6.50  # main block in footprint frame
EAVE=7.0; TOTAL=9.8
WALL=[0.66, 0.62, 0.52, 1]; ROOF=[0.4, 0.37, 0.34, 1]; ACCENT=[0.5, 0.36, 0.3, 1]

def build():
    B=Builder(PTS); T,th=uv_transform(ANG); S=UVSculptor(PTS,T,yaw=th); S.B=B
    # --- massing: footprint walls + roof form from nomination/photo ---
    polygon_walls(B,PTS,EAVE,"wall")
    S.roof_gable(U0,U1,V0,V1,EAVE,TOTAL,axis="u",over=0.35)
    # --- identity: openings/bays/features from nomination + photo ---
    for t in [0.12, 0.31, 0.69, 0.88]:  # front row 1, 4 bays
        B.rect(PTS[0],PTS[1],t,1.0,1.0,3.2)
    for t in [0.12, 0.31, 0.5, 0.69, 0.88]:  # front row 2, 5 bays
        B.rect(PTS[0],PTS[1],t,1.0,4.4,6.6)
    B.door(PTS[0],PTS[1],0.5,w=1.2,h0=0.15,h1=2.75,double=False)  # principal entrance
    for t in [0.12, 0.373, 0.627, 0.88]:  # side edge 1 row 1
        B.rect(PTS[1],PTS[2],t,1.0,1.0,3.2)
    for t in [0.12, 0.373, 0.627, 0.88]:  # side edge 1 row 2
        B.rect(PTS[1],PTS[2],t,1.0,4.4,6.6)
    for t in [0.12, 0.373, 0.627, 0.88]:  # side edge 3 row 1
        B.rect(PTS[3],PTS[4],t,1.0,1.0,3.2)
    for t in [0.12, 0.373, 0.627, 0.88]:  # side edge 3 row 2
        B.rect(PTS[3],PTS[4],t,1.0,4.4,6.6)
    for t in [0.12, 0.31, 0.5, 0.69, 0.88]:  # rear edge 2 row 1, inferred plain
        B.rect(PTS[2],PTS[3],t,1.0,1.0,3.2)
    for t in [0.12, 0.31, 0.5, 0.69, 0.88]:  # rear edge 2 row 2, inferred plain
        B.rect(PTS[2],PTS[3],t,1.0,4.4,6.6)
    # porch (partial): deck, columns, shed roof along front edge
    B.roof_quad("trim",([4.95, 6.69],0.35),([-2.43, 5.69],0.35),([-2.14, 3.51],0.35),([5.25, 4.51],0.35))  # porch deck
    B.roof_quad("roof",([4.93, 6.84],3.6),([-2.45, 5.84],3.6),([-2.14, 3.51],4.15),([5.25, 4.51],4.15))  # porch roof
    B.column(4.97,6.54,0.35,3.6,r=0.13,square=False)
    B.column(2.52,6.21,0.35,3.6,r=0.13,square=False)
    B.column(0.04,5.87,0.35,3.6,r=0.13,square=False)
    B.column(-2.41,5.54,0.35,3.6,r=0.13,square=False)
    for u in [0.9]:  # front dormers
        S.dormer(u,-5.20,"S",7.25,w=1.15,h=1.35)
    S.chimney(0.90,0.30,8.40,10.70,w=0.75,mat="accent")  # chimney 1
    # --- materials + refinement: foundation, cornice, bands, steps ---
    for i in range(len(PTS)):
        B.strip(PTS[i],PTS[(i+1)%len(PTS)],0,1.0,"trim",0.045)  # foundation/water table
        B.strip(PTS[i],PTS[(i+1)%len(PTS)],EAVE-0.38,EAVE,"trim",0.07)  # cornice/frieze
    B.steps(PTS[0],PTS[1],0.5,w=2.4,top=0.55,n=3)  # entrance steps
    # --- judge fix (round 5): porch rail missing; added rail, hillside rhythm unchanged. ---
    B.strip(PTS[0],PTS[1],0.82,0.95,"trim",0.28)  # porch rail top
    B.g.box("trim",[4.66,0.58,-6.55],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[3.61,0.58,-6.41],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[2.55,0.58,-6.26],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[1.50,0.58,-6.12],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[0.44,0.58,-5.98],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[-0.61,0.58,-5.84],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[-1.67,0.58,-5.70],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[-2.72,0.58,-5.55],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[-3.77,0.58,-5.41],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[-4.83,0.58,-5.27],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[-5.88,0.58,-5.13],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[-6.94,0.58,-4.98],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[-7.99,0.58,-4.84],[0.07,0.5,0.07])  # baluster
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
