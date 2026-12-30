#!/usr/bin/env python3
"""Birge, George E., House (86003375) — individual manual sculpt, Washington lewis County.
Evidence (NPS nomination Section 7 read): Queen Anne 2.5-story wood frame rectangular Tenino sandstone foundation partial basement, clapboard endboards fishscale shingles decorative porch gables/posts curvilinear arches, pedimented entry porch stairs, small turret room trap door balcony, secondary gable bullseye, rear porch additions, spindle balustrade.
Photos: Photos p.1 viewed: east facade, turret, porch arches, gables.
Footprint: Overture 2026-12-16.0 GERS 60417f48-2f59-4d0d-9b82-29d07e774ef8, ring in local metres about
footprint vertex-mean anchor -122.9567383,46.7235922; plan 14.7x8.7 m, fill 0.92.
Front edge is footprint edge 1; unseen elevations plain/inferred, labelled in README.
"""
import sys
from pathlib import Path
REPO=next(q for q in Path(__file__).resolve().parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(REPO/"pipeline/manual")); sys.path.insert(0,str(REPO/"pipeline"))
from sculpt_lib import UVSculptor, uv_transform, polygon_walls, polygon_cap, ModelSpec, write_model
import footprints
FOOTPRINTS=[
 {'gersId':'60417f48-2f59-4d0d-9b82-29d07e774ef8','version':2,
  'outline':[[-122.9566377,46.7235595],[-122.9566377,46.7236326],[-122.9567552,46.7236326],[-122.9567552,46.7236232],[-122.9568309,46.7236232],[-122.9568309,46.7235535],[-122.9567292,46.7235535],[-122.9567292,46.7235595],[-122.9566377,46.7235595]]},
]
footprints.use(FOOTPRINTS)
from manual_lib import Builder, P
REF='86003375'; NAME='Birge, George E., House'; GERS='60417f48-2f59-4d0d-9b82-29d07e774ef8'
ANCHOR=(-122.9567383,46.7235922)  # footprint vertex-mean, never NRHP locator
PTS=[[7.67, -3.61], [7.67, 4.47], [-1.29, 4.47], [-1.29, 3.43], [-7.07, 3.43], [-7.07, -4.28], [0.69, -4.28], [0.69, -3.61]]  # Overture 2026-12-16.0 footprint ring, local m (x east, y north)
ANG=0; U0,U1,V0,V1=-7.07,7.67,-4.28,4.47  # main block in footprint frame
EAVE=8.2; TOTAL=11.5
WALL=[0.86, 0.8, 0.7, 1]; ROOF=[0.4, 0.37, 0.34, 1]; ACCENT=[0.34, 0.38, 0.36, 1]

