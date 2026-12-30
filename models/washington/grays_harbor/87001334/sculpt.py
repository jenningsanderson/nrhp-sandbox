#!/usr/bin/env python3
"""Seventh Street Theater (87001334) — individual manual sculpt, Washington grays_harbor County.
Evidence (NPS nomination Section 7 read): Theater steel/timber reinforced concrete pilings 1 to 3.5 stories, planar upper facade, shop/exit large glass storefronts, hip roof front gable half story clay tiles flyloft, central bay recesses columns balconies, corner one-story bay, arched marquee recessed entrance tile ticket booth, balcony door cartouche.
Photos: Photos p.1 viewed: front facade SE, central gable/arch openings, marquee/storefront.
Footprint: Overture 2026-12-16.0 GERS 957a0910-dc8d-4f76-a19d-2e296a72b48d, ring in local metres about
footprint vertex-mean anchor -123.8855682,46.9774887; plan 48.3x30.5 m, fill 0.97.
Front edge is footprint edge 0; unseen elevations plain/inferred, labelled in README.
"""
import sys
from pathlib import Path
REPO=next(q for q in Path(__file__).resolve().parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(REPO/"pipeline/manual")); sys.path.insert(0,str(REPO/"pipeline"))
from sculpt_lib import UVSculptor, uv_transform, polygon_walls, polygon_cap, ModelSpec, write_model
import footprints
FOOTPRINTS=[
 {'gersId':'957a0910-dc8d-4f76-a19d-2e296a72b48d','version':2,
  'outline':[[-123.885088,46.977363],[-123.8855358,46.9776581],[-123.885578,46.9776303],[-123.88565,46.9775824],[-123.885711,46.9775417],[-123.8857813,46.9774949],[-123.8858233,46.9774669],[-123.8853783,46.9771724],[-123.885088,46.977363]]},
]
footprints.use(FOOTPRINTS)
from manual_lib import Builder, P
REF='87001334'; NAME='Seventh Street Theater'; GERS='957a0910-dc8d-4f76-a19d-2e296a72b48d'
ANCHOR=(-123.8855682,46.9774887)  # footprint vertex-mean, never NRHP locator
PTS=[[36.47, -13.9], [2.46, 18.72], [-0.74, 15.65], [-6.21, 10.36], [-10.85, 5.86], [-16.18, 0.68], [-19.37, -2.41], [14.42, -34.97]]  # Overture 2026-12-16.0 footprint ring, local m (x east, y north)
ANG=136.2; U0,U1,V0,V1=-35.90,12.30,-15.20,15.30  # main block in footprint frame
EAVE=12.5; TOTAL=15.5
WALL=[0.76, 0.64, 0.52, 1]; ROOF=[0.52, 0.36, 0.3, 1]; ACCENT=[0.3, 0.42, 0.44, 1]

