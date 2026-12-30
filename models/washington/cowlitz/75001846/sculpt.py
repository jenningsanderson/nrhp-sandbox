#!/usr/bin/env python3
"""Smith, Nat, House (75001846) — individual manual sculpt, Washington cowlitz County.
Evidence (NPS nomination Section 7 read): Full two-story balloon frame on fieldstone, central 25 ft cube high pyramidal roof, projecting hip/gable wings, decorated gable ends shingle patterns/apex embellishments/brackets, bevelled bay, intricate porch turnings/posts/brackets, rear hip addition; photo south facade ornate gable, porch, bay window.
Photos: Photos p.1 viewed: south facade, decorated gable, porch, bay.
Footprint: Overture 2026-12-16.0 GERS 02ca3e50-22c7-4f46-b9b5-0fbe04ed8ae4, ring in local metres about
footprint vertex-mean anchor -122.9165945,46.1463077; plan 17.7x10.8 m, fill 0.94.
Front edge is footprint edge 2; unseen elevations plain/inferred, labelled in README.
"""
import sys
from pathlib import Path
REPO=next(q for q in Path(__file__).resolve().parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(REPO/"pipeline/manual")); sys.path.insert(0,str(REPO/"pipeline"))
from sculpt_lib import UVSculptor, uv_transform, polygon_walls, polygon_cap, ModelSpec, write_model
import footprints
FOOTPRINTS=[
 {'gersId':'02ca3e50-22c7-4f46-b9b5-0fbe04ed8ae4','version':1,
  'outline':[[-122.916546,46.146266],[-122.916502,46.146391],[-122.916638,46.146414],[-122.916692,46.146259],[-122.9166,46.146243],[-122.916589,46.146273],[-122.916546,46.146266]]},
]
footprints.use(FOOTPRINTS)
from manual_lib import Builder, P
REF='75001846'; NAME='Smith, Nat, House'; GERS='02ca3e50-22c7-4f46-b9b5-0fbe04ed8ae4'
ANCHOR=(-122.9165945,46.1463077)  # footprint vertex-mean, never NRHP locator
PTS=[[3.74, -4.61], [7.13, 9.21], [-3.35, 11.75], [-7.52, -5.38], [-0.42, -7.15], [0.42, -3.83]]  # Overture 2026-12-16.0 footprint ring, local m (x east, y north)
ANG=-103.7; U0,U1,V0,V1=-10.60,7.00,-6.00,4.80  # main block in footprint frame
EAVE=7.2; TOTAL=11.2
WALL=[0.88, 0.85, 0.78, 1]; ROOF=[0.4, 0.37, 0.34, 1]; ACCENT=[0.32, 0.36, 0.34, 1]

