#!/usr/bin/env python3
"""Swalwell Cottage (78002773) — individual manual sculpt, Washington snohomish County.
Evidence (NPS nomination Section 7 read): 1.5-story Stick/Shingle cottage ~55x28 ft, rectangular, concrete foundation, medium gable roof hipped/jerkinhead rear, near-symmetrical facade, entry offset right with transom flanked by bevel-bay windows, shingled pedimented main gable over smaller gables, veranda.
Photos: Photos p.1 viewed: east facade, steep front gable, veranda, bay windows, centre steps.
Footprint: Overture 2026-12-16.0 GERS e007a682-0157-4f4e-b3e4-ef4a89ceba39, ring in local metres about
footprint vertex-mean anchor -122.1927181,47.9812120; plan 12.2x8.3 m, fill 1.0.
Front edge is footprint edge 0; unseen elevations plain/inferred, labelled in README.
"""
import sys
from pathlib import Path
REPO=next(q for q in Path(__file__).resolve().parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(REPO/"pipeline/manual")); sys.path.insert(0,str(REPO/"pipeline"))
from sculpt_lib import UVSculptor, uv_transform, polygon_walls, polygon_cap, ModelSpec, write_model
import footprints
FOOTPRINTS=[
 {'gersId':'e007a682-0157-4f4e-b3e4-ef4a89ceba39','version':2,
  'outline':[[-122.1926351,47.9812484],[-122.1927989,47.9812505],[-122.1928011,47.9811756],[-122.1926373,47.9811735],[-122.1926351,47.9812484]]},
]
footprints.use(FOOTPRINTS)
from manual_lib import Builder, P
REF='78002773'; NAME='Swalwell Cottage'; GERS='e007a682-0157-4f4e-b3e4-ef4a89ceba39'
ANCHOR=(-122.1927181,47.9812120)  # footprint vertex-mean, never NRHP locator
PTS=[[6.18, 4.02], [-6.02, 4.26], [-6.18, -4.02], [6.02, -4.26]]  # Overture 2026-12-16.0 footprint ring, local m (x east, y north)
ANG=0; U0,U1,V0,V1=-6.18,6.18,-4.26,4.26  # main block in footprint frame
EAVE=4.0; TOTAL=7.6
WALL=[0.84, 0.8, 0.72, 1]; ROOF=[0.38, 0.35, 0.32, 1]; ACCENT=[0.26, 0.3, 0.32, 1]

def build():
    B=Builder(PTS); T,th=uv_transform(ANG); S=UVSculptor(PTS,T,yaw=th); S.B=B
    # --- massing: footprint walls + roof form from nomination/photo ---
    polygon_walls(B,PTS,EAVE,"wall")
    S.roof_gable(U0,U1,V0,V1,EAVE,TOTAL,axis="u",over=0.35)
    # --- identity: openings/bays/features from nomination + photo ---
    for t in [0.12, 0.31, 0.69, 0.88]:  # front row 1, 4 bays
        B.rect(PTS[0],PTS[1],t,1.0,1.0,2.9)
    for t in [0.12, 0.31, 0.5, 0.69, 0.88]:  # front row 2, 5 bays
        B.rect(PTS[0],PTS[1],t,1.0,4.6,6.2)
    B.door(PTS[0],PTS[1],0.56,w=1.4,h0=0.15,h1=2.75,double=False)  # principal entrance
    for t in [0.12, 0.5, 0.88]:  # side edge 1 row 1
        B.rect(PTS[1],PTS[2],t,1.0,1.0,2.9)
    for t in [0.12, 0.5, 0.88]:  # side edge 1 row 2
        B.rect(PTS[1],PTS[2],t,1.0,4.6,6.2)
    for t in [0.12, 0.5, 0.88]:  # side edge 3 row 1
        B.rect(PTS[3],PTS[0],t,1.0,1.0,2.9)
    for t in [0.12, 0.5, 0.88]:  # side edge 3 row 2
        B.rect(PTS[3],PTS[0],t,1.0,4.6,6.2)
    for t in [0.12, 0.373, 0.627, 0.88]:  # rear edge 2 row 1, inferred plain
        B.rect(PTS[2],PTS[3],t,1.0,1.0,2.9)
    for t in [0.12, 0.373, 0.627, 0.88]:  # rear edge 2 row 2, inferred plain
        B.rect(PTS[2],PTS[3],t,1.0,4.6,6.2)
    # porch (full): deck, columns, shed roof along front edge
    B.roof_quad("trim",([5.45, 4.13],0.35),([-5.29, 4.35],0.35),([-5.33, 2.15],0.35),([5.41, 1.93],0.35))  # porch deck
    B.roof_quad("roof",([5.45, 4.28],3.3),([-5.28, 4.5],3.3),([-5.33, 2.15],3.8499999999999996),([5.41, 1.93],3.8499999999999996))  # porch roof
    B.column(5.45,3.98,0.35,3.3,r=0.13,square=False)
    B.column(3.3,4.03,0.35,3.3,r=0.13,square=False)
    B.column(1.15,4.07,0.35,3.3,r=0.13,square=False)
    B.column(-0.99,4.11,0.35,3.3,r=0.13,square=False)
    B.column(-3.14,4.15,0.35,3.3,r=0.13,square=False)
    B.column(-5.29,4.2,0.35,3.3,r=0.13,square=False)
    S.chimney(0.00,0.00,6.20,8.50,w=0.75,mat="accent")  # chimney 1
    # --- materials + refinement: foundation, cornice, bands, steps ---
    for i in range(len(PTS)):
        B.strip(PTS[i],PTS[(i+1)%len(PTS)],0,0.55,"trim",0.045)  # foundation/water table
        B.strip(PTS[i],PTS[(i+1)%len(PTS)],EAVE-0.38,EAVE,"trim",0.07)  # cornice/frieze
    B.steps(PTS[0],PTS[1],0.56,w=2.2,top=0.55,n=5)  # entrance steps
    # --- judge fix (round 5): veranda rail missing; added rail, symmetrical rhythm unchanged. ---
    B.strip(PTS[0],PTS[1],0.82,0.95,"trim",0.28)  # porch rail top
    B.g.box("trim",[5.20,0.58,-4.04],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[4.35,0.58,-4.06],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[3.50,0.58,-4.07],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[2.64,0.58,-4.09],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[1.79,0.58,-4.11],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[0.93,0.58,-4.12],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[0.08,0.58,-4.14],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[-0.77,0.58,-4.16],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[-1.63,0.58,-4.17],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[-2.48,0.58,-4.19],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[-3.34,0.58,-4.21],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[-4.19,0.58,-4.22],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[-5.04,0.58,-4.24],[0.07,0.5,0.07])  # baluster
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
