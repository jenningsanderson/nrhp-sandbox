#!/usr/bin/env python3
"""St. Helens Hotel (91001497) — individual manual sculpt, Washington lewis County.
Evidence (NPS nomination Section 7 read): Classical Revival hotel cured concrete brick tar roof, second matching unit 1918 four-story brick facade half block Market Blvd, annex rectangular windows transom lights; photo front facade NE long 5-story hotel, regular windows, corner sign, storefront base.
Photos: Photos p.1 viewed: front facade NE, long hotel block.
Footprint: Overture 2026-12-16.0 GERS 9293d417-be05-41fa-8a8d-42935e6d772b, ring in local metres about
footprint vertex-mean anchor -122.9684170,46.6647779; plan 56.5x35.7 m, fill 0.68.
Front edge is footprint edge 2; unseen elevations plain/inferred, labelled in README.
"""
import sys
from pathlib import Path
REPO=next(q for q in Path(__file__).resolve().parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(REPO/"pipeline/manual")); sys.path.insert(0,str(REPO/"pipeline"))
from sculpt_lib import UVSculptor, uv_transform, polygon_walls, polygon_cap, ModelSpec, write_model
import footprints
FOOTPRINTS=[
 {'gersId':'9293d417-be05-41fa-8a8d-42935e6d772b','version':3,
  'outline':[[-122.9683422,46.6649304],[-122.9685642,46.6650633],[-122.9688777,46.6648291],[-122.9683404,46.6644951],[-122.9682868,46.6645188],[-122.968304,46.6646413],[-122.9684079,46.6647343],[-122.9683553,46.6647732],[-122.9684051,46.6648064],[-122.9683841,46.6648195],[-122.9684006,46.6648324],[-122.9683357,46.6648908],[-122.9683422,46.6649304]]},
]
footprints.use(FOOTPRINTS)
from manual_lib import Builder, P
REF='91001497'; NAME='St. Helens Hotel'; GERS='9293d417-be05-41fa-8a8d-42935e6d772b'
ANCHOR=(-122.9684170,46.6647779)  # footprint vertex-mean, never NRHP locator
PTS=[[5.71, 16.86], [-11.25, 31.55], [-35.2, 5.66], [5.85, -31.26], [9.95, -28.64], [8.63, -15.1], [0.7, -4.82], [4.71, -0.52], [0.91, 3.15], [2.51, 4.6], [1.25, 6.03], [6.21, 12.48]]  # Overture 2026-12-16.0 footprint ring, local m (x east, y north)
ANG=-42.0; U0,U1,V0,V1=-30.00,26.50,-19.30,16.40  # main block in footprint frame
EAVE=17.5; TOTAL=18.3
WALL=[0.66, 0.5, 0.4, 1]; ROOF=[0.38, 0.36, 0.34, 1]; ACCENT=[0.9, 0.86, 0.76, 1]

