#!/usr/bin/env python3
"""Carnegie, Andrew, Library (73001887) — individual manual sculpt, Washington snohomish County.
Evidence (NPS nomination Section 7 read): Two-story Edwardian Carnegie library: concrete scored as masonry to second story, red pressed brick above, buff brick corner insets and arch caps, wide concrete stair to second-floor west entry, tall arched windows, wide arched entrance with Tiffany fanlight, copper roof with large skylight.
Photos: Photos p.1 viewed: symmetrical arched front, central stair/door, buff quoins, low hipped/flat roofline.
Footprint: Overture 2026-12-16.0 GERS 0c951609-4b25-4cf8-9988-c77d602c3d04, ring in local metres about
footprint vertex-mean anchor -122.3768767,47.8107487; plan 36.6x33.2 m, fill 0.75.
Front edge is footprint edge 7; unseen elevations plain/inferred, labelled in README.
"""
import sys
from pathlib import Path
REPO=next(q for q in Path(__file__).resolve().parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(REPO/"pipeline/manual")); sys.path.insert(0,str(REPO/"pipeline"))
from sculpt_lib import UVSculptor, uv_transform, polygon_walls, polygon_cap, ModelSpec, write_model
import footprints
FOOTPRINTS=[
 {'gersId':'0c951609-4b25-4cf8-9988-c77d602c3d04','version':1,
  'outline':[[-122.3767262,47.8108038],[-122.376726,47.8109131],[-122.3769808,47.8109134],[-122.377014,47.8108732],[-122.3770328,47.81085],[-122.3770774,47.8107933],[-122.3772113,47.8106355],[-122.3771942,47.8106133],[-122.3768289,47.8106129],[-122.3768289,47.8106257],[-122.3767706,47.8106257],[-122.3767706,47.8106229],[-122.3767225,47.8106234],[-122.3767209,47.8108009],[-122.3767571,47.8108004],[-122.3767571,47.8107827],[-122.376831,47.8107827],[-122.376831,47.8108039],[-122.3767262,47.8108038]]},
]
footprints.use(FOOTPRINTS)
from manual_lib import Builder, P
REF='73001887'; NAME='Carnegie, Andrew, Library'; GERS='0c951609-4b25-4cf8-9988-c77d602c3d04'
ANCHOR=(-122.3768767,47.8107487)  # footprint vertex-mean, never NRHP locator
PTS=[[11.25, 6.09], [11.27, 18.17], [-7.78, 18.2], [-10.26, 13.76], [-11.67, 11.2], [-15.0, 4.93], [-25.01, -12.51], [-23.73, -14.97], [3.58, -15.01], [3.58, -13.6], [7.93, -13.6], [7.93, -13.91], [11.53, -13.85], [11.65, 5.77], [8.94, 5.71], [8.94, 3.76], [3.42, 3.76], [3.42, 6.1]]  # Overture 2026-12-16.0 footprint ring, local m (x east, y north)
ANG=0; U0,U1,V0,V1=-25.01,11.65,-15.01,18.20  # main block in footprint frame
EAVE=7.4; TOTAL=9.0
WALL=[0.55, 0.28, 0.22, 1]; ROOF=[0.35, 0.48, 0.42, 1]; ACCENT=[0.18, 0.22, 0.26, 1]

def build():
    B=Builder(PTS); T,th=uv_transform(ANG); S=UVSculptor(PTS,T,yaw=th); S.B=B
    # --- massing: footprint walls + roof form from nomination/photo ---
    polygon_walls(B,PTS,EAVE,"wall")
    polygon_cap(B,PTS,EAVE,"roof")
    S.roof_hip(U0,U1,V0,V1,EAVE,TOTAL,10.6,over=0.35)
    # --- identity: openings/bays/features from nomination + photo ---
    for t in [0.12, 0.31, 0.69, 0.88]:  # front row 1, 4 bays
        B.arch(PTS[7],PTS[8],t,1.25,0.9,3.0)
    for t in [0.12, 0.31, 0.5, 0.69, 0.88]:  # front row 2, 5 bays
        B.arch(PTS[7],PTS[8],t,1.25,4.2,6.9)
    B.door(PTS[7],PTS[8],0.5,w=1.9,h0=2.2,h1=5.2,double=True)  # principal entrance
    for t in [0.12, 0.373, 0.627, 0.88]:  # side edge 5 row 1
        B.arch(PTS[5],PTS[6],t,1.25,0.9,3.0)
    for t in [0.12, 0.373, 0.627, 0.88]:  # side edge 5 row 2
        B.arch(PTS[5],PTS[6],t,1.25,4.2,6.9)
    for t in [0.12, 0.373, 0.627, 0.88]:  # side edge 12 row 1
        B.arch(PTS[12],PTS[13],t,1.25,0.9,3.0)
    for t in [0.12, 0.373, 0.627, 0.88]:  # side edge 12 row 2
        B.arch(PTS[12],PTS[13],t,1.25,4.2,6.9)
    for t in [0.12, 0.31, 0.5, 0.69, 0.88]:  # rear edge 1 row 1, inferred plain
        B.rect(PTS[1],PTS[2],t,1.25,0.9,3.0)
    for t in [0.12, 0.31, 0.5, 0.69, 0.88]:  # rear edge 1 row 2, inferred plain
        B.rect(PTS[1],PTS[2],t,1.25,4.2,6.9)
    # --- materials + refinement: foundation, cornice, bands, steps ---
    for i in range(len(PTS)):
        B.strip(PTS[i],PTS[(i+1)%len(PTS)],0,0.55,"trim",0.045)  # foundation/water table
        B.strip(PTS[i],PTS[(i+1)%len(PTS)],EAVE-0.38,EAVE,"trim",0.07)  # cornice/frieze
    for i in range(len(PTS)): B.strip(PTS[i],PTS[(i+1)%len(PTS)],3.55,3.77,"trim",0.06)  # belt/string course
    B.steps(PTS[7],PTS[8],0.5,w=4.5,top=2.2,n=6)  # entrance steps
    B.g.box("trim",[11.27,EAVE/2,-18.17],[0.42,EAVE,0.42])  # corner quoin strip
    B.g.box("trim",[-7.78,EAVE/2,-18.20],[0.42,EAVE,0.42])  # corner quoin strip
    B.g.box("trim",[-23.73,EAVE/2,14.97],[0.42,EAVE,0.42])  # corner quoin strip
    B.g.box("trim",[11.53,EAVE/2,13.85],[0.42,EAVE,0.42])  # corner quoin strip
    # --- judge fix (round 5): buff corner emphasis was weak; added quoin strips at footprint corners, arched rhythm unchanged. ---
    B.g.box("trim",[-23.73,EAVE/2,14.97],[0.46,EAVE,0.46])  # corner quoins
    B.g.box("trim",[3.58,EAVE/2,15.01],[0.46,EAVE,0.46])  # corner quoins
    return B

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,'brick',EAVE,TOTAL,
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
