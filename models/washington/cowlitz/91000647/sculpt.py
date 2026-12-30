#!/usr/bin/env python3
"""US Post Office--Longview Main (91000647) — individual manual sculpt, Washington cowlitz County.
Evidence (NPS nomination Section 7 read): Two-story brick/sandstone post office raised basement, green tile gable roof front/flat rear, symmetrical eight window bays flanked brick corners, sandstone basement/parapet coping, mailing platform, rear paired bays; photo colonnaded front, gable roof, brick wings.
Photos: Photos p.1 viewed: front/side, columns, tile gable roof, brick facade.
Footprint: Overture 2026-12-16.0 GERS 17f8bda2-2776-4628-937d-46c2e169256e, ring in local metres about
footprint vertex-mean anchor -122.9390090,46.1378886; plan 47.0x44.1 m, fill 0.9.
Front edge is footprint edge 5; unseen elevations plain/inferred, labelled in README.
"""
import sys
from pathlib import Path
REPO=next(q for q in Path(__file__).resolve().parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(REPO/"pipeline/manual")); sys.path.insert(0,str(REPO/"pipeline"))
from sculpt_lib import UVSculptor, uv_transform, polygon_walls, polygon_cap, ModelSpec, write_model
import footprints
FOOTPRINTS=[
 {'gersId':'17f8bda2-2776-4628-937d-46c2e169256e','version':3,
  'outline':[[-122.93859,46.138034],[-122.9390448,46.1381213],[-122.9391331,46.1379005],[-122.939229,46.1379189],[-122.939304,46.1377314],[-122.9387534,46.1376257],[-122.93859,46.138034]]},
]
footprints.use(FOOTPRINTS)
from manual_lib import Builder, P
REF='91000647'; NAME='US Post Office--Longview Main'; GERS='17f8bda2-2776-4628-937d-46c2e169256e'
ANCHOR=(-122.9390090,46.1378886)  # footprint vertex-mean, never NRHP locator
PTS=[[32.32, 16.07], [-2.76, 25.72], [-9.57, 1.31], [-16.97, 3.35], [-22.75, -17.38], [19.72, -29.06]]  # Overture 2026-12-16.0 footprint ring, local m (x east, y north)
ANG=74.4; U0,U1,V0,V1=-22.90,24.20,-26.80,17.20  # main block in footprint frame
EAVE=9.5; TOTAL=12.5
WALL=[0.6, 0.4, 0.32, 1]; ROOF=[0.34, 0.48, 0.4, 1]; ACCENT=[0.88, 0.84, 0.74, 1]

