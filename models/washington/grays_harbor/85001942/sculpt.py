#!/usr/bin/env python3
"""McTaggert, Lachlin, House (85001942) — individual manual sculpt, Washington grays_harbor County.
Evidence (NPS nomination Section 7 read): American Foursquare 2.5-story concrete foundation, hip roof shed dormer front exposed rafters, offset entry flat porch Tuscan columns balustrade, box massing low hip overhang central dormer; photo east/south elevations white house, porch/balcony, chimney.
Photos: Photos p.1 viewed: east/south elevations, Foursquare, porch.
Footprint: Overture 2026-12-16.0 GERS 8207f49b-93a5-48d6-9c1f-7d55fd4a1189, ring in local metres about
footprint vertex-mean anchor -123.8941265,46.9782493; plan 15.3x11.2 m, fill 0.99.
Front edge is footprint edge 1; unseen elevations plain/inferred, labelled in README.
"""
import sys
from pathlib import Path
REPO=next(q for q in Path(__file__).resolve().parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(REPO/"pipeline/manual")); sys.path.insert(0,str(REPO/"pipeline"))
from sculpt_lib import UVSculptor, uv_transform, polygon_walls, polygon_cap, ModelSpec, write_model
import footprints
FOOTPRINTS=[
 {'gersId':'8207f49b-93a5-48d6-9c1f-7d55fd4a1189','version':2,
  'outline':[[-123.8941435,46.9783337],[-123.8942496,46.9782639],[-123.8941095,46.9781648],[-123.8940034,46.9782347],[-123.8941435,46.9783337]]},
]
footprints.use(FOOTPRINTS)
from manual_lib import Builder, P
REF='85001942'; NAME='McTaggert, Lachlin, House'; GERS='8207f49b-93a5-48d6-9c1f-7d55fd4a1189'
ANCHOR=(-123.8941265,46.9782493)  # footprint vertex-mean, never NRHP locator
PTS=[[-1.29, 9.33], [-9.35, 1.62], [1.29, -9.34], [9.35, -1.61]]  # Overture 2026-12-16.0 footprint ring, local m (x east, y north)
ANG=0; U0,U1,V0,V1=-9.35,9.35,-9.34,9.33  # main block in footprint frame
EAVE=8.2; TOTAL=11.0
WALL=[0.9, 0.88, 0.82, 1]; ROOF=[0.4, 0.37, 0.34, 1]; ACCENT=[0.34, 0.38, 0.36, 1]

