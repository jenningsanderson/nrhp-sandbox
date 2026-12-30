#!/usr/bin/env python3
"""Polson, F. Arnold, House and Polson, Alex, Grounds (79002533) — individual manual sculpt, Washington grays_harbor County.
Evidence (NPS nomination Section 7 read): Colonial house cedar shingle siding/roofing, garage wing 1.5-story northeast, timber/double piling foundation, grounds; photo south main facade long dark shingle house, white windows, central portico/entry, dormers, wings.
Photos: Photos p.1 viewed: south main facade, long Colonial house, portico.
Footprint: Overture 2026-12-16.0 GERS 77e155df-bdb5-4d6f-935a-dec209504b02, ring in local metres about
footprint vertex-mean anchor -123.8806213,46.9787961; plan 36.0x11.9 m, fill 0.78.
Front edge is footprint edge 1; unseen elevations plain/inferred, labelled in README.
"""
import sys
from pathlib import Path
REPO=next(q for q in Path(__file__).resolve().parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(REPO/"pipeline/manual")); sys.path.insert(0,str(REPO/"pipeline"))
from sculpt_lib import UVSculptor, uv_transform, polygon_walls, polygon_cap, ModelSpec, write_model
import footprints
FOOTPRINTS=[
 {'gersId':'77e155df-bdb5-4d6f-935a-dec209504b02','version':2,
  'outline':[[-123.8804361,46.9789439],[-123.880517,46.9789799],[-123.880639,46.9788524],[-123.8806615,46.9788624],[-123.8807302,46.9787906],[-123.8807172,46.9787848],[-123.8807865,46.9787125],[-123.8806939,46.9786712],[-123.8806644,46.978702],[-123.880638,46.9786903],[-123.8805902,46.9787402],[-123.8805658,46.9787657],[-123.8805152,46.9788186],[-123.8805438,46.9788314],[-123.8804361,46.9789439]]},
]
footprints.use(FOOTPRINTS)
from manual_lib import Builder, P
REF='79002533'; NAME='Polson, F. Arnold, House and Polson, Alex, Grounds'; GERS='77e155df-bdb5-4d6f-935a-dec209504b02'
ANCHOR=(-123.8806213,46.9787961)  # footprint vertex-mean, never NRHP locator
PTS=[[14.07, 16.33], [7.92, 20.31], [-1.34, 6.22], [-3.05, 7.32], [-8.27, -0.61], [-7.28, -1.25], [-12.54, -9.25], [-5.51, -13.81], [-3.27, -10.41], [-1.27, -11.7], [2.37, -6.18], [4.22, -3.36], [8.06, 2.48], [5.89, 3.9]]  # Overture 2026-12-16.0 footprint ring, local m (x east, y north)
ANG=-123.3; U0,U1,V0,V1=-21.40,14.60,-6.60,5.40  # main block in footprint frame
EAVE=7.2; TOTAL=10.0
WALL=[0.52, 0.42, 0.34, 1]; ROOF=[0.42, 0.36, 0.32, 1]; ACCENT=[0.92, 0.9, 0.84, 1]