def build():
    B=Builder(PTS); T,th=uv_transform(ANG); S=UVSculptor(PTS,T,yaw=th); S.B=B
    # --- massing: footprint walls + roof form from nomination/photo ---
    polygon_walls(B,PTS,EAVE,"wall")
    S.roof_hip(U0,U1,V0,V1,EAVE,TOTAL,9.8,over=0.35)
    # western false front: parapet wall hiding roof on front edge 0
    B.wall(PTS[0],PTS[1],14.5,"wall",EAVE,0.06)
    B.strip(PTS[0],PTS[1],14.25,14.5,"trim",0.10)
    # --- identity: openings/bays/features from nomination + photo ---
    for t in [0.12, 0.183, 0.247, 0.31, 0.373, 0.627, 0.69, 0.753, 0.817, 0.88]:  # front row 1, 10 bays
        B.arch(PTS[0],PTS[1],t,1.2,6.0,9.2)
    for t in [0.12, 0.183, 0.247, 0.31, 0.373, 0.437, 0.5, 0.563, 0.627, 0.69, 0.753, 0.817, 0.88]:  # front row 2, 13 bays
        B.arch(PTS[0],PTS[1],t,1.2,10.4,12.0)
    B.door(PTS[0],PTS[1],0.5,w=2.4,h0=0.15,h1=2.75,double=True)  # principal entrance
    for t in [0.14, 0.32, 0.5, 0.68, 0.86]:  # storefront show windows
        B.rect(PTS[0],PTS[1],t,3.6,0.45,3.1,mullions=3)
    for t in [0.12, 0.215, 0.31, 0.405, 0.5, 0.595, 0.69, 0.785, 0.88]:  # side edge 7 row 1
        B.arch(PTS[7],PTS[0],t,1.2,6.0,9.2)
    for t in [0.12, 0.215, 0.31, 0.405, 0.5, 0.595, 0.69, 0.785, 0.88]:  # side edge 7 row 2
        B.arch(PTS[7],PTS[0],t,1.2,10.4,12.0)
    for t in [0.12, 0.215, 0.31, 0.405, 0.5, 0.595, 0.69, 0.785, 0.88]:  # side edge 2 row 1
        B.arch(PTS[2],PTS[3],t,1.2,6.0,9.2)
    for t in [0.12, 0.215, 0.31, 0.405, 0.5, 0.595, 0.69, 0.785, 0.88]:  # side edge 2 row 2
        B.arch(PTS[2],PTS[3],t,1.2,10.4,12.0)
    for t in [0.12, 0.196, 0.272, 0.348, 0.424, 0.5, 0.576, 0.652, 0.728, 0.804, 0.88]:  # rear edge 6 row 1, inferred plain
        B.rect(PTS[6],PTS[7],t,1.2,6.0,9.2)
    for t in [0.12, 0.196, 0.272, 0.348, 0.424, 0.5, 0.576, 0.652, 0.728, 0.804, 0.88]:  # rear edge 6 row 2, inferred plain
        B.rect(PTS[6],PTS[7],t,1.2,10.4,12.0)
    B.g.box("accent",[20.23,5.2,-3.20],[10.0,0.55,2.2],yaw=-2.377)  # marquee canopy
    B.g.box("trim",[19.71,7.4,-2.66],[0.45,4.4,0.45],yaw=-2.377)  # vertical sign slab, lettering not fabricated
    # --- materials + refinement: foundation, cornice, bands, steps ---
    for i in range(len(PTS)):
        B.strip(PTS[i],PTS[(i+1)%len(PTS)],0,0.55,"trim",0.045)  # foundation/water table
        B.strip(PTS[i],PTS[(i+1)%len(PTS)],EAVE-0.38,EAVE,"trim",0.07)  # cornice/frieze
    B.steps(PTS[0],PTS[1],0.5,w=2.4,top=0.55,n=3)  # entrance steps
    B.strip(PTS[0],PTS[1],12.0,12.65,"trim",0.09)  # signage/frieze band, lettering not fabricated
    # --- judge fix (round 5): central bay pilasters missing; added pilasters, marquee/arch rhythm unchanged. ---
    B.g.box("trim",[34.43,6.25,11.94],[0.34,12.5,0.34])  # bay-division pilaster
    B.g.box("trim",[32.12,6.25,9.72],[0.34,12.5,0.34])  # bay-division pilaster
    B.g.box("trim",[29.84,6.25,7.54],[0.34,12.5,0.34])  # bay-division pilaster
    B.g.box("trim",[27.53,6.25,5.32],[0.34,12.5,0.34])  # bay-division pilaster
    B.g.box("trim",[25.21,6.25,3.10],[0.34,12.5,0.34])  # bay-division pilaster
    B.g.box("trim",[22.93,6.25,0.92],[0.34,12.5,0.34])  # bay-division pilaster
    B.g.box("trim",[20.62,6.25,-1.30],[0.34,12.5,0.34])  # bay-division pilaster
    B.g.box("trim",[18.31,6.25,-3.52],[0.34,12.5,0.34])  # bay-division pilaster
    B.g.box("trim",[16.00,6.25,-5.74],[0.34,12.5,0.34])  # bay-division pilaster
    B.g.box("trim",[13.72,6.25,-7.92],[0.34,12.5,0.34])  # bay-division pilaster
    B.g.box("trim",[11.40,6.25,-10.14],[0.34,12.5,0.34])  # bay-division pilaster
    B.g.box("trim",[9.09,6.25,-12.36],[0.34,12.5,0.34])  # bay-division pilaster
    B.g.box("trim",[6.81,6.25,-14.54],[0.34,12.5,0.34])  # bay-division pilaster
    B.g.box("trim",[4.50,6.25,-16.76],[0.34,12.5,0.34])  # bay-division pilaster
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