def build():
    B=Builder(PTS); T,th=uv_transform(ANG); S=UVSculptor(PTS,T,yaw=th); S.B=B
    # --- massing: footprint walls + roof form from nomination/photo ---
    polygon_walls(B,PTS,EAVE,"wall")
    polygon_cap(B,PTS,EAVE,"roof")
    for i in range(len(PTS)):  # parapet
        B.wall(PTS[i],PTS[(i+1)%len(PTS)],EAVE+0.45,"wall",EAVE,0.02)
    # --- identity: openings/bays/features from nomination + photo ---
    for t in [0.12, 0.174, 0.229, 0.283, 0.337, 0.391, 0.609, 0.663, 0.717, 0.771, 0.826, 0.88]:  # front row 1, 12 bays
        B.rect(PTS[2],PTS[3],t,1.1,5.2,8.2)
    for t in [0.12, 0.174, 0.229, 0.283, 0.337, 0.391, 0.446, 0.5, 0.554, 0.609, 0.663, 0.717, 0.771, 0.826, 0.88]:  # front row 2, 15 bays
        B.rect(PTS[2],PTS[3],t,1.1,9.6,12.6)
    for t in [0.12, 0.174, 0.229, 0.283, 0.337, 0.391, 0.446, 0.5, 0.554, 0.609, 0.663, 0.717, 0.771, 0.826, 0.88]:  # front row 3, 15 bays
        B.rect(PTS[2],PTS[3],t,1.1,14.0,16.8)
    B.door(PTS[2],PTS[3],0.5,w=2.4,h0=0.15,h1=2.75,double=True)  # principal entrance
    for t in [0.14, 0.284, 0.428, 0.572, 0.716, 0.86]:  # storefront show windows
        B.rect(PTS[2],PTS[3],t,3.4,0.45,3.1,mullions=3)
    for t in [0.12, 0.215, 0.31, 0.405, 0.5, 0.595, 0.69, 0.785, 0.88]:  # side edge 1 row 1
        B.rect(PTS[1],PTS[2],t,1.1,5.2,8.2)
    for t in [0.12, 0.215, 0.31, 0.405, 0.5, 0.595, 0.69, 0.785, 0.88]:  # side edge 1 row 2
        B.rect(PTS[1],PTS[2],t,1.1,9.6,12.6)
    for t in [0.12, 0.215, 0.31, 0.405, 0.5, 0.595, 0.69, 0.785, 0.88]:  # side edge 1 row 3
        B.rect(PTS[1],PTS[2],t,1.1,14.0,16.8)
    for t in [0.12, 0.215, 0.31, 0.405, 0.5, 0.595, 0.69, 0.785, 0.88]:  # side edge 10 row 1
        B.rect(PTS[10],PTS[11],t,1.1,5.2,8.2)
    for t in [0.12, 0.215, 0.31, 0.405, 0.5, 0.595, 0.69, 0.785, 0.88]:  # side edge 10 row 2
        B.rect(PTS[10],PTS[11],t,1.1,9.6,12.6)
    for t in [0.12, 0.215, 0.31, 0.405, 0.5, 0.595, 0.69, 0.785, 0.88]:  # side edge 10 row 3
        B.rect(PTS[10],PTS[11],t,1.1,14.0,16.8)
    for t in [0.12, 0.183, 0.247, 0.31, 0.373, 0.437, 0.5, 0.563, 0.627, 0.69, 0.753, 0.817, 0.88]:  # rear edge 0 row 1, inferred plain
        B.rect(PTS[0],PTS[1],t,1.1,5.2,8.2)
    for t in [0.12, 0.183, 0.247, 0.31, 0.373, 0.437, 0.5, 0.563, 0.627, 0.69, 0.753, 0.817, 0.88]:  # rear edge 0 row 2, inferred plain
        B.rect(PTS[0],PTS[1],t,1.1,9.6,12.6)
    for t in [0.12, 0.183, 0.247, 0.31, 0.373, 0.437, 0.5, 0.563, 0.627, 0.69, 0.753, 0.817, 0.88]:  # rear edge 0 row 3, inferred plain
        B.rect(PTS[0],PTS[1],t,1.1,14.0,16.8)
    B.roof_quad("roof",([-35.2, 5.66],4.6),([5.85, -31.26],4.6),([4.65, -32.6],4.25),([-36.4, 4.32],4.25))  # platform/entrance canopy
    B.column(-33.02,1.48,0,4.3,r=0.11)
    B.column(-24.40,-6.27,0,4.3,r=0.11)
    B.column(-15.78,-14.03,0,4.3,r=0.11)
    B.column(-7.16,-21.78,0,4.3,r=0.11)
    B.column(1.46,-29.53,0,4.3,r=0.11)
    # --- materials + refinement: foundation, cornice, bands, steps ---
    for i in range(len(PTS)):
        B.strip(PTS[i],PTS[(i+1)%len(PTS)],0,0.55,"trim",0.045)  # foundation/water table
        B.strip(PTS[i],PTS[(i+1)%len(PTS)],EAVE-0.38,EAVE,"trim",0.07)  # cornice/frieze
    for i in range(len(PTS)): B.strip(PTS[i],PTS[(i+1)%len(PTS)],4.7,4.92,"trim",0.06)  # belt/string course
    for i in range(len(PTS)): B.strip(PTS[i],PTS[(i+1)%len(PTS)],13.3,13.520000000000001,"trim",0.06)  # belt/string course
    B.steps(PTS[2],PTS[3],0.5,w=2.4,top=0.55,n=3)  # entrance steps
    B.strip(PTS[2],PTS[3],17.0,17.65,"trim",0.09)  # signage/frieze band, lettering not fabricated
    # --- judge fix (round 5): bay pilasters missing; added pilasters, hotel grid unchanged. ---
    B.g.box("trim",[-32.74,8.75,-3.44],[0.34,17.5,0.34])  # bay-division pilaster
    B.g.box("trim",[-30.32,8.75,-1.27],[0.34,17.5,0.34])  # bay-division pilaster
    B.g.box("trim",[-27.93,8.75,0.87],[0.34,17.5,0.34])  # bay-division pilaster
    B.g.box("trim",[-25.51,8.75,3.05],[0.34,17.5,0.34])  # bay-division pilaster
    B.g.box("trim",[-23.09,8.75,5.23],[0.34,17.5,0.34])  # bay-division pilaster
    B.g.box("trim",[-20.71,8.75,7.37],[0.34,17.5,0.34])  # bay-division pilaster
    B.g.box("trim",[-18.29,8.75,9.55],[0.34,17.5,0.34])  # bay-division pilaster
    B.g.box("trim",[-15.87,8.75,11.73],[0.34,17.5,0.34])  # bay-division pilaster
    B.g.box("trim",[-13.48,8.75,13.87],[0.34,17.5,0.34])  # bay-division pilaster
    B.g.box("trim",[-11.06,8.75,16.05],[0.34,17.5,0.34])  # bay-division pilaster
    B.g.box("trim",[-8.64,8.75,18.23],[0.34,17.5,0.34])  # bay-division pilaster
    B.g.box("trim",[-6.26,8.75,20.37],[0.34,17.5,0.34])  # bay-division pilaster
    B.g.box("trim",[-3.84,8.75,22.55],[0.34,17.5,0.34])  # bay-division pilaster
    B.g.box("trim",[-1.42,8.75,24.73],[0.34,17.5,0.34])  # bay-division pilaster
    B.g.box("trim",[0.97,8.75,26.87],[0.34,17.5,0.34])  # bay-division pilaster
    B.g.box("trim",[3.39,8.75,29.04],[0.34,17.5,0.34])  # bay-division pilaster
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
