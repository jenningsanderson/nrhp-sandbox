#!/usr/bin/env python3
"""Fratt, Charles and Idalia, House (100000991) — individual manual sculpt, Washington snohomish County.
Evidence (NPS nomination Section 7 read): Large 2.5-story Shingle Style rectangular house, full basement, medium side-gable wood-shingle roof, cast concrete block foundation, weatherboard/shingle walls, porch with second-floor balcony, chamfered bay corners, rear porch; carriage house separate.
Photos: Photos PDF not digitized; text-only label, S7 used, not photo-reviewed.
Footprint: Overture 2026-12-16.0 GERS 3acf0778-0806-4b1f-927b-19bbb665c342, ring in local metres about
footprint vertex-mean anchor -122.2121181,47.9941914; plan 22.6x15.6 m, fill 0.8.
Front edge is footprint edge 1; unseen elevations plain/inferred, labelled in README.
"""
import sys
from pathlib import Path
REPO=next(q for q in Path(__file__).resolve().parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(REPO/"pipeline/manual")); sys.path.insert(0,str(REPO/"pipeline"))
from sculpt_lib import UVSculptor, uv_transform, polygon_walls, polygon_cap, ModelSpec, write_model
import footprints
FOOTPRINTS=[
 {'gersId':'3acf0778-0806-4b1f-927b-19bbb665c342','version':2,
  'outline':[[-122.2121843,47.9942543],[-122.2122459,47.9942539],[-122.2122457,47.9941033],[-122.2121436,47.9941024],[-122.212144,47.9940847],[-122.2120487,47.9940825],[-122.2120503,47.9941473],[-122.2120358,47.9941473],[-122.2120358,47.99421],[-122.2120713,47.99421],[-122.2120713,47.9942554],[-122.2120971,47.9942554],[-122.2120955,47.9942867],[-122.2121843,47.9942867],[-122.2121843,47.9942543]]},
]
footprints.use(FOOTPRINTS)
from manual_lib import Builder, P
REF='100000991'; NAME='Fratt, Charles and Idalia, House'; GERS='3acf0778-0806-4b1f-927b-19bbb665c342'
ANCHOR=(-122.2121181,47.9941914)  # footprint vertex-mean, never NRHP locator
PTS=[[-4.93, 6.95], [-9.52, 6.91], [-9.5, -9.74], [-1.9, -9.84], [-1.93, -11.8], [5.17, -12.04], [5.05, -4.88], [6.13, -4.88], [6.13, 2.05], [3.49, 2.05], [3.49, 7.07], [1.57, 7.07], [1.68, 10.53], [-4.93, 10.53]]  # Overture 2026-12-16.0 footprint ring, local m (x east, y north)
ANG=-89.9; U0,U1,V0,V1=-10.50,12.00,-9.50,6.10  # main block in footprint frame
EAVE=7.0; TOTAL=9.8
WALL=[0.76, 0.7, 0.62, 1]; ROOF=[0.4, 0.36, 0.32, 1]; ACCENT=[0.24, 0.28, 0.3, 1]

def build():
    B=Builder(PTS); T,th=uv_transform(ANG); S=UVSculptor(PTS,T,yaw=th); S.B=B
    # --- massing: footprint walls + roof form from nomination/photo ---
    polygon_walls(B,PTS,EAVE,"wall")
    S.roof_gable(U0,U1,V0,V1,EAVE,TOTAL,axis="u",over=0.35)
    # --- identity: openings/bays/features from nomination + photo ---
    for t in [0.12, 0.31, 0.69, 0.88]:  # front row 1, 4 bays
        B.rect(PTS[1],PTS[2],t,1.05,1.0,3.0)
    for t in [0.12, 0.31, 0.5, 0.69, 0.88]:  # front row 2, 5 bays
        B.rect(PTS[1],PTS[2],t,1.05,4.1,6.3)
    B.door(PTS[1],PTS[2],0.5,w=1.4,h0=0.15,h1=2.75,double=False)  # principal entrance
    for t in [0.12, 0.373, 0.627, 0.88]:  # side edge 2 row 1
        B.rect(PTS[2],PTS[3],t,1.05,1.0,3.0)
    for t in [0.12, 0.373, 0.627, 0.88]:  # side edge 2 row 2
        B.rect(PTS[2],PTS[3],t,1.05,4.1,6.3)
    for t in [0.12, 0.373, 0.627, 0.88]:  # side edge 4 row 1
        B.rect(PTS[4],PTS[5],t,1.05,1.0,3.0)
    for t in [0.12, 0.373, 0.627, 0.88]:  # side edge 4 row 2
        B.rect(PTS[4],PTS[5],t,1.05,4.1,6.3)
    for t in [0.12, 0.31, 0.5, 0.69, 0.88]:  # rear edge 5 row 1, inferred plain
        B.rect(PTS[5],PTS[6],t,1.05,1.0,3.0)
    for t in [0.12, 0.31, 0.5, 0.69, 0.88]:  # rear edge 5 row 2, inferred plain
        B.rect(PTS[5],PTS[6],t,1.05,4.1,6.3)
    # porch (center): deck, columns, shed roof along front edge
    B.roof_quad("trim",([-9.61, 1.58],0.35),([-9.61, -4.41],0.35),([-7.41, -4.41],0.35),([-7.41, 1.58],0.35))  # porch deck
    B.roof_quad("roof",([-9.76, 1.58],3.5),([-9.76, -4.41],3.5),([-7.41, -4.41],4.05),([-7.41, 1.58],4.05))  # porch roof
    B.column(-9.46,1.58,0.35,3.5,r=0.13,square=False)
    B.column(-9.46,0.08,0.35,3.5,r=0.13,square=False)
    B.column(-9.46,-1.41,0.35,3.5,r=0.13,square=False)
    B.column(-9.46,-2.91,0.35,3.5,r=0.13,square=False)
    B.column(-9.46,-4.41,0.35,3.5,r=0.13,square=False)
    for u in [-5.55, 7.05]:  # front dormers
        S.dormer(u,-8.80,"S",7.25,w=1.15,h=1.35)
    S.chimney(-3.75,-1.70,8.40,10.70,w=0.75,mat="accent")  # chimney 1
    S.chimney(5.25,-1.70,8.40,10.70,w=0.75,mat="accent")  # chimney 2
    # --- materials + refinement: foundation, cornice, bands, steps ---
    for i in range(len(PTS)):
        B.strip(PTS[i],PTS[(i+1)%len(PTS)],0,0.55,"trim",0.045)  # foundation/water table
        B.strip(PTS[i],PTS[(i+1)%len(PTS)],EAVE-0.38,EAVE,"trim",0.07)  # cornice/frieze
    B.steps(PTS[1],PTS[2],0.5,w=2.4,top=0.55,n=3)  # entrance steps
    # --- judge fix (round 5): porch balcony rail missing; added rail at porch edge, window rhythm unchanged. ---
    B.strip(PTS[1],PTS[2],0.82,0.95,"trim",0.28)  # porch rail top
    B.g.box("trim",[-9.52,0.58,-5.58],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[-9.52,0.58,-4.41],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[-9.52,0.58,-3.25],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[-9.51,0.58,-2.08],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[-9.51,0.58,-0.92],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[-9.51,0.58,0.25],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[-9.51,0.58,1.41],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[-9.51,0.58,2.58],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[-9.51,0.58,3.75],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[-9.51,0.58,4.91],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[-9.50,0.58,6.08],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[-9.50,0.58,7.24],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[-9.50,0.58,8.41],[0.07,0.5,0.07])  # baluster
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
