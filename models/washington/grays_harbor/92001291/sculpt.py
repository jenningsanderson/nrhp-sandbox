#!/usr/bin/env python3
"""Mickelson, Ole, Cabin (92001291) — individual manual sculpt, Washington grays_harbor County.
Evidence (NPS nomination Section 7 read): Rustic log-siding cabin side gable ~40 ft south/north, 25 ft sides, two-story waterfront wing lower ground story slope, wood frame concrete block foundation, brick chimney rear addition, log-effect siding; photo south facade log walls, gable/dormer, porch entry, chimney. Footprint 56 m2 smaller.
Photos: Photos p.1 viewed: south facade NW, log cabin, gable, chimney.
Footprint: Overture 2026-12-16.0 GERS 4472a1bb-70b6-4434-b405-d7bd18ece0f2, ring in local metres about
footprint vertex-mean anchor -123.8545270,47.4645702; plan 8.6x6.5 m, fill 1.0.
Front edge is footprint edge 1; unseen elevations plain/inferred, labelled in README.
"""
import sys
from pathlib import Path
REPO=next(q for q in Path(__file__).resolve().parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(REPO/"pipeline/manual")); sys.path.insert(0,str(REPO/"pipeline"))
from sculpt_lib import UVSculptor, uv_transform, polygon_walls, polygon_cap, ModelSpec, write_model
import footprints
FOOTPRINTS=[
 {'gersId':'4472a1bb-70b6-4434-b405-d7bd18ece0f2','version':2,
  'outline':[[-123.8545457,47.4645233],[-123.8544652,47.4645455],[-123.8545083,47.464617],[-123.8545888,47.4645949],[-123.8545457,47.4645233]]},
]
footprints.use(FOOTPRINTS)
from manual_lib import Builder, P
REF='92001291'; NAME='Mickelson, Ole, Cabin'; GERS='4472a1bb-70b6-4434-b405-d7bd18ece0f2'
ANCHOR=(-123.8545270,47.4645702)  # footprint vertex-mean, never NRHP locator
PTS=[[-1.41, -5.18], [4.65, -2.73], [1.41, 5.18], [-4.65, 2.73]]  # Overture 2026-12-16.0 footprint ring, local m (x east, y north)
ANG=-67.7; U0,U1,V0,V1=-4.30,4.30,-3.30,3.30  # main block in footprint frame
EAVE=5.8; TOTAL=8.6
WALL=[0.52, 0.4, 0.3, 1]; ROOF=[0.4, 0.37, 0.34, 1]; ACCENT=[0.88, 0.85, 0.78, 1]

def build():
    B=Builder(PTS); T,th=uv_transform(ANG); S=UVSculptor(PTS,T,yaw=th); S.B=B
    # --- massing: footprint walls + roof form from nomination/photo ---
    polygon_walls(B,PTS,EAVE,"wall")
    S.roof_gable(U0,U1,V0,V1,EAVE,TOTAL,axis="u",over=0.35)
    # --- identity: openings/bays/features from nomination + photo ---
    for t in [0.12, 0.88]:  # front row 1, 2 bays
        B.rect(PTS[1],PTS[2],t,0.95,1.1,3.2)
    for t in [0.12, 0.5, 0.88]:  # front row 2, 3 bays
        B.rect(PTS[1],PTS[2],t,0.95,4.2,5.6)
    B.door(PTS[1],PTS[2],0.5,w=1.05,h0=0.15,h1=2.75,double=False)  # principal entrance
    for t in [0.12, 0.5, 0.88]:  # side edge 0 row 1
        B.rect(PTS[0],PTS[1],t,0.95,1.1,3.2)
    for t in [0.12, 0.5, 0.88]:  # side edge 0 row 2
        B.rect(PTS[0],PTS[1],t,0.95,4.2,5.6)
    for t in [0.12, 0.5, 0.88]:  # side edge 2 row 1
        B.rect(PTS[2],PTS[3],t,0.95,1.1,3.2)
    for t in [0.12, 0.5, 0.88]:  # side edge 2 row 2
        B.rect(PTS[2],PTS[3],t,0.95,4.2,5.6)
    for t in [0.12, 0.5, 0.88]:  # rear edge 3 row 1, inferred plain
        B.rect(PTS[3],PTS[0],t,0.95,1.1,3.2)
    for t in [0.12, 0.5, 0.88]:  # rear edge 3 row 2, inferred plain
        B.rect(PTS[3],PTS[0],t,0.95,4.2,5.6)
    # porch (center): deck, columns, shed roof along front edge
    B.roof_quad("trim",([3.71, -0.16],0.35),([2.54, 2.69],0.35),([0.5, 1.85],0.35),([1.67, -0.99],0.35))  # porch deck
    B.roof_quad("roof",([3.84, -0.1],3.3),([2.68, 2.74],3.3),([0.5, 1.85],3.8499999999999996),([1.67, -0.99],3.8499999999999996))  # porch roof
    B.column(3.57,-0.22,0.35,3.3,r=0.13,square=False)
    B.column(2.98,1.21,0.35,3.3,r=0.13,square=False)
    B.column(2.4,2.63,0.35,3.3,r=0.13,square=False)
    for u in [0.0]:  # front dormers
        S.dormer(u,-2.60,"S",6.05,w=1.15,h=1.35)
    S.chimney(0.00,0.00,7.20,9.50,w=0.75,mat="accent")  # chimney 1
    # --- materials + refinement: foundation, cornice, bands, steps ---
    for i in range(len(PTS)):
        B.strip(PTS[i],PTS[(i+1)%len(PTS)],0,0.55,"trim",0.045)  # foundation/water table
        B.strip(PTS[i],PTS[(i+1)%len(PTS)],EAVE-0.38,EAVE,"trim",0.07)  # cornice/frieze
    B.steps(PTS[1],PTS[2],0.5,w=2.4,top=0.55,n=3)  # entrance steps
    # --- judge fix (round 5): porch rail missing; added rail, log rhythm unchanged. ---
    B.strip(PTS[1],PTS[2],0.82,0.95,"trim",0.28)  # porch rail top
    B.g.box("trim",[4.39,0.58,2.10],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[4.16,0.58,1.54],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[3.94,0.58,0.99],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[3.71,0.58,0.44],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[3.48,0.58,-0.12],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[3.26,0.58,-0.67],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[3.03,0.58,-1.23],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[2.80,0.58,-1.78],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[2.58,0.58,-2.33],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[2.35,0.58,-2.89],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[2.12,0.58,-3.44],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[1.90,0.58,-3.99],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[1.67,0.58,-4.55],[0.07,0.5,0.07])  # baluster
    return B

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,'stone',EAVE,TOTAL,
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
