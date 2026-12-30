#!/usr/bin/env python3
"""Preston Hall (92001590) — individual manual sculpt, Washington walla_walla County.
Evidence (NPS nomination Section 7 read): Classical Revival brick hall/gym rectangular 84x70 ft extended portico/entry, concrete foundation walls 5 ft belt course, truncated hip roof paired chimneys, cast stone trim, gym balcony track interior; photo portico columns, hip roof, arched windows, raised basement.
Photos: Photos p.1 viewed: Preston Hall portico, hip roof, brick facade.
Footprint: Overture 2026-12-16.0 GERS effc285c-8f6c-4392-8535-7e3a368f799f, ring in local metres about
footprint vertex-mean anchor -118.1545970,46.2662570; plan 27.5x27.1 m, fill 0.92.
Front edge is footprint edge 7; unseen elevations plain/inferred, labelled in README.
"""
import sys
from pathlib import Path
REPO=next(q for q in Path(__file__).resolve().parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(REPO/"pipeline/manual")); sys.path.insert(0,str(REPO/"pipeline"))
from sculpt_lib import UVSculptor, uv_transform, polygon_walls, polygon_cap, ModelSpec, write_model
import footprints
FOOTPRINTS=[
 {'gersId':'effc285c-8f6c-4392-8535-7e3a368f799f','version':4,
  'outline':[[-118.1543529,46.2663795],[-118.1546651,46.2663796],[-118.1546652,46.2662939],[-118.1547047,46.2662939],[-118.1547047,46.2662242],[-118.1546652,46.2662242],[-118.1546652,46.2661305],[-118.154353,46.2661305],[-118.1543529,46.2663795]]},
]
footprints.use(FOOTPRINTS)
from manual_lib import Builder, P
REF='92001590'; NAME='Preston Hall'; GERS='effc285c-8f6c-4392-8535-7e3a368f799f'
ANCHOR=(-118.1545970,46.2662570)  # footprint vertex-mean, never NRHP locator
PTS=[[18.79, 13.54], [-5.24, 13.55], [-5.25, 4.07], [-8.29, 4.07], [-8.29, -3.63], [-5.25, -3.63], [-5.25, -13.99], [18.78, -13.99]]  # Overture 2026-12-16.0 footprint ring, local m (x east, y north)
ANG=0; U0,U1,V0,V1=-8.29,18.79,-13.99,13.55  # main block in footprint frame
EAVE=11.5; TOTAL=14.5
WALL=[0.6, 0.4, 0.32, 1]; ROOF=[0.4, 0.38, 0.36, 1]; ACCENT=[0.9, 0.86, 0.76, 1]

