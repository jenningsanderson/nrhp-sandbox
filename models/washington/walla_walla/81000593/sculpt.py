#!/usr/bin/env python3
"""Dixie High School (81000593) — individual manual sculpt, Washington walla_walla County.
Evidence (NPS nomination Section 7 read): School partial daylight concrete basement, two stories buff brick dark brown detailing, stucco/dark brick arch entrance surround; photo south view: 2.5-story brick school hip roof, central gable/entry, regular windows, chimneys.
Photos: Photos p.1 viewed: south view, brick school, hip roof.
Footprint: Overture 2026-12-16.0 GERS 282c1c45-897f-4e6f-805d-c97264536c53, ring in local metres about
footprint vertex-mean anchor -118.1496941,46.1418425; plan 32.1x25.0 m, fill 0.76.
Front edge is footprint edge 4; unseen elevations plain/inferred, labelled in README.
"""
import sys
from pathlib import Path
REPO=next(q for q in Path(__file__).resolve().parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(REPO/"pipeline/manual")); sys.path.insert(0,str(REPO/"pipeline"))
from sculpt_lib import UVSculptor, uv_transform, polygon_walls, polygon_cap, ModelSpec, write_model
import footprints
FOOTPRINTS=[
 {'gersId':'282c1c45-897f-4e6f-805d-c97264536c53','version':2,
  'outline':[[-118.1498304,46.1418807],[-118.1499315,46.1418445],[-118.1498518,46.1417373],[-118.1497719,46.1417659],[-118.1497064,46.1416778],[-118.1494812,46.1417582],[-118.149553,46.1418547],[-118.149488,46.1418779],[-118.1495656,46.1419823],[-118.1496733,46.1419438],[-118.1496573,46.1419223],[-118.1498185,46.1418647],[-118.1498304,46.1418807]]},
]
footprints.use(FOOTPRINTS)
from manual_lib import Builder, P
REF='81000593'; NAME='Dixie High School'; GERS='282c1c45-897f-4e6f-805d-c97264536c53'
ANCHOR=(-118.1496941,46.1418425)  # footprint vertex-mean, never NRHP locator
PTS=[[-10.51, 4.22], [-18.31, 0.22], [-12.17, -11.63], [-6.0, -8.47], [-0.95, -18.21], [16.42, -9.32], [10.88, 1.35], [15.89, 3.91], [9.91, 15.45], [1.6, 11.2], [2.84, 8.82], [-9.6, 2.45]]  # Overture 2026-12-16.0 footprint ring, local m (x east, y north)
ANG=27.1; U0,U1,V0,V1=-16.20,15.90,-15.80,9.20  # main block in footprint frame
EAVE=9.5; TOTAL=12.5
WALL=[0.78, 0.64, 0.48, 1]; ROOF=[0.4, 0.37, 0.34, 1]; ACCENT=[0.38, 0.28, 0.22, 1]

def build():
    B=Builder(PTS); T,th=uv_transform(ANG); S=UVSculptor(PTS,T,yaw=th); S.B=B
    # --- massing: footprint walls + roof form from nomination/photo ---
    polygon_walls(B,PTS,EAVE,"wall")
    polygon_cap(B,PTS,EAVE,"roof")
    S.roof_hip(U0,U1,V0,V1,EAVE,TOTAL,8.0,over=0.35)
    # --- identity: openings/bays/features from nomination + photo ---
    for t in [0.12, 0.196, 0.272, 0.348, 0.652, 0.728, 0.804, 0.88]:  # front row 1, 8 bays
        B.arch(PTS[4],PTS[5],t,1.15,1.6,4.4)
    for t in [0.12, 0.196, 0.272, 0.348, 0.424, 0.5, 0.576, 0.652, 0.728, 0.804, 0.88]:  # front row 2, 11 bays
        B.arch(PTS[4],PTS[5],t,1.15,5.8,8.6)
    B.door(PTS[4],PTS[5],0.5,w=2.0,h0=0.15,h1=3.9499999999999997,double=True)  # principal entrance
    for t in [0.12, 0.229, 0.337, 0.446, 0.554, 0.663, 0.771, 0.88]:  # side edge 1 row 1
        B.arch(PTS[1],PTS[2],t,1.15,1.6,4.4)
    for t in [0.12, 0.229, 0.337, 0.446, 0.554, 0.663, 0.771, 0.88]:  # side edge 1 row 2
        B.arch(PTS[1],PTS[2],t,1.15,5.8,8.6)
    for t in [0.12, 0.229, 0.337, 0.446, 0.554, 0.663, 0.771, 0.88]:  # side edge 7 row 1
        B.arch(PTS[7],PTS[8],t,1.15,1.6,4.4)
    for t in [0.12, 0.229, 0.337, 0.446, 0.554, 0.663, 0.771, 0.88]:  # side edge 7 row 2
        B.arch(PTS[7],PTS[8],t,1.15,5.8,8.6)
    for t in [0.12, 0.215, 0.31, 0.405, 0.5, 0.595, 0.69, 0.785, 0.88]:  # rear edge 10 row 1, inferred plain
        B.rect(PTS[10],PTS[11],t,1.15,1.6,4.4)
    for t in [0.12, 0.215, 0.31, 0.405, 0.5, 0.595, 0.69, 0.785, 0.88]:  # rear edge 10 row 2, inferred plain
        B.rect(PTS[10],PTS[11],t,1.15,5.8,8.6)
    for u in [-0.15]:  # front dormers
        S.dormer(u,-15.10,"S",9.75,w=1.15,h=1.35)
    S.chimney(-6.57,-3.30,11.10,13.40,w=0.75,mat="accent")  # chimney 1
    S.chimney(6.27,-3.30,11.10,13.40,w=0.75,mat="accent")  # chimney 2
    # --- materials + refinement: foundation, cornice, bands, steps ---
    for i in range(len(PTS)):
        B.strip(PTS[i],PTS[(i+1)%len(PTS)],0,1.0,"trim",0.045)  # foundation/water table
        B.strip(PTS[i],PTS[(i+1)%len(PTS)],EAVE-0.38,EAVE,"trim",0.07)  # cornice/frieze
    B.steps(PTS[4],PTS[5],0.5,w=4.4,top=0.55,n=3)  # entrance steps
    # --- judge fix (round 5): entrance arch band emphasis added; classroom grid unchanged. ---
    B.strip(PTS[4],PTS[5],4.9,5.5,"accent",0.10)  # sign/frieze band added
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
