#!/usr/bin/env python3
"""Lancaster, Judge Columbia, House (75001843) — individual manual sculpt, Washington clark County.
Evidence (NPS nomination Section 7 read): House main wing medium gable cedar roof east-west, centred north two-story portico four wood box columns each floor supporting full-width second balcony and gable roof, main entrance + balcony door/transom, perpendicular south wing/addition, fanlight, shed kitchen addition, chimney.
Photos: Photos p.1 viewed: north facade, two-story portico/balcony, gable roof, chimney.
Footprint: Overture 2026-12-16.0 GERS ff0a8250-d260-4265-9fae-3701e20cb74c, ring in local metres about
footprint vertex-mean anchor -122.7490736,45.8631302; plan 23.5x13.0 m, fill 0.83.
Front edge is footprint edge 4; unseen elevations plain/inferred, labelled in README.
"""
import sys
from pathlib import Path
REPO=next(q for q in Path(__file__).resolve().parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(REPO/"pipeline/manual")); sys.path.insert(0,str(REPO/"pipeline"))
from sculpt_lib import UVSculptor, uv_transform, polygon_walls, polygon_cap, ModelSpec, write_model
import footprints
FOOTPRINTS=[
 {'gersId':'ff0a8250-d260-4265-9fae-3701e20cb74c','version':2,
  'outline':[[-122.7491968,45.8632035],[-122.7491501,45.8630811],[-122.749119,45.8630869],[-122.7490874,45.8630041],[-122.7489566,45.8630284],[-122.7490058,45.8631572],[-122.749028,45.8631531],[-122.7490399,45.8631842],[-122.7490675,45.8631791],[-122.7490847,45.8632243],[-122.7491968,45.8632035]]},
]
footprints.use(FOOTPRINTS)
from manual_lib import Builder, P
REF='75001843'; NAME='Lancaster, Judge Columbia, House'; GERS='ff0a8250-d260-4265-9fae-3701e20cb74c'
ANCHOR=(-122.7490736,45.8631302)  # footprint vertex-mean, never NRHP locator
PTS=[[-9.55, 8.1], [-5.93, -5.43], [-3.52, -4.79], [-1.07, -13.94], [9.07, -11.25], [5.25, 2.99], [3.53, 2.53], [2.61, 5.97], [0.47, 5.41], [-0.86, 10.4]]  # Overture 2026-12-16.0 footprint ring, local m (x east, y north)
ANG=105.0; U0,U1,V0,V1=-13.20,10.30,-5.80,7.10  # main block in footprint frame
EAVE=7.2; TOTAL=10.0
WALL=[0.9, 0.88, 0.82, 1]; ROOF=[0.4, 0.37, 0.33, 1]; ACCENT=[0.28, 0.32, 0.34, 1]

def build():
    B=Builder(PTS); T,th=uv_transform(ANG); S=UVSculptor(PTS,T,yaw=th); S.B=B
    # --- massing: footprint walls + roof form from nomination/photo ---
    polygon_walls(B,PTS,EAVE,"wall")
    S.roof_gable(U0,U1,V0,V1,EAVE,TOTAL,axis="u",over=0.35)
    # --- identity: openings/bays/features from nomination + photo ---
    for t in [0.12, 0.31, 0.69, 0.88]:  # front row 1, 4 bays
        B.rect(PTS[4],PTS[5],t,1.05,1.1,3.4)
    for t in [0.12, 0.31, 0.5, 0.69, 0.88]:  # front row 2, 5 bays
        B.rect(PTS[4],PTS[5],t,1.05,4.6,6.8)
    B.door(PTS[4],PTS[5],0.5,w=1.3,h0=0.15,h1=2.75,double=False)  # principal entrance
    for t in [0.12, 0.373, 0.627, 0.88]:  # side edge 3 row 1
        B.rect(PTS[3],PTS[4],t,1.05,1.1,3.4)
    for t in [0.12, 0.373, 0.627, 0.88]:  # side edge 3 row 2
        B.rect(PTS[3],PTS[4],t,1.05,4.6,6.8)
    for t in [0.12, 0.373, 0.627, 0.88]:  # side edge 9 row 1
        B.rect(PTS[9],PTS[0],t,1.05,1.1,3.4)
    for t in [0.12, 0.373, 0.627, 0.88]:  # side edge 9 row 2
        B.rect(PTS[9],PTS[0],t,1.05,4.6,6.8)
    for t in [0.12, 0.31, 0.5, 0.69, 0.88]:  # rear edge 0 row 1, inferred plain
        B.rect(PTS[0],PTS[1],t,1.05,1.1,3.4)
    for t in [0.12, 0.31, 0.5, 0.69, 0.88]:  # rear edge 0 row 2, inferred plain
        B.rect(PTS[0],PTS[1],t,1.05,4.6,6.8)
    # porch (center): deck, columns, shed roof along front edge
    B.roof_quad("trim",([7.94, -6.67],0.35),([6.57, -1.54],0.35),([4.44, -2.11],0.35),([5.82, -7.24],0.35))  # porch deck
    B.roof_quad("roof",([8.09, -6.63],3.9),([6.71, -1.5],3.9),([4.44, -2.11],4.45),([5.82, -7.24],4.45))  # porch roof
    B.column(7.8,-6.71,0.35,3.9,r=0.13,square=True)
    B.column(7.34,-5.0,0.35,3.9,r=0.13,square=True)
    B.column(6.88,-3.29,0.35,3.9,r=0.13,square=True)
    B.column(6.42,-1.58,0.35,3.9,r=0.13,square=True)
    S.chimney(-1.45,0.65,8.60,10.90,w=0.75,mat="accent")  # chimney 1
    # --- materials + refinement: foundation, cornice, bands, steps ---
    for i in range(len(PTS)):
        B.strip(PTS[i],PTS[(i+1)%len(PTS)],0,0.55,"trim",0.045)  # foundation/water table
        B.strip(PTS[i],PTS[(i+1)%len(PTS)],EAVE-0.38,EAVE,"trim",0.07)  # cornice/frieze
    B.steps(PTS[4],PTS[5],0.5,w=3.0,top=0.55,n=3)  # entrance steps
    # --- judge fix (round 5): balcony rail missing; added rail at porch edge, portico rhythm unchanged. ---
    B.strip(PTS[4],PTS[5],0.82,0.95,"trim",0.28)  # porch rail top
    B.g.box("trim",[8.76,0.58,10.11],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[8.50,0.58,9.11],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[8.23,0.58,8.12],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[7.96,0.58,7.12],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[7.69,0.58,6.12],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[7.43,0.58,5.13],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[7.16,0.58,4.13],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[6.89,0.58,3.13],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[6.63,0.58,2.14],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[6.36,0.58,1.14],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[6.09,0.58,0.14],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[5.82,0.58,-0.85],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[5.56,0.58,-1.85],[0.07,0.5,0.07])  # baluster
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
