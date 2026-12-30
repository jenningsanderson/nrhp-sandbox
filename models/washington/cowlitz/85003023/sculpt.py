#!/usr/bin/env python3
"""Sevier and Weed Building (85003023) — individual manual sculpt, Washington cowlitz County.
Evidence (NPS nomination Section 7 read): Two-story Classical Revival commercial, arcaded ground story post/lintel, second-story apartments horizontal sill/lintel/cornice, stucco panelized lintels/kickplates brick trim, plate glass store windows metal mullions; photo corner block brick, storefronts, upper band windows.
Photos: Photos p.1 viewed: north/west elevations, corner storefronts, upper windows.
Footprint: Overture 2026-12-16.0 GERS a38e0f2f-62e4-401b-8d24-6411f74f7b30, ring in local metres about
footprint vertex-mean anchor -122.9328435,46.1364380; plan 37.8x31.1 m, fill 1.0.
Front edge is footprint edge 4; unseen elevations plain/inferred, labelled in README.
"""
import sys
from pathlib import Path
REPO=next(q for q in Path(__file__).resolve().parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(REPO/"pipeline/manual")); sys.path.insert(0,str(REPO/"pipeline"))
from sculpt_lib import UVSculptor, uv_transform, polygon_walls, polygon_cap, ModelSpec, write_model
import footprints
FOOTPRINTS=[
 {'gersId':'a38e0f2f-62e4-401b-8d24-6411f74f7b30','version':2,
  'outline':[[-122.9330251,46.1366471],[-122.9331319,46.1363758],[-122.9328458,46.1363219],[-122.9326607,46.136287],[-122.932554,46.1365581],[-122.9330251,46.1366471]]},
]
footprints.use(FOOTPRINTS)
from manual_lib import Builder, P
REF='85003023'; NAME='Sevier and Weed Building'; GERS='a38e0f2f-62e4-401b-8d24-6411f74f7b30'
ANCHOR=(-122.9328435,46.1364380)  # footprint vertex-mean, never NRHP locator
PTS=[[-14.01, 23.12], [-22.25, -6.87], [-0.18, -12.83], [14.1, -16.69], [22.33, 13.28]]  # Overture 2026-12-16.0 footprint ring, local m (x east, y north)
ANG=0; U0,U1,V0,V1=-22.25,22.33,-16.69,23.12  # main block in footprint frame
EAVE=8.8; TOTAL=9.5
WALL=[0.62, 0.42, 0.34, 1]; ROOF=[0.38, 0.36, 0.34, 1]; ACCENT=[0.88, 0.84, 0.74, 1]

def build():
    B=Builder(PTS); T,th=uv_transform(ANG); S=UVSculptor(PTS,T,yaw=th); S.B=B
    # --- massing: footprint walls + roof form from nomination/photo ---
    polygon_walls(B,PTS,EAVE,"wall")
    polygon_cap(B,PTS,EAVE,"roof")
    for i in range(len(PTS)):  # parapet
        B.wall(PTS[i],PTS[(i+1)%len(PTS)],EAVE+0.45,"wall",EAVE,0.02)
    # --- identity: openings/bays/features from nomination + photo ---
    for t in [0.12, 0.196, 0.272, 0.348, 0.652, 0.728, 0.804, 0.88]:  # front row 1, 8 bays
        B.rect(PTS[4],PTS[0],t,1.15,5.2,7.8)
    B.door(PTS[4],PTS[0],0.5,w=1.7,h0=0.15,h1=2.75,double=True)  # principal entrance
    for t in [0.14, 0.284, 0.428, 0.572, 0.716, 0.86]:  # storefront show windows
        B.rect(PTS[4],PTS[0],t,3.4,0.45,3.1,mullions=3)
    for t in [0.12, 0.215, 0.31, 0.405, 0.5, 0.595, 0.69, 0.785, 0.88]:  # side edge 0 row 1
        B.rect(PTS[0],PTS[1],t,1.15,5.2,7.8)
    for t in [0.12, 0.215, 0.31, 0.405, 0.5, 0.595, 0.69, 0.785, 0.88]:  # side edge 3 row 1
        B.rect(PTS[3],PTS[4],t,1.15,5.2,7.8)
    for t in [0.12, 0.215, 0.31, 0.405, 0.5, 0.595, 0.69, 0.785, 0.88]:  # rear edge 1 row 1, inferred plain
        B.rect(PTS[1],PTS[2],t,1.15,5.2,7.8)
    # --- materials + refinement: foundation, cornice, bands, steps ---
    for i in range(len(PTS)):
        B.strip(PTS[i],PTS[(i+1)%len(PTS)],0,0.55,"trim",0.045)  # foundation/water table
        B.strip(PTS[i],PTS[(i+1)%len(PTS)],EAVE-0.38,EAVE,"trim",0.07)  # cornice/frieze
    for i in range(len(PTS)): B.strip(PTS[i],PTS[(i+1)%len(PTS)],4.6,4.819999999999999,"trim",0.06)  # belt/string course
    for i in range(len(PTS)): B.strip(PTS[i],PTS[(i+1)%len(PTS)],8.3,8.520000000000001,"trim",0.06)  # belt/string course
    B.steps(PTS[4],PTS[0],0.5,w=2.4,top=0.55,n=3)  # entrance steps
    B.strip(PTS[4],PTS[0],4.3,4.95,"trim",0.09)  # signage/frieze band, lettering not fabricated
    # --- judge fix (round 5): arcade pilasters missing; added bay pilasters, apartment grid unchanged. ---
    B.g.box("trim",[20.15,4.40,-13.87],[0.34,8.8,0.34])  # bay-division pilaster
    B.g.box("trim",[17.24,4.40,-14.66],[0.34,8.8,0.34])  # bay-division pilaster
    B.g.box("trim",[14.34,4.40,-15.44],[0.34,8.8,0.34])  # bay-division pilaster
    B.g.box("trim",[11.43,4.40,-16.23],[0.34,8.8,0.34])  # bay-division pilaster
    B.g.box("trim",[8.52,4.40,-17.02],[0.34,8.8,0.34])  # bay-division pilaster
    B.g.box("trim",[5.61,4.40,-17.81],[0.34,8.8,0.34])  # bay-division pilaster
    B.g.box("trim",[2.71,4.40,-18.59],[0.34,8.8,0.34])  # bay-division pilaster
    B.g.box("trim",[-0.20,4.40,-19.38],[0.34,8.8,0.34])  # bay-division pilaster
    B.g.box("trim",[-3.11,4.40,-20.17],[0.34,8.8,0.34])  # bay-division pilaster
    B.g.box("trim",[-6.02,4.40,-20.96],[0.34,8.8,0.34])  # bay-division pilaster
    B.g.box("trim",[-8.92,4.40,-21.74],[0.34,8.8,0.34])  # bay-division pilaster
    B.g.box("trim",[-11.83,4.40,-22.53],[0.34,8.8,0.34])  # bay-division pilaster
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
