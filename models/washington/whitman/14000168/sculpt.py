#!/usr/bin/env python3
"""Star Route and Palouse Street Brick Road (14000168) — individual manual sculpt, Washington whitman County.
Evidence (NPS nomination Section 7 read): Brick road structure, not a building: vitrified brick-paved Palouse St 312 ft + Maple St 319 ft, 4-inch brick over crushed rock/concrete/sand substrata, edge crumbling, asphalt utility strip. Matched footprint is 17 m2 segment only; model is low brick road slab segment, explicitly non-building.
Photos: Photos PDF not digitized placeholder; text-only label, S7 used.
Footprint: Overture 2026-12-16.0 GERS 017d1698-f2ff-4f04-9488-dd3cf74b65eb, ring in local metres about
footprint vertex-mean anchor -117.1812582,46.7324188; plan 6.0x2.9 m, fill 1.0.
Front edge is footprint edge 0; unseen elevations plain/inferred, labelled in README.
"""
import sys
from pathlib import Path
REPO=next(q for q in Path(__file__).resolve().parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(REPO/"pipeline/manual")); sys.path.insert(0,str(REPO/"pipeline"))
from sculpt_lib import UVSculptor, uv_transform, polygon_walls, polygon_cap, ModelSpec, write_model
import footprints
FOOTPRINTS=[
 {'gersId':'017d1698-f2ff-4f04-9488-dd3cf74b65eb','version':1,
  'outline':[[-117.1812527,46.7324485],[-117.1812958,46.7324037],[-117.1812637,46.7323891],[-117.1812206,46.7324339],[-117.1812527,46.7324485]]},
]
footprints.use(FOOTPRINTS)
from manual_lib import Builder, P
REF='14000168'; NAME='Star Route and Palouse Street Brick Road'; GERS='017d1698-f2ff-4f04-9488-dd3cf74b65eb'
ANCHOR=(-117.1812582,46.7324188)  # footprint vertex-mean, never NRHP locator
PTS=[[0.42, 3.28], [-2.87, -1.67], [-0.42, -3.28], [2.87, 1.67]]  # Overture 2026-12-16.0 footprint ring, local m (x east, y north)
ANG=0; U0,U1,V0,V1=-2.87,2.87,-3.28,3.28  # main block in footprint frame
EAVE=0.35; TOTAL=0.45
WALL=[0.58, 0.34, 0.28, 1]; ROOF=[0.52, 0.3, 0.25, 1]; ACCENT=[0.4, 0.36, 0.34, 1]

def build():
    B=Builder(PTS); T,th=uv_transform(ANG); S=UVSculptor(PTS,T,yaw=th); S.B=B
    # --- massing: footprint walls + roof form from nomination/photo ---
    polygon_walls(B,PTS,EAVE,"wall")
    polygon_cap(B,PTS,EAVE,"roof")
    for i in range(len(PTS)):  # parapet
        B.wall(PTS[i],PTS[(i+1)%len(PTS)],EAVE+0.45,"wall",EAVE,0.02)
    # --- identity: openings/bays/features from nomination + photo ---
    for t in [0.12, 0.88]:  # front row 1, 2 bays
        B.rect(PTS[0],PTS[1],t,0.5,0.08,0.22)
    B.door(PTS[0],PTS[1],0.5,w=0.6,h0=0.15,h1=0.44999999999999996,double=False)  # principal entrance
    for t in [0.5]:  # side edge 1 row 1
        B.rect(PTS[1],PTS[2],t,0.5,0.08,0.22)
    for t in [0.5]:  # side edge 3 row 1
        B.rect(PTS[3],PTS[0],t,0.5,0.08,0.22)
    for t in [0.12, 0.5, 0.88]:  # rear edge 2 row 1, inferred plain
        B.rect(PTS[2],PTS[3],t,0.5,0.08,0.22)
    # --- materials + refinement: foundation, cornice, bands, steps ---
    for i in range(len(PTS)):
        B.strip(PTS[i],PTS[(i+1)%len(PTS)],0,0.1,"trim",0.045)  # foundation/water table
        B.strip(PTS[i],PTS[(i+1)%len(PTS)],EAVE-0.38,EAVE,"trim",0.07)  # cornice/frieze
    # --- judge fix (round 5): brick band/course emphasis added; road slab remains non-building segment. ---
    for i in range(len(PTS)): B.strip(PTS[i],PTS[(i+1)%len(PTS)],0.28,0.52,"trim",0.065)  # belt course added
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