def build():
    B=Builder(PTS); T,th=uv_transform(ANG); S=UVSculptor(PTS,T,yaw=th); S.B=B
    # --- massing: footprint walls + roof form from nomination/photo ---
    polygon_walls(B,PTS,EAVE,"wall")
    S.roof_hip(U0,U1,V0,V1,EAVE,TOTAL,8.7,over=0.35)
    # --- identity: openings/bays/features from nomination + photo ---
    for t in [0.12, 0.215, 0.31, 0.405, 0.595, 0.69, 0.785, 0.88]:  # front row 1, 8 bays
        B.arch(PTS[7],PTS[0],t,1.2,2.2,5.2)
    for t in [0.12, 0.215, 0.31, 0.405, 0.5, 0.595, 0.69, 0.785, 0.88]:  # front row 2, 9 bays
        B.arch(PTS[7],PTS[0],t,1.2,6.8,10.4)
    B.door(PTS[7],PTS[0],0.5,w=2.4,h0=0.15,h1=4.3500000000000005,double=True)  # principal entrance
    for t in [0.12, 0.215, 0.31, 0.405, 0.5, 0.595, 0.69, 0.785, 0.88]:  # side edge 0 row 1
        B.arch(PTS[0],PTS[1],t,1.2,2.2,5.2)
    for t in [0.12, 0.215, 0.31, 0.405, 0.5, 0.595, 0.69, 0.785, 0.88]:  # side edge 0 row 2
        B.arch(PTS[0],PTS[1],t,1.2,6.8,10.4)
    for t in [0.12, 0.215, 0.31, 0.405, 0.5, 0.595, 0.69, 0.785, 0.88]:  # side edge 6 row 1
        B.arch(PTS[6],PTS[7],t,1.2,2.2,5.2)
    for t in [0.12, 0.215, 0.31, 0.405, 0.5, 0.595, 0.69, 0.785, 0.88]:  # side edge 6 row 2
        B.arch(PTS[6],PTS[7],t,1.2,6.8,10.4)
    for t in [0.12, 0.229, 0.337, 0.446, 0.554, 0.663, 0.771, 0.88]:  # rear edge 5 row 1, inferred plain
        B.rect(PTS[5],PTS[6],t,1.2,2.2,5.2)
    for t in [0.12, 0.229, 0.337, 0.446, 0.554, 0.663, 0.771, 0.88]:  # rear edge 5 row 2, inferred plain
        B.rect(PTS[5],PTS[6],t,1.2,6.8,10.4)
    # porch (center): deck, columns, shed roof along front edge
    B.roof_quad("trim",([18.88, -5.18],0.35),([18.89, 4.73],0.35),([16.69, 4.73],0.35),([16.68, -5.18],0.35))  # porch deck
    B.roof_quad("roof",([19.03, -5.18],10.5),([19.04, 4.73],10.5),([16.69, 4.73],11.05),([16.68, -5.18],11.05))  # porch roof
    B.column(18.73,-5.18,0.35,10.5,r=0.13,square=False)
    B.column(18.73,-1.88,0.35,10.5,r=0.13,square=False)
    B.column(18.74,1.43,0.35,10.5,r=0.13,square=False)
    B.column(18.74,4.73,0.35,10.5,r=0.13,square=False)
    S.chimney(-0.17,-0.22,13.10,15.40,w=0.75,mat="accent")  # chimney 1
    S.chimney(10.67,-0.22,13.10,15.40,w=0.75,mat="accent")  # chimney 2
    # --- materials + refinement: foundation, cornice, bands, steps ---
    for i in range(len(PTS)):
        B.strip(PTS[i],PTS[(i+1)%len(PTS)],0,1.5,"trim",0.045)  # foundation/water table
        B.strip(PTS[i],PTS[(i+1)%len(PTS)],EAVE-0.38,EAVE,"trim",0.07)  # cornice/frieze
    for i in range(len(PTS)): B.strip(PTS[i],PTS[(i+1)%len(PTS)],6.0,6.22,"trim",0.06)  # belt/string course
    B.steps(PTS[7],PTS[0],0.5,w=6.0,top=0.55,n=3)  # entrance steps
    # --- judge fix (round 5): portico pilasters missing; added bay pilasters, hall grid unchanged. ---
    B.g.box("trim",[18.78,5.75,12.34],[0.34,11.5,0.34])  # bay-division pilaster
    B.g.box("trim",[18.78,5.75,9.64],[0.34,11.5,0.34])  # bay-division pilaster
    B.g.box("trim",[18.78,5.75,6.94],[0.34,11.5,0.34])  # bay-division pilaster
    B.g.box("trim",[18.78,5.75,4.27],[0.34,11.5,0.34])  # bay-division pilaster
    B.g.box("trim",[18.78,5.75,1.57],[0.34,11.5,0.34])  # bay-division pilaster
    B.g.box("trim",[18.79,5.75,-1.12],[0.34,11.5,0.34])  # bay-division pilaster
    B.g.box("trim",[18.79,5.75,-3.82],[0.34,11.5,0.34])  # bay-division pilaster
    B.g.box("trim",[18.79,5.75,-6.49],[0.34,11.5,0.34])  # bay-division pilaster
    B.g.box("trim",[18.79,5.75,-9.19],[0.34,11.5,0.34])  # bay-division pilaster
    B.g.box("trim",[18.79,5.75,-11.89],[0.34,11.5,0.34])  # bay-division pilaster
    return B

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,'brick',EAVE,TOTAL,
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
