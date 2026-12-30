#!/usr/bin/env python3
"""Glenwood School (92000697) — individual manual sculpt, Washington clark County.
Evidence (NPS nomination Section 7 read): Classical Revival T-shaped school ~40x50 ft, two gabled classroom wings at right angles, drop siding/cornerboards, tall banded windows with hoods, open porch shed roof knee braces, square bay, pedimented gables, belfry. Matched footprint is only 25 m2, far smaller than school.
Photos: Photos p.1 viewed: T school, gable wings, belfry, porch, tall windows.
Footprint: Overture 2026-12-16.0 GERS 29bbc3f4-30a4-43b7-8511-a25571e9d61d, ring in local metres about
footprint vertex-mean anchor -122.5830350,45.7181799; plan 5.6x4.7 m, fill 0.96.
Front edge is footprint edge 5; unseen elevations plain/inferred, labelled in README.
"""
import sys
from pathlib import Path
REPO=next(q for q in Path(__file__).resolve().parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(REPO/"pipeline/manual")); sys.path.insert(0,str(REPO/"pipeline"))
from sculpt_lib import UVSculptor, uv_transform, polygon_walls, polygon_cap, ModelSpec, write_model
import footprints
FOOTPRINTS=[
 {'gersId':'29bbc3f4-30a4-43b7-8511-a25571e9d61d','version':1,
  'outline':[[-122.5830031,45.7181534],[-122.5830031,45.7181908],[-122.5830271,45.7181908],[-122.5830271,45.7181955],[-122.5830747,45.7181955],[-122.5830747,45.7181534],[-122.5830031,45.7181534]]},
]
footprints.use(FOOTPRINTS)
from manual_lib import Builder, P
REF='92000697'; NAME='Glenwood School'; GERS='29bbc3f4-30a4-43b7-8511-a25571e9d61d'
ANCHOR=(-122.5830350,45.7181799)  # footprint vertex-mean, never NRHP locator
PTS=[[2.48, -2.93], [2.48, 1.2], [0.61, 1.2], [0.61, 1.72], [-3.09, 1.72], [-3.09, -2.93]]  # Overture 2026-12-16.0 footprint ring, local m (x east, y north)
ANG=0; U0,U1,V0,V1=-3.09,2.48,-2.93,1.72  # main block in footprint frame
EAVE=4.4; TOTAL=7.0
WALL=[0.88, 0.86, 0.8, 1]; ROOF=[0.4, 0.37, 0.33, 1]; ACCENT=[0.26, 0.3, 0.32, 1]

def build():
    B=Builder(PTS); T,th=uv_transform(ANG); S=UVSculptor(PTS,T,yaw=th); S.B=B
    # --- massing: footprint walls + roof form from nomination/photo ---
    polygon_walls(B,PTS,EAVE,"wall")
    S.roof_gable(U0,U1,V0,V1,EAVE,TOTAL,axis="u",over=0.35)
    # cupola at ridge centre
    S.walls(-0.90,0.30,-1.21,-0.01,6.40,7.60,"wall")
    S.pyramid(-0.30,-0.61,0.90,0.90,7.60,8.50)
    # --- identity: openings/bays/features from nomination + photo ---
    for t in [0.12, 0.88]:  # front row 1, 2 bays
        B.rect(PTS[5],PTS[0],t,0.95,1.3,3.6)
    B.door(PTS[5],PTS[0],0.5,w=1.0,h0=0.15,h1=2.75,double=False)  # principal entrance
    for t in [0.12, 0.88]:  # side edge 4 row 1
        B.rect(PTS[4],PTS[5],t,0.95,1.3,3.6)
    for t in [0.12, 0.88]:  # side edge 0 row 1
        B.rect(PTS[0],PTS[1],t,0.95,1.3,3.6)
    for t in [0.12, 0.5, 0.88]:  # rear edge 3 row 1, inferred plain
        B.rect(PTS[3],PTS[4],t,0.95,1.3,3.6)
    # porch (center): deck, columns, shed roof along front edge
    B.roof_quad("trim",([-1.31, -3.03],0.35),([0.7, -3.03],0.35),([0.7, -0.83],0.35),([-1.31, -0.83],0.35))  # porch deck
    B.roof_quad("roof",([-1.31, -3.18],3.4),([0.7, -3.18],3.4),([0.7, -0.83],3.95),([-1.31, -0.83],3.95))  # porch roof
    B.column(-1.31,-2.88,0.35,3.4,r=0.13,square=False)
    B.column(-0.3,-2.88,0.35,3.4,r=0.13,square=False)
    B.column(0.7,-2.88,0.35,3.4,r=0.13,square=False)
    # --- materials + refinement: foundation, cornice, bands, steps ---
    for i in range(len(PTS)):
        B.strip(PTS[i],PTS[(i+1)%len(PTS)],0,0.55,"trim",0.045)  # foundation/water table
        B.strip(PTS[i],PTS[(i+1)%len(PTS)],EAVE-0.38,EAVE,"trim",0.07)  # cornice/frieze
    B.steps(PTS[5],PTS[0],0.5,w=2.4,top=0.55,n=3)  # entrance steps
    # --- judge fix (round 5): belfry finial missing; added finial, window rhythm unchanged. ---
    S.cyl(-0.30,-0.61,0.07,8.10,9.45,mat="trim",seg=8)  # finial/spirelet
    S.cone(-0.30,-0.61,0.28,8.85,9.55,mat="accent",seg=8)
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
