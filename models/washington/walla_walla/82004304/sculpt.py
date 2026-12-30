#!/usr/bin/env python3
"""Small-Elliott House (82004304) — individual manual sculpt, Washington walla_walla County.
Evidence (NPS nomination Section 7 read): Frame three-story shiplap house originally crested Mansard roof removed replaced single hip roof shed dormers attic; photo NE/NW elevations broad hip roof, wraparound porch, chimney, regular windows.
Photos: Photos p.1 viewed: NE/NW elevations, hip roof, porch.
Footprint: Overture 2026-12-16.0 GERS 148d41a3-e117-4837-aa08-a8467734f2b6, ring in local metres about
footprint vertex-mean anchor -118.3316336,46.0673389; plan 17.2x8.6 m, fill 0.99.
Front edge is footprint edge 1; unseen elevations plain/inferred, labelled in README.
"""
import sys
from pathlib import Path
REPO=next(q for q in Path(__file__).resolve().parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(REPO/"pipeline/manual")); sys.path.insert(0,str(REPO/"pipeline"))
from sculpt_lib import UVSculptor, uv_transform, polygon_walls, polygon_cap, ModelSpec, write_model
import footprints
FOOTPRINTS=[
 {'gersId':'148d41a3-e117-4837-aa08-a8467734f2b6','version':2,
  'outline':[[-118.3316545,46.0674278],[-118.3317511,46.0673905],[-118.3316424,46.0672552],[-118.3315459,46.0672924],[-118.3315741,46.0673285],[-118.3316545,46.0674278]]},
]
footprints.use(FOOTPRINTS)
from manual_lib import Builder, P
REF='82004304'; NAME='Small-Elliott House'; GERS='148d41a3-e117-4837-aa08-a8467734f2b6'
ANCHOR=(-118.3316336,46.0673389)  # footprint vertex-mean, never NRHP locator
PTS=[[-1.61, 9.83], [-9.08, 5.71], [-0.68, -9.25], [6.77, -5.14], [4.6, -1.15]]  # Overture 2026-12-16.0 footprint ring, local m (x east, y north)
ANG=-60.7; U0,U1,V0,V1=-9.40,7.80,-5.10,3.40  # main block in footprint frame
EAVE=8.8; TOTAL=11.8
WALL=[0.84, 0.78, 0.68, 1]; ROOF=[0.4, 0.37, 0.34, 1]; ACCENT=[0.32, 0.36, 0.34, 1]

def build():
    B=Builder(PTS); T,th=uv_transform(ANG); S=UVSculptor(PTS,T,yaw=th); S.B=B
    # --- massing: footprint walls + roof form from nomination/photo ---
    polygon_walls(B,PTS,EAVE,"wall")
    S.roof_hip(U0,U1,V0,V1,EAVE,TOTAL,2.7,over=0.35)
    # --- identity: openings/bays/features from nomination + photo ---
    for t in [0.12, 0.272, 0.728, 0.88]:  # front row 1, 4 bays
        B.rect(PTS[1],PTS[2],t,1.05,1.2,3.8)
    for t in [0.12, 0.272, 0.424, 0.576, 0.728, 0.88]:  # front row 2, 6 bays
        B.rect(PTS[1],PTS[2],t,1.05,5.0,7.8)
    B.door(PTS[1],PTS[2],0.5,w=1.3,h0=0.15,h1=2.75,double=False)  # principal entrance
    for t in [0.12, 0.5, 0.88]:  # side edge 0 row 1
        B.rect(PTS[0],PTS[1],t,1.05,1.2,3.8)
    for t in [0.12, 0.5, 0.88]:  # side edge 0 row 2
        B.rect(PTS[0],PTS[1],t,1.05,5.0,7.8)
    for t in [0.12, 0.5, 0.88]:  # side edge 2 row 1
        B.rect(PTS[2],PTS[3],t,1.05,1.2,3.8)
    for t in [0.12, 0.5, 0.88]:  # side edge 2 row 2
        B.rect(PTS[2],PTS[3],t,1.05,5.0,7.8)
    for t in [0.12, 0.31, 0.5, 0.69, 0.88]:  # rear edge 4 row 1, inferred plain
        B.rect(PTS[4],PTS[0],t,1.05,1.2,3.8)
    for t in [0.12, 0.31, 0.5, 0.69, 0.88]:  # rear edge 4 row 2, inferred plain
        B.rect(PTS[4],PTS[0],t,1.05,5.0,7.8)
    # porch (full): deck, columns, shed roof along front edge
    B.roof_quad("trim",([-8.66, 4.76],0.35),([-1.27, -8.4],0.35),([0.65, -7.32],0.35),([-6.74, 5.84],0.35))  # porch deck
    B.roof_quad("roof",([-8.79, 4.69],3.9),([-1.4, -8.47],3.9),([0.65, -7.32],4.45),([-6.74, 5.84],4.45))  # porch roof
    B.column(-8.53,4.84,0.35,3.9,r=0.13,square=False)
    B.column(-7.05,2.2,0.35,3.9,r=0.13,square=False)
    B.column(-5.58,-0.43,0.35,3.9,r=0.13,square=False)
    B.column(-4.1,-3.06,0.35,3.9,r=0.13,square=False)
    B.column(-2.62,-5.69,0.35,3.9,r=0.13,square=False)
    B.column(-1.14,-8.33,0.35,3.9,r=0.13,square=False)
    for u in [-5.62, 4.02]:  # front dormers
        S.dormer(u,-4.40,"S",9.05,w=1.15,h=1.35)
    S.chimney(-0.80,-0.85,10.40,12.70,w=0.75,mat="accent")  # chimney 1
    # --- materials + refinement: foundation, cornice, bands, steps ---
    for i in range(len(PTS)):
        B.strip(PTS[i],PTS[(i+1)%len(PTS)],0,0.55,"trim",0.045)  # foundation/water table
        B.strip(PTS[i],PTS[(i+1)%len(PTS)],EAVE-0.38,EAVE,"trim",0.07)  # cornice/frieze
    B.steps(PTS[1],PTS[2],0.5,w=2.4,top=0.55,n=3)  # entrance steps
    # --- judge fix (round 5): porch rail missing; added rail, hip/dormer rhythm unchanged. ---
    B.strip(PTS[1],PTS[2],0.82,0.95,"trim",0.28)  # porch rail top
    B.g.box("trim",[-8.41,0.58,-4.51],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[-7.82,0.58,-3.47],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[-7.23,0.58,-2.42],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[-6.64,0.58,-1.37],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[-6.06,0.58,-0.32],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[-5.47,0.58,0.72],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[-4.88,0.58,1.77],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[-4.29,0.58,2.82],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[-3.70,0.58,3.86],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[-3.12,0.58,4.91],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[-2.53,0.58,5.96],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[-1.94,0.58,7.01],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[-1.35,0.58,8.05],[0.07,0.5,0.07])  # baluster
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
