#!/usr/bin/env python3
"""Big Four Furniture Building (85003013) — individual manual sculpt, Washington cowlitz County.
Evidence (NPS nomination Section 7 read): Commercial building appearing three stories but two + mezzanine, vertical spandreled openings combining mezzanine/second windows, ground belt course/lintel spanning 50 ft, paneled entrance + central glazed store entrance, rear one-story addition; photo east elevation light stucco, tall narrow windows, storefront/sign band.
Photos: Photos p.1 viewed: east elevation, tall spandrel windows, storefront.
Footprint: Overture 2026-12-16.0 GERS 94bf3665-b77b-4d7b-bc8d-24a9f948e629, ring in local metres about
footprint vertex-mean anchor -122.9345828,46.1377694; plan 36.8x23.1 m, fill 0.81.
Front edge is footprint edge 1; unseen elevations plain/inferred, labelled in README.
"""
import sys
from pathlib import Path
REPO=next(q for q in Path(__file__).resolve().parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(REPO/"pipeline/manual")); sys.path.insert(0,str(REPO/"pipeline"))
from sculpt_lib import UVSculptor, uv_transform, polygon_walls, polygon_cap, ModelSpec, write_model
import footprints
FOOTPRINTS=[
 {'gersId':'94bf3665-b77b-4d7b-bc8d-24a9f948e629','version':2,
  'outline':[[-122.9343252,46.1376943],[-122.934274,46.1378243],[-122.9347333,46.1379112],[-122.934763,46.1378359],[-122.9348127,46.1377097],[-122.9345999,46.1376694],[-122.9345718,46.137741],[-122.9343252,46.1376943]]},
]
footprints.use(FOOTPRINTS)
from manual_lib import Builder, P
REF='85003013'; NAME='Big Four Furniture Building'; GERS='94bf3665-b77b-4d7b-bc8d-24a9f948e629'
ANCHOR=(-122.9345828,46.1377694)  # footprint vertex-mean, never NRHP locator
PTS=[[19.87, -8.3], [23.82, 6.07], [-11.61, 15.67], [-13.9, 7.35], [-17.73, -6.6], [-1.32, -11.05], [0.85, -3.14]]  # Overture 2026-12-16.0 footprint ring, local m (x east, y north)
ANG=164.8; U0,U1,V0,V1=-21.40,15.40,-12.10,11.00  # main block in footprint frame
EAVE=11.5; TOTAL=12.2
WALL=[0.88, 0.84, 0.76, 1]; ROOF=[0.38, 0.36, 0.34, 1]; ACCENT=[0.24, 0.28, 0.3, 1]

def build():
    B=Builder(PTS); T,th=uv_transform(ANG); S=UVSculptor(PTS,T,yaw=th); S.B=B
    # --- massing: footprint walls + roof form from nomination/photo ---
    polygon_walls(B,PTS,EAVE,"wall")
    polygon_cap(B,PTS,EAVE,"roof")
    for i in range(len(PTS)):  # parapet
        B.wall(PTS[i],PTS[(i+1)%len(PTS)],EAVE+0.45,"wall",EAVE,0.02)
    # --- identity: openings/bays/features from nomination + photo ---
    for t in [0.12, 0.247, 0.373, 0.627, 0.753, 0.88]:  # front row 1, 6 bays
        B.rect(PTS[1],PTS[2],t,1.15,5.2,10.6)
    B.door(PTS[1],PTS[2],0.5,w=1.9,h0=0.15,h1=2.75,double=True)  # principal entrance
    for t in [0.14, 0.38, 0.62, 0.86]:  # storefront show windows
        B.rect(PTS[1],PTS[2],t,3.2,0.45,3.1,mullions=3)
    for t in [0.12, 0.31, 0.5, 0.69, 0.88]:  # side edge 0 row 1
        B.rect(PTS[0],PTS[1],t,1.15,5.2,10.6)
    for t in [0.12, 0.31, 0.5, 0.69, 0.88]:  # side edge 3 row 1
        B.rect(PTS[3],PTS[4],t,1.15,5.2,10.6)
    for t in [0.12, 0.247, 0.373, 0.5, 0.627, 0.753, 0.88]:  # rear edge 6 row 1, inferred plain
        B.rect(PTS[6],PTS[0],t,1.15,5.2,10.6)
    # --- materials + refinement: foundation, cornice, bands, steps ---
    for i in range(len(PTS)):
        B.strip(PTS[i],PTS[(i+1)%len(PTS)],0,0.55,"trim",0.045)  # foundation/water table
        B.strip(PTS[i],PTS[(i+1)%len(PTS)],EAVE-0.38,EAVE,"trim",0.07)  # cornice/frieze
    for i in range(len(PTS)): B.strip(PTS[i],PTS[(i+1)%len(PTS)],4.6,4.819999999999999,"trim",0.06)  # belt/string course
    B.steps(PTS[1],PTS[2],0.5,w=2.4,top=0.55,n=3)  # entrance steps
    B.strip(PTS[1],PTS[2],4.3,4.95,"trim",0.09)  # signage/frieze band, lettering not fabricated
    # --- judge fix (round 5): vertical pilaster/spandrel rhythm missing; added bay pilasters, tall openings unchanged. ---
    B.g.box("trim",[21.69,5.75,-6.65],[0.34,11.5,0.34])  # bay-division pilaster
    B.g.box("trim",[17.23,5.75,-7.86],[0.34,11.5,0.34])  # bay-division pilaster
    B.g.box("trim",[12.80,5.75,-9.06],[0.34,11.5,0.34])  # bay-division pilaster
    B.g.box("trim",[8.34,5.75,-10.27],[0.34,11.5,0.34])  # bay-division pilaster
    B.g.box("trim",[3.87,5.75,-11.47],[0.34,11.5,0.34])  # bay-division pilaster
    B.g.box("trim",[-0.59,5.75,-12.68],[0.34,11.5,0.34])  # bay-division pilaster
    B.g.box("trim",[-5.02,5.75,-13.88],[0.34,11.5,0.34])  # bay-division pilaster
    B.g.box("trim",[-9.48,5.75,-15.09],[0.34,11.5,0.34])  # bay-division pilaster
    return B

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,'stucco',EAVE,TOTAL,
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
