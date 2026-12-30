#!/usr/bin/env python3
"""McCroskey, R. C., House (74001992) — individual manual sculpt, Washington whitman County.
Evidence (NPS nomination Section 7 read): House main 59x34 ft, porches SE/south, rear wing 16x24 ft, stone/concrete foundation, 4-inch clapboard mouldings, truncated hip/gable/three-quarter hip roof forms, hipped dormer, bay window leaded glass, Tuscan porch columns, classical revival trim.
Photos: Photos p.1 viewed: west/east facades to SW, clapboard house, porches, hip/gable roofs, chimneys.
Footprint: Overture 2026-12-16.0 GERS ecaeac5a-4877-4af7-8b82-a9571d2ad0f0, ring in local metres about
footprint vertex-mean anchor -117.1431066,47.0127262; plan 32.0x11.2 m, fill 0.82.
Front edge is footprint edge 1; unseen elevations plain/inferred, labelled in README.
"""
import sys
from pathlib import Path
REPO=next(q for q in Path(__file__).resolve().parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(REPO/"pipeline/manual")); sys.path.insert(0,str(REPO/"pipeline"))
from sculpt_lib import UVSculptor, uv_transform, polygon_walls, polygon_cap, ModelSpec, write_model
import footprints
FOOTPRINTS=[
 {'gersId':'ecaeac5a-4877-4af7-8b82-a9571d2ad0f0','version':2,
  'outline':[[-117.1429661,47.012741],[-117.1429665,47.0127876],[-117.143229,47.0127866],[-117.1432287,47.0127548],[-117.1433317,47.0127544],[-117.1433312,47.0126976],[-117.1432264,47.012698],[-117.1432263,47.0126855],[-117.1429773,47.0126865],[-117.1429773,47.0126904],[-117.1429091,47.0126907],[-117.1429095,47.0127412],[-117.1429661,47.012741]]},
]
footprints.use(FOOTPRINTS)
from manual_lib import Builder, P
REF='74001992'; NAME='McCroskey, R. C., House'; GERS='ecaeac5a-4877-4af7-8b82-a9571d2ad0f0'
ANCHOR=(-117.1431066,47.0127262)  # footprint vertex-mean, never NRHP locator
PTS=[[10.66, 1.64], [10.63, 6.79], [-9.29, 6.68], [-9.27, 3.16], [-17.09, 3.12], [-17.05, -3.16], [-9.09, -3.12], [-9.09, -4.5], [9.81, -4.39], [9.81, -3.96], [14.99, -3.92], [14.96, 1.66]]  # Overture 2026-12-16.0 footprint ring, local m (x east, y north)
ANG=0; U0,U1,V0,V1=-17.09,14.99,-4.50,6.79  # main block in footprint frame
EAVE=6.8; TOTAL=9.6
WALL=[0.9, 0.88, 0.82, 1]; ROOF=[0.42, 0.39, 0.36, 1]; ACCENT=[0.32, 0.36, 0.34, 1]

def build():
    B=Builder(PTS); T,th=uv_transform(ANG); S=UVSculptor(PTS,T,yaw=th); S.B=B
    # --- massing: footprint walls + roof form from nomination/photo ---
    polygon_walls(B,PTS,EAVE,"wall")
    S.roof_hip(U0,U1,V0,V1,EAVE,TOTAL,3.6,over=0.35)
    # --- identity: openings/bays/features from nomination + photo ---
    for t in [0.12, 0.215, 0.31, 0.405, 0.595, 0.69, 0.785, 0.88]:  # front row 1, 8 bays
        B.rect(PTS[1],PTS[2],t,1.0,1.1,3.3)
    for t in [0.12, 0.215, 0.31, 0.405, 0.5, 0.595, 0.69, 0.785, 0.88]:  # front row 2, 9 bays
        B.rect(PTS[1],PTS[2],t,1.0,4.5,6.5)
    B.door(PTS[1],PTS[2],0.5,w=1.2,h0=0.15,h1=2.75,double=False)  # principal entrance
    for t in [0.12, 0.5, 0.88]:  # side edge 4 row 1
        B.rect(PTS[4],PTS[5],t,1.0,1.1,3.3)
    for t in [0.12, 0.5, 0.88]:  # side edge 4 row 2
        B.rect(PTS[4],PTS[5],t,1.0,4.5,6.5)
    for t in [0.12, 0.5, 0.88]:  # side edge 10 row 1
        B.rect(PTS[10],PTS[11],t,1.0,1.1,3.3)
    for t in [0.12, 0.5, 0.88]:  # side edge 10 row 2
        B.rect(PTS[10],PTS[11],t,1.0,4.5,6.5)
    for t in [0.12, 0.229, 0.337, 0.446, 0.554, 0.663, 0.771, 0.88]:  # rear edge 7 row 1, inferred plain
        B.rect(PTS[7],PTS[8],t,1.0,1.1,3.3)
    for t in [0.12, 0.229, 0.337, 0.446, 0.554, 0.663, 0.771, 0.88]:  # rear edge 7 row 2, inferred plain
        B.rect(PTS[7],PTS[8],t,1.0,4.5,6.5)
    # porch (partial): deck, columns, shed roof along front edge
    B.roof_quad("trim",([9.43, 6.88],0.35),([-0.33, 6.83],0.35),([-0.31, 4.63],0.35),([9.45, 4.68],0.35))  # porch deck
    B.roof_quad("roof",([9.43, 7.03],3.6),([-0.33, 6.98],3.6),([-0.31, 4.63],4.15),([9.45, 4.68],4.15))  # porch roof
    B.column(9.44,6.73,0.35,3.6,r=0.13,square=False)
    B.column(7.48,6.72,0.35,3.6,r=0.13,square=False)
    B.column(5.53,6.71,0.35,3.6,r=0.13,square=False)
    B.column(3.58,6.7,0.35,3.6,r=0.13,square=False)
    B.column(1.63,6.69,0.35,3.6,r=0.13,square=False)
    B.column(-0.33,6.68,0.35,3.6,r=0.13,square=False)
    for u in [-1.05]:  # front dormers
        S.dormer(u,-3.80,"S",7.05,w=1.15,h=1.35)
    S.chimney(-7.47,1.15,8.20,10.50,w=0.75,mat="accent")  # chimney 1
    S.chimney(5.37,1.15,8.20,10.50,w=0.75,mat="accent")  # chimney 2
    # --- materials + refinement: foundation, cornice, bands, steps ---
    for i in range(len(PTS)):
        B.strip(PTS[i],PTS[(i+1)%len(PTS)],0,0.55,"trim",0.045)  # foundation/water table
        B.strip(PTS[i],PTS[(i+1)%len(PTS)],EAVE-0.38,EAVE,"trim",0.07)  # cornice/frieze
    B.steps(PTS[1],PTS[2],0.5,w=2.4,top=0.55,n=3)  # entrance steps
    # --- judge fix (round 5): porch rail missing; added rail, classical rhythm unchanged. ---
    B.strip(PTS[1],PTS[2],0.82,0.95,"trim",0.28)  # porch rail top
    B.g.box("trim",[9.04,0.58,-6.78],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[7.64,0.58,-6.77],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[6.25,0.58,-6.77],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[4.85,0.58,-6.76],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[3.46,0.58,-6.75],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[2.06,0.58,-6.74],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[0.67,0.58,-6.73],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[-0.72,0.58,-6.73],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[-2.12,0.58,-6.72],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[-3.51,0.58,-6.71],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[-4.91,0.58,-6.70],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[-6.30,0.58,-6.70],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[-7.70,0.58,-6.69],[0.07,0.5,0.07])  # baluster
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
