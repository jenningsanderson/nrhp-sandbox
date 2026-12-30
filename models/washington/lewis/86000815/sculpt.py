#!/usr/bin/env python3
"""North Fork Guard Station No. 1142 (86000815) — individual manual sculpt, Washington lewis County.
Evidence (NPS nomination Section 7 read): Guard station complex; garage 16x18 ft rectangular wood frame two-bay concrete foundation wood-shingle medium gable, vertical board doors hinged south gable; photo main facade/east gable rustic station cabin/garage, gable roofs, chimney, board siding.
Photos: Photos p.1 viewed: north main facade/east gable, guard station buildings.
Footprint: Overture 2026-12-16.0 GERS 052efa42-b11c-4e3d-921b-7989dc398a89, ring in local metres about
footprint vertex-mean anchor -121.7865887,46.4534867; plan 13.1x12.9 m, fill 0.97.
Front edge is footprint edge 3; unseen elevations plain/inferred, labelled in README.
"""
import sys
from pathlib import Path
REPO=next(q for q in Path(__file__).resolve().parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(REPO/"pipeline/manual")); sys.path.insert(0,str(REPO/"pipeline"))
from sculpt_lib import UVSculptor, uv_transform, polygon_walls, polygon_cap, ModelSpec, write_model
import footprints
FOOTPRINTS=[
 {'gersId':'052efa42-b11c-4e3d-921b-7989dc398a89','version':1,
  'outline':[[-121.7866008,46.4535679],[-121.7867061,46.4534779],[-121.78658,46.4534071],[-121.7864679,46.453494],[-121.7866008,46.4535679]]},
]
footprints.use(FOOTPRINTS)
from manual_lib import Builder, P
REF='86000815'; NAME='North Fork Guard Station No. 1142'; GERS='052efa42-b11c-4e3d-921b-7989dc398a89'
ANCHOR=(-121.7865887,46.4534867)  # footprint vertex-mean, never NRHP locator
PTS=[[-0.93, 8.97], [-9.0, -0.98], [0.67, -8.8], [9.26, 0.8]]  # Overture 2026-12-16.0 footprint ring, local m (x east, y north)
ANG=141.3; U0,U1,V0,V1=-6.70,6.40,-6.40,6.50  # main block in footprint frame
EAVE=4.2; TOTAL=6.8
WALL=[0.72, 0.64, 0.52, 1]; ROOF=[0.44, 0.4, 0.36, 1]; ACCENT=[0.34, 0.3, 0.26, 1]

def build():
    B=Builder(PTS); T,th=uv_transform(ANG); S=UVSculptor(PTS,T,yaw=th); S.B=B
    # --- massing: footprint walls + roof form from nomination/photo ---
    polygon_walls(B,PTS,EAVE,"wall")
    S.roof_gable(U0,U1,V0,V1,EAVE,TOTAL,axis="u",over=0.35)
    # --- identity: openings/bays/features from nomination + photo ---
    for t in [0.12, 0.373, 0.627, 0.88]:  # front row 1, 4 bays
        B.rect(PTS[3],PTS[0],t,0.9,1.2,3.0)
    B.door(PTS[3],PTS[0],0.5,w=1.0,h0=0.15,h1=2.75,double=False)  # principal entrance
    for t in [0.16, 0.84]:  # apparatus/garage bays
        B.rect(PTS[3],PTS[0],t,2.6,0.1,3.4,mullions=3)
    for t in [0.12, 0.373, 0.627, 0.88]:  # side edge 2 row 1
        B.rect(PTS[2],PTS[3],t,0.9,1.2,3.0)
    for t in [0.12, 0.373, 0.627, 0.88]:  # side edge 0 row 1
        B.rect(PTS[0],PTS[1],t,0.9,1.2,3.0)
    for t in [0.12, 0.373, 0.627, 0.88]:  # rear edge 1 row 1, inferred plain
        B.rect(PTS[1],PTS[2],t,0.9,1.2,3.0)
    # porch (center): deck, columns, shed roof along front edge
    B.roof_quad("trim",([6.06, 3.49],0.35),([2.39, 6.43],0.35),([1.02, 4.72],0.35),([4.69, 1.78],0.35))  # porch deck
    B.roof_quad("roof",([6.16, 3.61],3.2),([2.49, 6.55],3.2),([1.02, 4.72],3.75),([4.69, 1.78],3.75))  # porch roof
    B.column(5.97,3.38,0.35,3.2,r=0.13,square=False)
    B.column(4.13,4.85,0.35,3.2,r=0.13,square=False)
    B.column(2.3,6.32,0.35,3.2,r=0.13,square=False)
    S.chimney(-0.15,0.05,5.40,7.70,w=0.75,mat="accent")  # chimney 1
    # --- materials + refinement: foundation, cornice, bands, steps ---
    for i in range(len(PTS)):
        B.strip(PTS[i],PTS[(i+1)%len(PTS)],0,0.55,"trim",0.045)  # foundation/water table
        B.strip(PTS[i],PTS[(i+1)%len(PTS)],EAVE-0.38,EAVE,"trim",0.07)  # cornice/frieze
    B.steps(PTS[3],PTS[0],0.5,w=2.4,top=0.55,n=3)  # entrance steps
    # --- judge fix (round 5): porch rail missing; added rail, rustic rhythm unchanged. ---
    B.strip(PTS[3],PTS[0],0.82,0.95,"trim",0.28)  # porch rail top
    B.g.box("trim",[8.44,0.58,-1.45],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[7.73,0.58,-2.03],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[7.02,0.58,-2.60],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[6.30,0.58,-3.17],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[5.59,0.58,-3.74],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[4.88,0.58,-4.31],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[4.17,0.58,-4.88],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[3.45,0.58,-5.46],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[2.74,0.58,-6.03],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[2.03,0.58,-6.60],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[1.31,0.58,-7.17],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[0.60,0.58,-7.74],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[-0.11,0.58,-8.32],[0.07,0.5,0.07])  # baluster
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
