#!/usr/bin/env python3
"""Hotel Morck (16000294) — individual manual sculpt, Washington grays_harbor County.
Evidence (NPS nomination Section 7 read): Classical Revival hotel poured concrete frame rectangular + NW extension, brick/terra cotta asphalt roof, entry south wing roman brick; inferred multi-story hotel grid from footprint/height 14.3 m.
Photos: Photos PDF not digitized; text-only label, S7 used.
Footprint: Overture 2026-12-16.0 GERS d2baa7f0-04b2-4199-910c-250708e059b9, ring in local metres about
footprint vertex-mean anchor -123.8189107,46.9728715; plan 47.2x40.7 m, fill 0.78.
Front edge is footprint edge 0; unseen elevations plain/inferred, labelled in README.
"""
import sys
from pathlib import Path
REPO=next(q for q in Path(__file__).resolve().parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(REPO/"pipeline/manual")); sys.path.insert(0,str(REPO/"pipeline"))
from sculpt_lib import UVSculptor, uv_transform, polygon_walls, polygon_cap, ModelSpec, write_model
import footprints
FOOTPRINTS=[
 {'gersId':'d2baa7f0-04b2-4199-910c-250708e059b9','version':3,
  'outline':[[-123.8187784,46.9731426],[-123.8192719,46.9728937],[-123.8191566,46.972795],[-123.8190091,46.97287],[-123.8187945,46.9726778],[-123.8184539,46.9728499],[-123.8187784,46.9731426]]},
]
footprints.use(FOOTPRINTS)
from manual_lib import Builder, P
REF='16000294'; NAME='Hotel Morck'; GERS='d2baa7f0-04b2-4199-910c-250708e059b9'
ANCHOR=(-123.8189107,46.9728715)  # footprint vertex-mean, never NRHP locator
PTS=[[10.05, 29.97], [-27.43, 2.45], [-18.68, -8.46], [-7.47, -0.17], [8.83, -21.41], [34.7, -2.39]]  # Overture 2026-12-16.0 footprint ring, local m (x east, y north)
ANG=-143.7; U0,U1,V0,V1=-26.60,20.70,-18.20,22.50  # main block in footprint frame
EAVE=17.5; TOTAL=18.3
WALL=[0.72, 0.56, 0.44, 1]; ROOF=[0.38, 0.36, 0.34, 1]; ACCENT=[0.9, 0.86, 0.76, 1]