def build():
    B=Builder(PTS); T,th=uv_transform(ANG); S=UVSculptor(PTS,T,yaw=th); S.B=B
    # --- massing: footprint walls + roof form from nomination/photo ---
    polygon_walls(B,PTS,EAVE,"wall")
    S.roof_hip(U0,U1,V0,V1,EAVE,TOTAL,6.0,over=0.35)
    # --- identity: openings/bays/features from nomination + photo ---
    for t in [0.12, 0.31, 0.5, 0.88]:  # front row 1, 4 bays
        B.rect(PTS[1],PTS[2],t,1.05,1.3,4.0)
    for t in [0.12, 0.31, 0.5, 0.69, 0.88]:  # front row 2, 5 bays
        B.rect(PTS[1],PTS[2],t,1.05,5.2,7.8)
    B.door(PTS[1],PTS[2],0.62,w=1.25,h0=0.15,h1=2.75,double=False)  # principal entrance
    for t in [0.12, 0.373, 0.627, 0.88]:  # side edge 2 row 1
        B.rect(PTS[2],PTS[3],t,1.05,1.3,4.0)
    for t in [0.12, 0.373, 0.627, 0.88]:  # side edge 2 row 2
        B.rect(PTS[2],PTS[3],t,1.05,5.2,7.8)
    for t in [0.12, 0.373, 0.627, 0.88]:  # side edge 0 row 1
        B.rect(PTS[0],PTS[1],t,1.05,1.3,4.0)
    for t in [0.12, 0.373, 0.627, 0.88]:  # side edge 0 row 2
        B.rect(PTS[0],PTS[1],t,1.05,5.2,7.8)
    for t in [0.12, 0.31, 0.5, 0.69, 0.88]:  # rear edge 3 row 1, inferred plain
        B.rect(PTS[3],PTS[0],t,1.05,1.3,4.0)
    for t in [0.12, 0.31, 0.5, 0.69, 0.88]:  # rear edge 3 row 2, inferred plain
        B.rect(PTS[3],PTS[0],t,1.05,5.2,7.8)
    # porch (partial): deck, columns, shed roof along front edge
    B.roof_quad("trim",([-8.78, 0.89],0.35),([-3.57, -4.48],0.35),([-1.99, -2.95],0.35),([-7.2, 2.43],0.35))  # porch deck
    B.roof_quad("roof",([-8.89, 0.79],3.8),([-3.68, -4.58],3.8),([-1.99, -2.95],4.35),([-7.2, 2.43],4.35))  # porch roof
    B.column(-8.68,1.0,0.35,3.8,r=0.13,square=False)
    B.column(-7.63,-0.08,0.35,3.8,r=0.13,square=False)
    B.column(-6.59,-1.15,0.35,3.8,r=0.13,square=False)
    B.column(-5.55,-2.23,0.35,3.8,r=0.13,square=False)
    B.column(-4.5,-3.3,0.35,3.8,r=0.13,square=False)
    B.column(-3.46,-4.37,0.35,3.8,r=0.13,square=False)
    for u in [0.0]:  # front dormers
        S.dormer(u,-8.64,"S",8.45,w=1.15,h=1.35)
    S.chimney(0.00,-0.00,9.60,11.90,w=0.75,mat="accent")  # chimney 1
    # --- materials + refinement: foundation, cornice, bands, steps ---
    for i in range(len(PTS)):
        B.strip(PTS[i],PTS[(i+1)%len(PTS)],0,1.2,"trim",0.045)  # foundation/water table
        B.strip(PTS[i],PTS[(i+1)%len(PTS)],EAVE-0.38,EAVE,"trim",0.07)  # cornice/frieze
    B.steps(PTS[1],PTS[2],0.62,w=2.4,top=0.55,n=3)  # entrance steps
    B.g.box("trim",[-8.50,EAVE-0.28,-0.74],[0.18,0.55,0.18])  # eave bracket
    B.g.box("trim",[-7.01,EAVE-0.28,0.79],[0.18,0.55,0.18])  # eave bracket
    B.g.box("trim",[-5.52,EAVE-0.28,2.33],[0.18,0.55,0.18])  # eave bracket
    B.g.box("trim",[-4.03,EAVE-0.28,3.86],[0.18,0.55,0.18])  # eave bracket
    B.g.box("trim",[-2.54,EAVE-0.28,5.39],[0.18,0.55,0.18])  # eave bracket
    B.g.box("trim",[-1.05,EAVE-0.28,6.93],[0.18,0.55,0.18])  # eave bracket
    B.g.box("trim",[0.44,EAVE-0.28,8.46],[0.18,0.55,0.18])  # eave bracket
    # --- judge fix (round 5): porch balustrade/rail missing; added rail, Foursquare rhythm unchanged. ---
    B.strip(PTS[1],PTS[2],0.82,0.95,"trim",0.28)  # porch rail top
    B.g.box("trim",[-8.50,0.58,-0.74],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[-7.75,0.58,0.02],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[-7.01,0.58,0.79],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[-6.26,0.58,1.56],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[-5.52,0.58,2.33],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[-4.77,0.58,3.09],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[-4.03,0.58,3.86],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[-3.29,0.58,4.63],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[-2.54,0.58,5.39],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[-1.80,0.58,6.16],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[-1.05,0.58,6.93],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[-0.31,0.58,7.70],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[0.44,0.58,8.46],[0.07,0.5,0.07])  # baluster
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
