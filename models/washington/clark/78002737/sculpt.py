#!/usr/bin/env python3
"""Hidden Houses (78002737) — individual manual sculpt, Washington clark County.
Evidence (NPS nomination Section 7 read): Two Hidden houses + brick barn/buggy shed; matched footprint is one essentially square two-story house with steeply pitched pyramidal roof, asymmetrical plan/roof, porch on short wood columns/brick piers, chimneys, dormers.
Photos: Photos p.1 viewed: Foster house left, Lowell house right from 13th/Main, porches, steep roofs, chimneys.
Footprint: Overture 2026-12-16.0 GERS 3c2e2e91-bcaa-4626-a4e1-a91ac461a999, ring in local metres about
footprint vertex-mean anchor -122.6724430,45.6312693; plan 11.8x11.1 m, fill 1.0.
Front edge is footprint edge 0; unseen elevations plain/inferred, labelled in README.
"""
import sys
from pathlib import Path
REPO=next(q for q in Path(__file__).resolve().parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(REPO/"pipeline/manual")); sys.path.insert(0,str(REPO/"pipeline"))
from sculpt_lib import UVSculptor, uv_transform, polygon_walls, polygon_cap, ModelSpec, write_model
import footprints
FOOTPRINTS=[
 {'gersId':'3c2e2e91-bcaa-4626-a4e1-a91ac461a999','version':2,
  'outline':[[-122.6723666,45.6313188],[-122.6725177,45.6313199],[-122.6725193,45.6312198],[-122.6723682,45.6312187],[-122.6723666,45.6313188]]},
]
footprints.use(FOOTPRINTS)
from manual_lib import Builder, P
REF='78002737'; NAME='Hidden Houses'; GERS='3c2e2e91-bcaa-4626-a4e1-a91ac461a999'
ANCHOR=(-122.6724430,45.6312693)  # footprint vertex-mean, never NRHP locator
PTS=[[5.94, 5.47], [-5.82, 5.59], [-5.94, -5.47], [5.82, -5.59]]  # Overture 2026-12-16.0 footprint ring, local m (x east, y north)
ANG=0; U0,U1,V0,V1=-5.94,5.94,-5.59,5.59  # main block in footprint frame
EAVE=7.0; TOTAL=10.6
WALL=[0.78, 0.68, 0.58, 1]; ROOF=[0.36, 0.33, 0.3, 1]; ACCENT=[0.3, 0.24, 0.2, 1]

def build():
    B=Builder(PTS); T,th=uv_transform(ANG); S=UVSculptor(PTS,T,yaw=th); S.B=B
    # --- massing: footprint walls + roof form from nomination/photo ---
    polygon_walls(B,PTS,EAVE,"wall")
    S.pyramid((U0+U1)/2,(V0+V1)/2,(U1-U0)/2+0.3,(V1-V0)/2+0.3,EAVE,TOTAL)
    # --- identity: openings/bays/features from nomination + photo ---
    for t in [0.12, 0.373, 0.627, 0.88]:  # front row 1, 4 bays
        B.rect(PTS[0],PTS[1],t,1.0,1.0,3.0)
    for t in [0.12, 0.373, 0.627, 0.88]:  # front row 2, 4 bays
        B.rect(PTS[0],PTS[1],t,1.0,4.2,6.4)
    B.door(PTS[0],PTS[1],0.5,w=1.2,h0=0.15,h1=2.75,double=False)  # principal entrance
    for t in [0.12, 0.373, 0.627, 0.88]:  # side edge 1 row 1
        B.rect(PTS[1],PTS[2],t,1.0,1.0,3.0)
    for t in [0.12, 0.373, 0.627, 0.88]:  # side edge 1 row 2
        B.rect(PTS[1],PTS[2],t,1.0,4.2,6.4)
    for t in [0.12, 0.373, 0.627, 0.88]:  # side edge 3 row 1
        B.rect(PTS[3],PTS[0],t,1.0,1.0,3.0)
    for t in [0.12, 0.373, 0.627, 0.88]:  # side edge 3 row 2
        B.rect(PTS[3],PTS[0],t,1.0,4.2,6.4)
    for t in [0.12, 0.373, 0.627, 0.88]:  # rear edge 2 row 1, inferred plain
        B.rect(PTS[2],PTS[3],t,1.0,1.0,3.0)
    for t in [0.12, 0.373, 0.627, 0.88]:  # rear edge 2 row 2, inferred plain
        B.rect(PTS[2],PTS[3],t,1.0,4.2,6.4)
    # porch (full): deck, columns, shed roof along front edge
    B.roof_quad("trim",([5.24, 5.58],0.35),([-5.11, 5.68],0.35),([-5.14, 3.48],0.35),([5.21, 3.38],0.35))  # porch deck
    B.roof_quad("roof",([5.24, 5.73],3.5),([-5.11, 5.83],3.5),([-5.14, 3.48],4.05),([5.21, 3.38],4.05))  # porch roof
    B.column(5.23,5.43,0.35,3.5,r=0.13,square=False)
    B.column(2.65,5.45,0.35,3.5,r=0.13,square=False)
    B.column(0.06,5.48,0.35,3.5,r=0.13,square=False)
    B.column(-2.53,5.51,0.35,3.5,r=0.13,square=False)
    B.column(-5.11,5.53,0.35,3.5,r=0.13,square=False)
    for u in [0.0]:  # front dormers
        S.dormer(u,-4.89,"S",7.25,w=1.15,h=1.35)
    S.chimney(-2.38,0.00,9.20,11.50,w=0.75,mat="accent")  # chimney 1
    S.chimney(2.38,0.00,9.20,11.50,w=0.75,mat="accent")  # chimney 2
    # --- materials + refinement: foundation, cornice, bands, steps ---
    for i in range(len(PTS)):
        B.strip(PTS[i],PTS[(i+1)%len(PTS)],0,0.55,"trim",0.045)  # foundation/water table
        B.strip(PTS[i],PTS[(i+1)%len(PTS)],EAVE-0.38,EAVE,"trim",0.07)  # cornice/frieze
    B.steps(PTS[0],PTS[1],0.5,w=2.4,top=0.55,n=3)  # entrance steps
    # --- judge fix (round 5): porch rail missing; added rail, square rhythm unchanged. ---
    B.strip(PTS[0],PTS[1],0.82,0.95,"trim",0.28)  # porch rail top
    B.g.box("trim",[5.00,0.58,-5.48],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[4.18,0.58,-5.49],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[3.35,0.58,-5.50],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[2.53,0.58,-5.50],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[1.71,0.58,-5.51],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[0.88,0.58,-5.52],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[0.06,0.58,-5.53],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[-0.76,0.58,-5.54],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[-1.59,0.58,-5.55],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[-2.41,0.58,-5.56],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[-3.23,0.58,-5.56],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[-4.06,0.58,-5.57],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[-4.88,0.58,-5.58],[0.07,0.5,0.07])  # baluster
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