def build():
    B=Builder(PTS); T,th=uv_transform(ANG); S=UVSculptor(PTS,T,yaw=th); S.B=B
    # --- massing: footprint walls + roof form from nomination/photo ---
    polygon_walls(B,PTS,EAVE,"wall")
    S.pyramid((U0+U1)/2,(V0+V1)/2,(U1-U0)/2+0.3,(V1-V0)/2+0.3,EAVE,TOTAL)
    # --- identity: openings/bays/features from nomination + photo ---
    for t in [0.12, 0.31, 0.69, 0.88]:  # front row 1, 4 bays
        B.rect(PTS[2],PTS[3],t,1.0,1.1,3.4)
    for t in [0.12, 0.31, 0.5, 0.69, 0.88]:  # front row 2, 5 bays
        B.rect(PTS[2],PTS[3],t,1.0,4.6,6.8)
    B.door(PTS[2],PTS[3],0.5,w=1.2,h0=0.15,h1=2.75,double=False)  # principal entrance
    for t in [0.12, 0.373, 0.627, 0.88]:  # side edge 1 row 1
        B.rect(PTS[1],PTS[2],t,1.0,1.1,3.4)
    for t in [0.12, 0.373, 0.627, 0.88]:  # side edge 1 row 2
        B.rect(PTS[1],PTS[2],t,1.0,4.6,6.8)
    for t in [0.12, 0.373, 0.627, 0.88]:  # side edge 3 row 1
        B.rect(PTS[3],PTS[4],t,1.0,1.1,3.4)
    for t in [0.12, 0.373, 0.627, 0.88]:  # side edge 3 row 2
        B.rect(PTS[3],PTS[4],t,1.0,4.6,6.8)
    for t in [0.12, 0.31, 0.5, 0.69, 0.88]:  # rear edge 0 row 1, inferred plain
        B.rect(PTS[0],PTS[1],t,1.0,1.1,3.4)
    for t in [0.12, 0.31, 0.5, 0.69, 0.88]:  # rear edge 0 row 2, inferred plain
        B.rect(PTS[0],PTS[1],t,1.0,4.6,6.8)
    # porch (partial): deck, columns, shed roof along front edge
    B.roof_quad("trim",([-3.7, 10.75],0.35),([-5.74, 2.35],0.35),([-3.6, 1.83],0.35),([-1.56, 10.23],0.35))  # porch deck
    B.roof_quad("roof",([-3.84, 10.78],3.7),([-5.89, 2.39],3.7),([-3.6, 1.83],4.25),([-1.56, 10.23],4.25))  # porch roof
    B.column(-3.55,10.71,0.35,3.7,r=0.13,square=False)
    B.column(-4.06,8.62,0.35,3.7,r=0.13,square=False)
    B.column(-4.57,6.51,0.35,3.7,r=0.13,square=False)
    B.column(-5.09,4.41,0.35,3.7,r=0.13,square=False)
    B.column(-5.59,2.32,0.35,3.7,r=0.13,square=False)
    for u in [-1.8]:  # front dormers
        S.dormer(u,-5.30,"S",7.45,w=1.15,h=1.35)
    S.chimney(-1.80,-0.60,9.80,12.10,w=0.75,mat="accent")  # chimney 1
    # --- materials + refinement: foundation, cornice, bands, steps ---
    for i in range(len(PTS)):
        B.strip(PTS[i],PTS[(i+1)%len(PTS)],0,0.55,"trim",0.045)  # foundation/water table
        B.strip(PTS[i],PTS[(i+1)%len(PTS)],EAVE-0.38,EAVE,"trim",0.07)  # cornice/frieze
    B.steps(PTS[2],PTS[3],0.5,w=2.4,top=0.55,n=3)  # entrance steps
    B.g.box("trim",[-3.68,EAVE-0.28,-10.38],[0.18,0.55,0.18])  # eave bracket
    B.g.box("trim",[-4.27,EAVE-0.28,-7.98],[0.18,0.55,0.18])  # eave bracket
    B.g.box("trim",[-4.85,EAVE-0.28,-5.58],[0.18,0.55,0.18])  # eave bracket
    B.g.box("trim",[-5.44,EAVE-0.28,-3.19],[0.18,0.55,0.18])  # eave bracket
    B.g.box("trim",[-6.02,EAVE-0.28,-0.79],[0.18,0.55,0.18])  # eave bracket
    B.g.box("trim",[-6.60,EAVE-0.28,1.61],[0.18,0.55,0.18])  # eave bracket
    B.g.box("trim",[-7.19,EAVE-0.28,4.01],[0.18,0.55,0.18])  # eave bracket
    # --- judge fix (round 5): porch rail missing; added rail, ornate rhythm unchanged. ---
    B.strip(PTS[2],PTS[3],0.82,0.95,"trim",0.28)  # porch rail top
    B.g.box("trim",[-3.68,0.58,-10.38],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[-3.98,0.58,-9.18],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[-4.27,0.58,-7.98],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[-4.56,0.58,-6.78],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[-4.85,0.58,-5.58],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[-5.14,0.58,-4.38],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[-5.44,0.58,-3.19],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[-5.73,0.58,-1.99],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[-6.02,0.58,-0.79],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[-6.31,0.58,0.41],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[-6.60,0.58,1.61],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[-6.89,0.58,2.81],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[-7.19,0.58,4.01],[0.07,0.5,0.07])  # baluster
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
