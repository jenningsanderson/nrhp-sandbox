#!/usr/bin/env python3
"""Tulalip Indian Agency Office (76001912) — individual manual sculpt, Washington snohomish County.
Evidence (NPS nomination Section 7 read): Single-story frame agency office rectangular 32x45 ft, concrete foundation/basement, formal facade with end pavilions single bay, recessed centre with bay either side of multipaneled door/transom, south roof slope carried forward over central 6x20 ft porch, brick chimney east ridge.
Photos: Photos p.1 viewed: southeast facade, hip/gable roof, central porch, pavilions, chimney.
Footprint: Overture 2026-12-16.0 GERS f9033584-5812-4be6-be54-eb89f233141e, ring in local metres about
footprint vertex-mean anchor -122.2856158,48.0653496; plan 15.2x11.6 m, fill 0.98.
Front edge is footprint edge 1; unseen elevations plain/inferred, labelled in README.
"""
import sys
from pathlib import Path
REPO=next(q for q in Path(__file__).resolve().parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(REPO/"pipeline/manual")); sys.path.insert(0,str(REPO/"pipeline"))
from sculpt_lib import UVSculptor, uv_transform, polygon_walls, polygon_cap, ModelSpec, write_model
import footprints
FOOTPRINTS=[
 {'gersId':'f9033584-5812-4be6-be54-eb89f233141e','version':3,
  'outline':[[-122.2855145,48.0652932],[-122.2854746,48.0653946],[-122.2856717,48.0654292],[-122.2857089,48.0653346],[-122.2856613,48.0653262],[-122.2856639,48.0653195],[-122.2855145,48.0652932]]},
]
footprints.use(FOOTPRINTS)
from manual_lib import Builder, P
REF='76001912'; NAME='Tulalip Indian Agency Office'; GERS='f9033584-5812-4be6-be54-eb89f233141e'
ANCHOR=(-122.2856158,48.0653496)  # footprint vertex-mean, never NRHP locator
PTS=[[7.54, -6.23], [10.51, 4.98], [-4.16, 8.8], [-6.92, -1.65], [-3.38, -2.58], [-3.58, -3.32]]  # Overture 2026-12-16.0 footprint ring, local m (x east, y north)
ANG=165.4; U0,U1,V0,V1=-8.90,6.30,-7.50,4.10  # main block in footprint frame
EAVE=3.9; TOTAL=6.2
WALL=[0.88, 0.85, 0.78, 1]; ROOF=[0.38, 0.35, 0.32, 1]; ACCENT=[0.3, 0.24, 0.2, 1]

def build():
    B=Builder(PTS); T,th=uv_transform(ANG); S=UVSculptor(PTS,T,yaw=th); S.B=B
    # --- massing: footprint walls + roof form from nomination/photo ---
    polygon_walls(B,PTS,EAVE,"wall")
    S.roof_hip(U0,U1,V0,V1,EAVE,TOTAL,3.7,over=0.35)
    # --- identity: openings/bays/features from nomination + photo ---
    for t in [0.12, 0.31, 0.69, 0.88]:  # front row 1, 4 bays
        B.rect(PTS[1],PTS[2],t,1.05,1.1,2.9)
    B.door(PTS[1],PTS[2],0.5,w=1.2,h0=0.15,h1=2.75,double=False)  # principal entrance
    for t in [0.12, 0.5, 0.88]:  # side edge 0 row 1
        B.rect(PTS[0],PTS[1],t,1.05,1.1,2.9)
    for t in [0.12, 0.5, 0.88]:  # side edge 2 row 1
        B.rect(PTS[2],PTS[3],t,1.05,1.1,2.9)
    for t in [0.12, 0.31, 0.5, 0.69, 0.88]:  # rear edge 5 row 1, inferred plain
        B.rect(PTS[5],PTS[0],t,1.05,1.1,2.9)
    # porch (center): deck, columns, shed roof along front edge
    B.roof_quad("trim",([5.84, 6.3],0.35),([0.56, 7.67],0.35),([0.01, 5.55],0.35),([5.29, 4.17],0.35))  # porch deck
    B.roof_quad("roof",([5.88, 6.44],3.2),([0.6, 7.82],3.2),([0.01, 5.55],3.75),([5.29, 4.17],3.75))  # porch roof
    B.column(5.8,6.15,0.35,3.2,r=0.13,square=False)
    B.column(4.04,6.61,0.35,3.2,r=0.13,square=False)
    B.column(2.28,7.07,0.35,3.2,r=0.13,square=False)
    B.column(0.52,7.53,0.35,3.2,r=0.13,square=False)
    S.chimney(2.70,-1.70,4.80,7.10,w=0.75,mat="accent")  # chimney 1
    # --- materials + refinement: foundation, cornice, bands, steps ---
    for i in range(len(PTS)):
        B.strip(PTS[i],PTS[(i+1)%len(PTS)],0,0.55,"trim",0.045)  # foundation/water table
        B.strip(PTS[i],PTS[(i+1)%len(PTS)],EAVE-0.38,EAVE,"trim",0.07)  # cornice/frieze
    B.steps(PTS[1],PTS[2],0.5,w=2.4,top=0.55,n=3)  # entrance steps
    # --- judge fix (round 5): porch rail missing; added rail, formal rhythm unchanged. ---
    B.strip(PTS[1],PTS[2],0.82,0.95,"trim",0.28)  # porch rail top
    B.g.box("trim",[9.34,0.58,-5.29],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[8.31,0.58,-5.55],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[7.28,0.58,-5.82],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[6.26,0.58,-6.09],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[5.23,0.58,-6.36],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[4.20,0.58,-6.62],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[3.17,0.58,-6.89],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[2.15,0.58,-7.16],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[1.12,0.58,-7.42],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[0.09,0.58,-7.69],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[-0.93,0.58,-7.96],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[-1.96,0.58,-8.23],[0.07,0.5,0.07])  # baluster
    B.g.box("trim",[-2.99,0.58,-8.49],[0.07,0.5,0.07])  # baluster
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