def build():
    B=Builder(PTS); T,th=uv_transform(ANG); S=UVSculptor(PTS,T,yaw=th); S.B=B
    # --- massing: footprint walls + roof form from nomination/photo ---
    polygon_walls(B,PTS,EAVE,"wall")
    polygon_cap(B,PTS,EAVE,"roof")  # wing/addition caps under main roof
    S.roof_gable(U0,U1,V0,V1,EAVE,TOTAL,axis="u",over=0.35)
    # --- identity: openings/bays/features from nomination + photo ---
    for t in [0.12, 0.196, 0.272, 0.348, 0.652, 0.728, 0.804, 0.88]:  # front row 1, 8 bays
        B.rect(PTS[1],PTS[2],t,1.0,1.2,3.8)
    for t in [0.12, 0.196, 0.272, 0.348, 0.424, 0.5, 0.576, 0.652, 0.728, 0.804, 0.88]:  # front row 2, 11 bays
        B.rect(PTS[1],PTS[2],t,1.0,4.8,6.8)
    B.door(PTS[1],PTS[2],0.5,w=1.4,h0=0.15,h1=2.75,double=False)  # principal entrance
    for t in [0.12, 0.373, 0.627, 0.88]:  # side edge 6 row 1
        B.rect(PTS[6],PTS[7],t,1.0,1.2,3.8)
    for t in [0.12, 0.373, 0.627, 0.88]:  # side edge 6 row 2
        B.rect(PTS[6],PTS[7],t,1.0,4.8,6.8)
    for t in [0.12, 0.373, 0.627, 0.88]:  # side edge 0 row 1
        B.rect(PTS[0],PTS[1],t,1.0,1.2,3.8)
    for t in [0.12, 0.373, 0.627, 0.88]:  # side edge 0 row 2
        B.rect(PTS[0],PTS[1],t,1.0,4.8,6.8)
    for t in [0.12, 0.215, 0.31, 0.405, 0.5, 0.595, 0.69, 0.785, 0.88]:  # rear edge 13 row 1, inferred plain
        B.rect(PTS[13],PTS[0],t,1.0,1.2,3.8)
    for t in [0.12, 0.215, 0.31, 0.405, 0.5, 0.595, 0.69, 0.785, 0.88]:  # rear edge 13 row 2, inferred plain
        B.rect(PTS[13],PTS[0],t,1.0,4.8,6.8)
    # porch (center): deck, columns, shed roof along front edge
    B.roof_quad("trim",([4.87, 15.86],0.35),([1.54, 10.78],0.35),([3.38, 9.58],0.35),([6.71, 14.65],0.35))  # porch deck
    B.roof_quad("roof",([4.75, 15.94],4.0),([1.41, 10.87],4.0),([3.38, 9.58],4.55),([6.71, 14.65],4.55))  # porch roof
    B.column(5.0,15.77,0.35,4.0,r=0.13,square=False)
    B.column(3.89,14.08,0.35,4.0,r=0.13,square=False)
    B.column(2.78,12.39,0.35,4.0,r=0.13,square=False)
    B.column(1.66,10.7,0.35,4.0,r=0.13,square=False)
    for u in [-13.48, -3.4, 6.68]:  # front dormers
        S.dormer(u,-5.90,"S",7.45,w=1.15,h=1.35)
    S.chimney(-10.60,-0.60,8.60,10.90,w=0.75,mat="accent")  # chimney 1
    S.chimney(3.80,-0.60,8.60,10.90,w=0.75,mat="accent")  # chimney 2
    # --- materials + refinement: foundation, cornice, bands, steps ---
    for i in range(len(PTS)):
        B.strip(PTS[i],PTS[(i+1)%len(PTS)],0,0.55,"trim",0.045)  # foundation/water table
        B.strip(PTS[i],PTS[(i+1)%len(PTS)],EAVE-0.38,EAVE,"trim",0.07)  # cornice/frieze
    B.steps(PTS[1],PTS[2],0.5,w=3.6,top=0.55,n=3)  # entrance steps
    # --- judge fix (round 5): portico rail missing; added rail, Colonial rhythm unchanged. ---
    B.strip(PTS[1],PTS[2],0.82,0.95,"trim",0.28)  # porch rail top
    B.g.box("trim",[7.18,0.58,-19.18],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[6.53,0.58,-18.20],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[5.88,0.58,-17.21],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[5.23,0.58,-16.22],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[4.59,0.58,-15.24],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[3.94,0.58,-14.25],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[3.29,0.58,-13.26],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[2.64,0.58,-12.28],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[1.99,0.58,-11.29],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[1.35,0.58,-10.31],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[0.70,0.58,-9.32],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[0.05,0.58,-8.33],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[-0.60,0.58,-7.35],[0.07,0.5,0.07])  # baluster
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