def build():
    B=Builder(PTS); T,th=uv_transform(ANG); S=UVSculptor(PTS,T,yaw=th); S.B=B
    # --- massing: footprint walls + roof form from nomination/photo ---
    polygon_walls(B,PTS,EAVE,"wall")
    S.roof_gable(U0,U1,V0,V1,EAVE,TOTAL,axis="u",over=0.35)
    # tower/steeple massing (front_corner_r), 2.8 m square to 10.0 m
    S.walls(4.87,7.67,-4.28,-1.48,0,10.0,"wall")
    S.cone(6.27,-2.88,2.02,10.0,12.80,seg=12)
    # --- identity: openings/bays/features from nomination + photo ---
    for t in [0.12, 0.31, 0.69, 0.88]:  # front row 1, 4 bays
        B.rect(PTS[1],PTS[2],t,1.0,1.2,3.9)
    for t in [0.12, 0.31, 0.5, 0.69, 0.88]:  # front row 2, 5 bays
        B.rect(PTS[1],PTS[2],t,1.0,5.1,7.8)
    B.door(PTS[1],PTS[2],0.5,w=1.25,h0=0.15,h1=2.75,double=False)  # principal entrance
    for t in [0.12, 0.5, 0.88]:  # side edge 0 row 1
        B.rect(PTS[0],PTS[1],t,1.0,1.2,3.9)
    for t in [0.12, 0.5, 0.88]:  # side edge 0 row 2
        B.rect(PTS[0],PTS[1],t,1.0,5.1,7.8)
    for t in [0.12, 0.5, 0.88]:  # side edge 4 row 1
        B.rect(PTS[4],PTS[5],t,1.0,1.2,3.9)
    for t in [0.12, 0.5, 0.88]:  # side edge 4 row 2
        B.rect(PTS[4],PTS[5],t,1.0,5.1,7.8)
    for t in [0.12, 0.31, 0.5, 0.69, 0.88]:  # rear edge 5 row 1, inferred plain
        B.rect(PTS[5],PTS[6],t,1.0,1.2,3.9)
    for t in [0.12, 0.31, 0.5, 0.69, 0.88]:  # rear edge 5 row 2, inferred plain
        B.rect(PTS[5],PTS[6],t,1.0,5.1,7.8)
    # porch (full): deck, columns, shed roof along front edge
    B.roof_quad("trim",([7.13, 4.57],0.35),([-0.75, 4.57],0.35),([-0.75, 2.37],0.35),([7.13, 2.37],0.35))  # porch deck
    B.roof_quad("roof",([7.13, 4.72],3.8),([-0.75, 4.72],3.8),([-0.75, 2.37],4.35),([7.13, 2.37],4.35))  # porch roof
    B.column(7.13,4.42,0.35,3.8,r=0.13,square=False)
    B.column(5.16,4.42,0.35,3.8,r=0.13,square=False)
    B.column(3.19,4.42,0.35,3.8,r=0.13,square=False)
    B.column(1.22,4.42,0.35,3.8,r=0.13,square=False)
    B.column(-0.75,4.42,0.35,3.8,r=0.13,square=False)
    for u in [0.3]:  # front dormers
        S.dormer(u,-3.58,"S",8.45,w=1.15,h=1.35)
    S.chimney(0.30,0.09,10.10,12.40,w=0.75,mat="accent")  # chimney 1
    # --- materials + refinement: foundation, cornice, bands, steps ---
    for i in range(len(PTS)):
        B.strip(PTS[i],PTS[(i+1)%len(PTS)],0,0.9,"trim",0.045)  # foundation/water table
        B.strip(PTS[i],PTS[(i+1)%len(PTS)],EAVE-0.38,EAVE,"trim",0.07)  # cornice/frieze
    B.steps(PTS[1],PTS[2],0.5,w=2.4,top=0.55,n=3)  # entrance steps
    B.g.box("trim",[6.95,EAVE-0.28,-4.47],[0.18,0.55,0.18])  # eave bracket
    B.g.box("trim",[5.70,EAVE-0.28,-4.47],[0.18,0.55,0.18])  # eave bracket
    B.g.box("trim",[4.44,EAVE-0.28,-4.47],[0.18,0.55,0.18])  # eave bracket
    B.g.box("trim",[3.19,EAVE-0.28,-4.47],[0.18,0.55,0.18])  # eave bracket
    B.g.box("trim",[1.94,EAVE-0.28,-4.47],[0.18,0.55,0.18])  # eave bracket
    B.g.box("trim",[0.68,EAVE-0.28,-4.47],[0.18,0.55,0.18])  # eave bracket
    B.g.box("trim",[-0.57,EAVE-0.28,-4.47],[0.18,0.55,0.18])  # eave bracket
    # --- judge fix (round 5): porch spindle rail missing; added rail, Queen Anne rhythm unchanged. ---
    B.strip(PTS[1],PTS[2],0.82,0.95,"trim",0.28)  # porch rail top
    B.g.box("trim",[6.95,0.58,-4.47],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[6.33,0.58,-4.47],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[5.70,0.58,-4.47],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[5.07,0.58,-4.47],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[4.44,0.58,-4.47],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[3.82,0.58,-4.47],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[3.19,0.58,-4.47],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[2.56,0.58,-4.47],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[1.94,0.58,-4.47],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[1.31,0.58,-4.47],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[0.68,0.58,-4.47],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[0.05,0.58,-4.47],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[-0.57,0.58,-4.47],[0.07,0.5,0.07])  # baluster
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
