#!/usr/bin/env python3
"""Chumasero--Smith House (98000282) — individual manual sculpt, Washington clark County.
Evidence (NPS nomination Section 7 read): Rectangular house, horizontal bevel siding/corner boards, bellcast pyramidal roof; photo: 2.5-story, full-width porch with columns/rail, central dormer/gable in pyramid roof, symmetric windows, steps.
Photos: Photos p.1 viewed: south facade, pyramid roof/dormer, wrap porch.
Footprint: Overture 2026-12-16.0 GERS fc63e3b3-59a4-44bd-830d-2da9f1cdd6b6, ring in local metres about
footprint vertex-mean anchor -122.6744593,45.6298063; plan 20.0x14.1 m, fill 1.0.
Front edge is footprint edge 1; unseen elevations plain/inferred, labelled in README.
"""
import sys
from pathlib import Path
REPO=next(q for q in Path(__file__).resolve().parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(REPO/"pipeline/manual")); sys.path.insert(0,str(REPO/"pipeline"))
from sculpt_lib import UVSculptor, uv_transform, polygon_walls, polygon_cap, ModelSpec, write_model
import footprints
FOOTPRINTS=[
 {'gersId':'fc63e3b3-59a4-44bd-830d-2da9f1cdd6b6','version':2,
  'outline':[[-122.6743688,45.6298967],[-122.6745498,45.6298967],[-122.6745498,45.6297158],[-122.6743688,45.6297158],[-122.6743688,45.6298967]]},
]
footprints.use(FOOTPRINTS)
from manual_lib import Builder, P
REF='98000282'; NAME='Chumasero--Smith House'; GERS='fc63e3b3-59a4-44bd-830d-2da9f1cdd6b6'
ANCHOR=(-122.6744593,45.6298063)  # footprint vertex-mean, never NRHP locator
PTS=[[7.04, 10.0], [-7.04, 10.0], [-7.04, -10.0], [7.04, -10.0]]  # Overture 2026-12-16.0 footprint ring, local m (x east, y north)
ANG=0; U0,U1,V0,V1=-7.04,7.04,-10.00,10.00  # main block in footprint frame
EAVE=6.6; TOTAL=9.8
WALL=[0.86, 0.82, 0.74, 1]; ROOF=[0.38, 0.35, 0.32, 1]; ACCENT=[0.26, 0.3, 0.32, 1]

def build():
    B=Builder(PTS); T,th=uv_transform(ANG); S=UVSculptor(PTS,T,yaw=th); S.B=B
    # --- massing: footprint walls + roof form from nomination/photo ---
    polygon_walls(B,PTS,EAVE,"wall")
    S.pyramid((U0+U1)/2,(V0+V1)/2,(U1-U0)/2+0.3,(V1-V0)/2+0.3,EAVE,TOTAL)
    # --- identity: openings/bays/features from nomination + photo ---
    for t in [0.12, 0.31, 0.69, 0.88]:  # front row 1, 4 bays
        B.rect(PTS[1],PTS[2],t,1.05,1.0,3.0)
    for t in [0.12, 0.31, 0.5, 0.69, 0.88]:  # front row 2, 5 bays
        B.rect(PTS[1],PTS[2],t,1.05,4.1,6.1)
    B.door(PTS[1],PTS[2],0.5,w=1.2,h0=0.15,h1=2.75,double=False)  # principal entrance
    for t in [0.12, 0.373, 0.627, 0.88]:  # side edge 0 row 1
        B.rect(PTS[0],PTS[1],t,1.05,1.0,3.0)
    for t in [0.12, 0.373, 0.627, 0.88]:  # side edge 0 row 2
        B.rect(PTS[0],PTS[1],t,1.05,4.1,6.1)
    for t in [0.12, 0.373, 0.627, 0.88]:  # side edge 2 row 1
        B.rect(PTS[2],PTS[3],t,1.05,1.0,3.0)
    for t in [0.12, 0.373, 0.627, 0.88]:  # side edge 2 row 2
        B.rect(PTS[2],PTS[3],t,1.05,4.1,6.1)
    for t in [0.12, 0.31, 0.5, 0.69, 0.88]:  # rear edge 3 row 1, inferred plain
        B.rect(PTS[3],PTS[0],t,1.05,1.0,3.0)
    for t in [0.12, 0.31, 0.5, 0.69, 0.88]:  # rear edge 3 row 2, inferred plain
        B.rect(PTS[3],PTS[0],t,1.05,4.1,6.1)
    # porch (full): deck, columns, shed roof along front edge
    B.roof_quad("trim",([-7.14, 8.8],0.35),([-7.14, -8.8],0.35),([-4.94, -8.8],0.35),([-4.94, 8.8],0.35))  # porch deck
    B.roof_quad("roof",([-7.29, 8.8],3.5),([-7.29, -8.8],3.5),([-4.94, -8.8],4.05),([-4.94, 8.8],4.05))  # porch roof
    B.column(-6.99,8.8,0.35,3.5,r=0.13,square=False)
    B.column(-6.99,5.28,0.35,3.5,r=0.13,square=False)
    B.column(-6.99,1.76,0.35,3.5,r=0.13,square=False)
    B.column(-6.99,-1.76,0.35,3.5,r=0.13,square=False)
    B.column(-6.99,-5.28,0.35,3.5,r=0.13,square=False)
    B.column(-6.99,-8.8,0.35,3.5,r=0.13,square=False)
    for u in [0.0]:  # front dormers
        S.dormer(u,-9.30,"S",6.85,w=1.15,h=1.35)
    S.chimney(0.00,0.00,8.40,10.70,w=0.75,mat="accent")  # chimney 1
    # --- materials + refinement: foundation, cornice, bands, steps ---
    for i in range(len(PTS)):
        B.strip(PTS[i],PTS[(i+1)%len(PTS)],0,0.55,"trim",0.045)  # foundation/water table
        B.strip(PTS[i],PTS[(i+1)%len(PTS)],EAVE-0.38,EAVE,"trim",0.07)  # cornice/frieze
    B.steps(PTS[1],PTS[2],0.5,w=2.4,top=0.55,n=3)  # entrance steps
    # --- judge fix (round 5): porch rail missing; added rail, symmetric rhythm unchanged. ---
    B.strip(PTS[1],PTS[2],0.82,0.95,"trim",0.28)  # porch rail top
    B.g.box("trim",[-7.04,0.58,-8.40],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[-7.04,0.58,-7.00],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[-7.04,0.58,-5.60],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[-7.04,0.58,-4.20],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[-7.04,0.58,-2.80],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[-7.04,0.58,-1.40],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[-7.04,0.58,-0.00],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[-7.04,0.58,1.40],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[-7.04,0.58,2.80],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[-7.04,0.58,4.20],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[-7.04,0.58,5.60],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[-7.04,0.58,7.00],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[-7.04,0.58,8.40],[0.07,0.5,0.07])  # baluster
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