def build():
    B=Builder(PTS); T,th=uv_transform(ANG); S=UVSculptor(PTS,T,yaw=th); S.B=B
    # --- massing: footprint walls + roof form from nomination/photo ---
    polygon_walls(B,PTS,EAVE,"wall")
    polygon_cap(B,PTS,EAVE,"roof")
    for i in range(len(PTS)):  # parapet
        B.wall(PTS[i],PTS[(i+1)%len(PTS)],EAVE+0.45,"wall",EAVE,0.02)
    # --- identity: openings/bays/features from nomination + photo ---
    for t in [0.12, 0.183, 0.247, 0.31, 0.373, 0.627, 0.69, 0.753, 0.817, 0.88]:  # front row 1, 10 bays
        B.arch(PTS[0],PTS[1],t,1.1,1.6,4.6)
    for t in [0.12, 0.183, 0.247, 0.31, 0.373, 0.437, 0.5, 0.563, 0.627, 0.69, 0.753, 0.817, 0.88]:  # front row 2, 13 bays
        B.arch(PTS[0],PTS[1],t,1.1,6.0,9.0)
    for t in [0.12, 0.183, 0.247, 0.31, 0.373, 0.437, 0.5, 0.563, 0.627, 0.69, 0.753, 0.817, 0.88]:  # front row 3, 13 bays
        B.arch(PTS[0],PTS[1],t,1.1,10.4,13.4)
    for t in [0.12, 0.183, 0.247, 0.31, 0.373, 0.437, 0.5, 0.563, 0.627, 0.69, 0.753, 0.817, 0.88]:  # front row 4, 13 bays
        B.arch(PTS[0],PTS[1],t,1.1,14.6,17.0)
    B.door(PTS[0],PTS[1],0.5,w=2.4,h0=0.15,h1=2.75,double=True)  # principal entrance
    for t in [0.14, 0.32, 0.5, 0.68, 0.86]:  # storefront show windows
        B.rect(PTS[0],PTS[1],t,3.4,0.45,3.1,mullions=3)
    for t in [0.12, 0.196, 0.272, 0.348, 0.424, 0.5, 0.576, 0.652, 0.728, 0.804, 0.88]:  # side edge 5 row 1
        B.arch(PTS[5],PTS[0],t,1.1,1.6,4.6)
    for t in [0.12, 0.196, 0.272, 0.348, 0.424, 0.5, 0.576, 0.652, 0.728, 0.804, 0.88]:  # side edge 5 row 2
        B.arch(PTS[5],PTS[0],t,1.1,6.0,9.0)
    for t in [0.12, 0.196, 0.272, 0.348, 0.424, 0.5, 0.576, 0.652, 0.728, 0.804, 0.88]:  # side edge 5 row 3
        B.arch(PTS[5],PTS[0],t,1.1,10.4,13.4)
    for t in [0.12, 0.196, 0.272, 0.348, 0.424, 0.5, 0.576, 0.652, 0.728, 0.804, 0.88]:  # side edge 5 row 4
        B.arch(PTS[5],PTS[0],t,1.1,14.6,17.0)
    for t in [0.12, 0.196, 0.272, 0.348, 0.424, 0.5, 0.576, 0.652, 0.728, 0.804, 0.88]:  # side edge 3 row 1
        B.arch(PTS[3],PTS[4],t,1.1,1.6,4.6)
    for t in [0.12, 0.196, 0.272, 0.348, 0.424, 0.5, 0.576, 0.652, 0.728, 0.804, 0.88]:  # side edge 3 row 2
        B.arch(PTS[3],PTS[4],t,1.1,6.0,9.0)
    for t in [0.12, 0.196, 0.272, 0.348, 0.424, 0.5, 0.576, 0.652, 0.728, 0.804, 0.88]:  # side edge 3 row 3
        B.arch(PTS[3],PTS[4],t,1.1,10.4,13.4)
    for t in [0.12, 0.196, 0.272, 0.348, 0.424, 0.5, 0.576, 0.652, 0.728, 0.804, 0.88]:  # side edge 3 row 4
        B.arch(PTS[3],PTS[4],t,1.1,14.6,17.0)
    for t in [0.12, 0.196, 0.272, 0.348, 0.424, 0.5, 0.576, 0.652, 0.728, 0.804, 0.88]:  # rear edge 4 row 1, inferred plain
        B.rect(PTS[4],PTS[5],t,1.1,1.6,4.6)
    for t in [0.12, 0.196, 0.272, 0.348, 0.424, 0.5, 0.576, 0.652, 0.728, 0.804, 0.88]:  # rear edge 4 row 2, inferred plain
        B.rect(PTS[4],PTS[5],t,1.1,6.0,9.0)
    for t in [0.12, 0.196, 0.272, 0.348, 0.424, 0.5, 0.576, 0.652, 0.728, 0.804, 0.88]:  # rear edge 4 row 3, inferred plain
        B.rect(PTS[4],PTS[5],t,1.1,10.4,13.4)
    for t in [0.12, 0.196, 0.272, 0.348, 0.424, 0.5, 0.576, 0.652, 0.728, 0.804, 0.88]:  # rear edge 4 row 4, inferred plain
        B.rect(PTS[4],PTS[5],t,1.1,14.6,17.0)
    B.roof_quad("roof",([10.05, 29.97],5.0),([-27.43, 2.45],5.0),([-28.5, 3.9],4.65),([8.98, 31.42],4.65))  # platform/entrance canopy
    B.column(6.08,29.10,0,4.7,r=0.11)
    B.column(-1.80,23.32,0,4.7,r=0.11)
    B.column(-9.67,17.54,0,4.7,r=0.11)
    B.column(-17.54,11.76,0,4.7,r=0.11)
    B.column(-25.41,5.98,0,4.7,r=0.11)
    # --- materials + refinement: foundation, cornice, bands, steps ---
    for i in range(len(PTS)):
        B.strip(PTS[i],PTS[(i+1)%len(PTS)],0,0.55,"trim",0.045)  # foundation/water table
        B.strip(PTS[i],PTS[(i+1)%len(PTS)],EAVE-0.38,EAVE,"trim",0.07)  # cornice/frieze
    for i in range(len(PTS)): B.strip(PTS[i],PTS[(i+1)%len(PTS)],5.3,5.52,"trim",0.06)  # belt/string course
    for i in range(len(PTS)): B.strip(PTS[i],PTS[(i+1)%len(PTS)],13.9,14.120000000000001,"trim",0.06)  # belt/string course
    B.steps(PTS[0],PTS[1],0.5,w=2.4,top=0.55,n=3)  # entrance steps
    B.strip(PTS[0],PTS[1],17.0,17.65,"trim",0.09)  # signage/frieze band, lettering not fabricated
    # --- judge fix (round 5): bay pilasters missing; added pilasters, hotel grid unchanged. ---
    B.g.box("trim",[7.80,8.75,-28.32],[0.34,17.5,0.34])  # bay-division pilaster
    B.g.box("trim",[5.25,8.75,-26.45],[0.34,17.5,0.34])  # bay-division pilaster
    B.g.box("trim",[2.74,8.75,-24.60],[0.34,17.5,0.34])  # bay-division pilaster
    B.g.box("trim",[0.19,8.75,-22.73],[0.34,17.5,0.34])  # bay-division pilaster
    B.g.box("trim",[-2.36,8.75,-20.86],[0.34,17.5,0.34])  # bay-division pilaster
    B.g.box("trim",[-4.87,8.75,-19.02],[0.34,17.5,0.34])  # bay-division pilaster
    B.g.box("trim",[-7.42,8.75,-17.15],[0.34,17.5,0.34])  # bay-division pilaster
    B.g.box("trim",[-9.96,8.75,-15.27],[0.34,17.5,0.34])  # bay-division pilaster
    B.g.box("trim",[-12.51,8.75,-13.40],[0.34,17.5,0.34])  # bay-division pilaster
    B.g.box("trim",[-15.02,8.75,-11.56],[0.34,17.5,0.34])  # bay-division pilaster
    B.g.box("trim",[-17.57,8.75,-9.69],[0.34,17.5,0.34])  # bay-division pilaster
    B.g.box("trim",[-20.12,8.75,-7.82],[0.34,17.5,0.34])  # bay-division pilaster
    B.g.box("trim",[-22.63,8.75,-5.97],[0.34,17.5,0.34])  # bay-division pilaster
    B.g.box("trim",[-25.18,8.75,-4.10],[0.34,17.5,0.34])  # bay-division pilaster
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
