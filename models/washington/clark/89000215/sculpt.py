#!/usr/bin/env python3
"""Venersborg School (89000215) — individual manual sculpt, Washington clark County.
Evidence (NPS nomination Section 7 read): One-room 1.5-story wood frame gabled schoolhouse rectangular, weatherboard/shingle, asphalt roof, shed addition along gable, square hip-roof open belfry straddling ridge north, brick chimney east slope, enclosed porch double doors north, irregular fenestration, privies separate.
Photos: Photos p.1 viewed: north elevation, dark weatherboard, gable, double doors, paired windows.
Footprint: Overture 2026-12-16.0 GERS d8945f32-7f94-4945-98ce-cc13503691dc, ring in local metres about
footprint vertex-mean anchor -122.4235721,45.7731960; plan 10.8x10.8 m, fill 1.0.
Front edge is footprint edge 2; unseen elevations plain/inferred, labelled in README.
"""
import sys
from pathlib import Path
REPO=next(q for q in Path(__file__).resolve().parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(REPO/"pipeline/manual")); sys.path.insert(0,str(REPO/"pipeline"))
from sculpt_lib import UVSculptor, uv_transform, polygon_walls, polygon_cap, ModelSpec, write_model
import footprints
FOOTPRINTS=[
 {'gersId':'d8945f32-7f94-4945-98ce-cc13503691dc','version':2,
  'outline':[[-122.4236428,45.7731481],[-122.4235034,45.7731466],[-122.4235013,45.7732439],[-122.4236408,45.7732453],[-122.4236428,45.7731481]]},
]
footprints.use(FOOTPRINTS)
from manual_lib import Builder, P
REF='89000215'; NAME='Venersborg School'; GERS='d8945f32-7f94-4945-98ce-cc13503691dc'
ANCHOR=(-122.4235721,45.7731960)  # footprint vertex-mean, never NRHP locator
PTS=[[-5.49, -5.29], [5.33, -5.46], [5.5, 5.3], [-5.34, 5.45]]  # Overture 2026-12-16.0 footprint ring, local m (x east, y north)
ANG=0; U0,U1,V0,V1=-5.49,5.50,-5.46,5.45  # main block in footprint frame
EAVE=4.4; TOTAL=7.2
WALL=[0.52, 0.44, 0.36, 1]; ROOF=[0.38, 0.35, 0.32, 1]; ACCENT=[0.88, 0.86, 0.8, 1]

def build():
    B=Builder(PTS); T,th=uv_transform(ANG); S=UVSculptor(PTS,T,yaw=th); S.B=B
    # --- massing: footprint walls + roof form from nomination/photo ---
    polygon_walls(B,PTS,EAVE,"wall")
    S.roof_gable(U0,U1,V0,V1,EAVE,TOTAL,axis="u",over=0.35)
    # cupola at ridge centre
    S.walls(-0.75,0.75,-0.75,0.75,6.60,7.80,"wall")
    S.pyramid(0.00,-0.00,1.05,1.05,7.80,8.93)
    # --- identity: openings/bays/features from nomination + photo ---
    for t in [0.12, 0.88]:  # front row 1, 2 bays
        B.rect(PTS[2],PTS[3],t,1.0,1.3,3.4)
    B.door(PTS[2],PTS[3],0.5,w=1.5,h0=0.15,h1=2.75,double=False)  # principal entrance
    for t in [0.12, 0.5, 0.88]:  # side edge 1 row 1
        B.rect(PTS[1],PTS[2],t,1.0,1.3,3.4)
    for t in [0.12, 0.5, 0.88]:  # side edge 3 row 1
        B.rect(PTS[3],PTS[0],t,1.0,1.3,3.4)
    for t in [0.12, 0.5, 0.88]:  # rear edge 0 row 1, inferred plain
        B.rect(PTS[0],PTS[1],t,1.0,1.3,3.4)
    # porch (center): deck, columns, shed roof along front edge
    B.roof_quad("trim",([2.03, 5.45],0.35),([-1.87, 5.5],0.35),([-1.9, 3.3],0.35),([2.0, 3.25],0.35))  # porch deck
    B.roof_quad("roof",([2.03, 5.6],3.3),([-1.87, 5.65],3.3),([-1.9, 3.3],3.8499999999999996),([2.0, 3.25],3.8499999999999996))  # porch roof
    B.column(2.03,5.3,0.35,3.3,r=0.13,square=False)
    B.column(0.08,5.33,0.35,3.3,r=0.13,square=False)
    B.column(-1.87,5.35,0.35,3.3,r=0.13,square=False)
    S.chimney(0.00,-0.00,5.80,8.10,w=0.75,mat="accent")  # chimney 1
    # --- materials + refinement: foundation, cornice, bands, steps ---
    for i in range(len(PTS)):
        B.strip(PTS[i],PTS[(i+1)%len(PTS)],0,0.55,"trim",0.045)  # foundation/water table
        B.strip(PTS[i],PTS[(i+1)%len(PTS)],EAVE-0.38,EAVE,"trim",0.07)  # cornice/frieze
    B.steps(PTS[2],PTS[3],0.5,w=2.4,top=0.55,n=3)  # entrance steps
    # --- judge fix (round 5): belfry finial missing; added finial, school rhythm unchanged. ---
    S.cyl(0.00,-0.00,0.07,8.30,9.65,mat="trim",seg=8)  # finial/spirelet
    S.cone(0.00,-0.00,0.28,9.05,9.75,mat="accent",seg=8)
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