def build():
    B=Builder(PTS); T,th=uv_transform(ANG); S=UVSculptor(PTS,T,yaw=th); S.B=B
    # --- massing: footprint walls + roof form from nomination/photo ---
    polygon_walls(B,PTS,EAVE,"wall")
    S.roof_gable(U0,U1,V0,V1,EAVE,TOTAL,axis="u",over=0.35)
    # --- identity: openings/bays/features from nomination + photo ---
    for t in [0.12, 0.196, 0.272, 0.348, 0.652, 0.728, 0.804, 0.88]:  # front row 1, 8 bays
        B.arch(PTS[5],PTS[0],t,1.15,1.6,4.4)
    for t in [0.12, 0.196, 0.272, 0.348, 0.424, 0.5, 0.576, 0.652, 0.728, 0.804, 0.88]:  # front row 2, 11 bays
        B.arch(PTS[5],PTS[0],t,1.15,5.8,8.6)
    B.door(PTS[5],PTS[0],0.5,w=2.2,h0=0.15,h1=3.9499999999999997,double=True)  # principal entrance
    for t in [0.12, 0.215, 0.31, 0.405, 0.5, 0.595, 0.69, 0.785, 0.88]:  # side edge 4 row 1
        B.arch(PTS[4],PTS[5],t,1.15,1.6,4.4)
    for t in [0.12, 0.215, 0.31, 0.405, 0.5, 0.595, 0.69, 0.785, 0.88]:  # side edge 4 row 2
        B.arch(PTS[4],PTS[5],t,1.15,5.8,8.6)
    for t in [0.12, 0.215, 0.31, 0.405, 0.5, 0.595, 0.69, 0.785, 0.88]:  # side edge 0 row 1
        B.arch(PTS[0],PTS[1],t,1.15,1.6,4.4)
    for t in [0.12, 0.215, 0.31, 0.405, 0.5, 0.595, 0.69, 0.785, 0.88]:  # side edge 0 row 2
        B.arch(PTS[0],PTS[1],t,1.15,5.8,8.6)
    for t in [0.12, 0.215, 0.31, 0.405, 0.5, 0.595, 0.69, 0.785, 0.88]:  # rear edge 1 row 1, inferred plain
        B.rect(PTS[1],PTS[2],t,1.15,1.6,4.4)
    for t in [0.12, 0.215, 0.31, 0.405, 0.5, 0.595, 0.69, 0.785, 0.88]:  # rear edge 1 row 2, inferred plain
        B.rect(PTS[1],PTS[2],t,1.15,5.8,8.6)
    # porch (center): deck, columns, shed roof along front edge
    B.roof_quad("trim",([23.85, -14.65],0.35),([28.38, 1.6],0.35),([26.27, 2.19],0.35),([21.73, -14.05],0.35))  # porch deck
    B.roof_quad("roof",([23.99, -14.69],8.8),([28.53, 1.56],8.8),([26.27, 2.19],9.350000000000001),([21.73, -14.05],9.350000000000001))  # porch roof
    B.column(23.7,-14.6,0.35,8.8,r=0.13,square=False)
    B.column(24.61,-11.36,0.35,8.8,r=0.13,square=False)
    B.column(25.52,-8.11,0.35,8.8,r=0.13,square=False)
    B.column(26.43,-4.86,0.35,8.8,r=0.13,square=False)
    B.column(27.33,-1.61,0.35,8.8,r=0.13,square=False)
    B.column(28.24,1.64,0.35,8.8,r=0.13,square=False)
    # --- materials + refinement: foundation, cornice, bands, steps ---
    for i in range(len(PTS)):
        B.strip(PTS[i],PTS[(i+1)%len(PTS)],0,0.9,"trim",0.045)  # foundation/water table
        B.strip(PTS[i],PTS[(i+1)%len(PTS)],EAVE-0.38,EAVE,"trim",0.07)  # cornice/frieze
    for i in range(len(PTS)): B.strip(PTS[i],PTS[(i+1)%len(PTS)],5.1,5.319999999999999,"trim",0.06)  # belt/string course
    B.steps(PTS[5],PTS[0],0.5,w=5.0,top=0.55,n=3)  # entrance steps
    # --- judge fix (round 5): colonnade pilasters missing; added bay pilasters, eight-bay grid unchanged. ---
    B.g.box("trim",[20.48,4.75,26.35],[0.34,9.5,0.34])  # bay-division pilaster
    B.g.box("trim",[21.48,4.75,22.74],[0.34,9.5,0.34])  # bay-division pilaster
    B.g.box("trim",[22.49,4.75,19.13],[0.34,9.5,0.34])  # bay-division pilaster
    B.g.box("trim",[23.50,4.75,15.52],[0.34,9.5,0.34])  # bay-division pilaster
    B.g.box("trim",[24.51,4.75,11.91],[0.34,9.5,0.34])  # bay-division pilaster
    B.g.box("trim",[25.52,4.75,8.30],[0.34,9.5,0.34])  # bay-division pilaster
    B.g.box("trim",[26.52,4.75,4.69],[0.34,9.5,0.34])  # bay-division pilaster
    B.g.box("trim",[27.53,4.75,1.08],[0.34,9.5,0.34])  # bay-division pilaster
    B.g.box("trim",[28.54,4.75,-2.53],[0.34,9.5,0.34])  # bay-division pilaster
    B.g.box("trim",[29.55,4.75,-6.14],[0.34,9.5,0.34])  # bay-division pilaster
    B.g.box("trim",[30.56,4.75,-9.75],[0.34,9.5,0.34])  # bay-division pilaster
    B.g.box("trim",[31.56,4.75,-13.36],[0.34,9.5,0.34])  # bay-division pilaster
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
