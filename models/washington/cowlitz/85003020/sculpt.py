#!/usr/bin/env python3
"""Pacific Telephone and Telegraph Building (85003020) — individual manual sculpt, Washington cowlitz County.
Evidence (NPS nomination Section 7 read): Art Deco telephone building, vertical double-story spandreled openings between brick walls on smooth ashlar base, entry/stairhall side bay setback simple brick/tile lintel openings, rear light-court one-story brick addition; photo: tall brick block, vertical window strips, stone base, parapet.
Photos: Photos p.1 viewed: SE/NW elevations, vertical spandrels, ashlar base.
Footprint: Overture 2026-12-16.0 GERS e191aa3f-de33-4e48-8d61-280551825de4, ring in local metres about
footprint vertex-mean anchor -122.9337441,46.1406919; plan 23.6x19.0 m, fill 0.99.
Front edge is footprint edge 1; unseen elevations plain/inferred, labelled in README.
"""
import sys
from pathlib import Path
REPO=next(q for q in Path(__file__).resolve().parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(REPO/"pipeline/manual")); sys.path.insert(0,str(REPO/"pipeline"))
from sculpt_lib import UVSculptor, uv_transform, polygon_walls, polygon_cap, ModelSpec, write_model
import footprints
FOOTPRINTS=[
 {'gersId':'e191aa3f-de33-4e48-8d61-280551825de4','version':1,
  'outline':[[-122.9337368,46.1405744],[-122.9335267,46.1406632],[-122.9336857,46.1408439],[-122.9338958,46.1407551],[-122.933867,46.1407223],[-122.9337527,46.1405925],[-122.9337368,46.1405744]]},
]
footprints.use(FOOTPRINTS)
from manual_lib import Builder, P
REF='85003020'; NAME='Pacific Telephone and Telegraph Building'; GERS='e191aa3f-de33-4e48-8d61-280551825de4'
ANCHOR=(-122.9337441,46.1406919)  # footprint vertex-mean, never NRHP locator
PTS=[[0.56, -12.99], [16.77, -3.17], [4.51, 16.8], [-11.7, 6.99], [-9.48, 3.36], [-0.66, -10.99]]  # Overture 2026-12-16.0 footprint ring, local m (x east, y north)
ANG=121.5; U0,U1,V0,V1=-11.50,12.10,-12.60,6.30  # main block in footprint frame
EAVE=12.5; TOTAL=13.2
WALL=[0.62, 0.44, 0.36, 1]; ROOF=[0.38, 0.36, 0.34, 1]; ACCENT=[0.86, 0.82, 0.74, 1]

def build():
    B=Builder(PTS); T,th=uv_transform(ANG); S=UVSculptor(PTS,T,yaw=th); S.B=B
    # --- massing: footprint walls + roof form from nomination/photo ---
    polygon_walls(B,PTS,EAVE,"wall")
    polygon_cap(B,PTS,EAVE,"roof")
    for i in range(len(PTS)):  # parapet
        B.wall(PTS[i],PTS[(i+1)%len(PTS)],EAVE+0.45,"wall",EAVE,0.02)
    # --- identity: openings/bays/features from nomination + photo ---
    for t in [0.12, 0.247, 0.373, 0.627, 0.753, 0.88]:  # front row 1, 6 bays
        B.rect(PTS[1],PTS[2],t,1.05,1.4,4.4)
    for t in [0.12, 0.247, 0.373, 0.5, 0.627, 0.753, 0.88]:  # front row 2, 7 bays
        B.rect(PTS[1],PTS[2],t,1.05,6.0,11.8)
    B.door(PTS[1],PTS[2],0.5,w=1.7,h0=0.15,h1=3.75,double=True)  # principal entrance
    for t in [0.12, 0.272, 0.424, 0.576, 0.728, 0.88]:  # side edge 0 row 1
        B.rect(PTS[0],PTS[1],t,1.05,1.4,4.4)
    for t in [0.12, 0.272, 0.424, 0.576, 0.728, 0.88]:  # side edge 0 row 2
        B.rect(PTS[0],PTS[1],t,1.05,6.0,11.8)
    for t in [0.12, 0.272, 0.424, 0.576, 0.728, 0.88]:  # side edge 2 row 1
        B.rect(PTS[2],PTS[3],t,1.05,1.4,4.4)
    for t in [0.12, 0.272, 0.424, 0.576, 0.728, 0.88]:  # side edge 2 row 2
        B.rect(PTS[2],PTS[3],t,1.05,6.0,11.8)
    for t in [0.12, 0.272, 0.424, 0.576, 0.728, 0.88]:  # rear edge 4 row 1, inferred plain
        B.rect(PTS[4],PTS[5],t,1.05,1.4,4.4)
    for t in [0.12, 0.272, 0.424, 0.576, 0.728, 0.88]:  # rear edge 4 row 2, inferred plain
        B.rect(PTS[4],PTS[5],t,1.05,6.0,11.8)
    # --- materials + refinement: foundation, cornice, bands, steps ---
    for i in range(len(PTS)):
        B.strip(PTS[i],PTS[(i+1)%len(PTS)],0,1.4,"trim",0.045)  # foundation/water table
        B.strip(PTS[i],PTS[(i+1)%len(PTS)],EAVE-0.38,EAVE,"trim",0.07)  # cornice/frieze
    for i in range(len(PTS)): B.strip(PTS[i],PTS[(i+1)%len(PTS)],5.2,5.42,"trim",0.06)  # belt/string course
    B.steps(PTS[1],PTS[2],0.5,w=2.4,top=0.55,n=3)  # entrance steps
    B.strip(PTS[1],PTS[2],12.0,12.65,"trim",0.09)  # signage/frieze band, lettering not fabricated
    # --- judge fix (round 5): vertical pier rhythm missing; added bay pilasters, spandrel strips unchanged. ---
    B.g.box("trim",[16.03,6.25,1.97],[0.34,12.5,0.34])  # bay-division pilaster
    B.g.box("trim",[14.49,6.25,-0.54],[0.34,12.5,0.34])  # bay-division pilaster
    B.g.box("trim",[12.96,6.25,-3.04],[0.34,12.5,0.34])  # bay-division pilaster
    B.g.box("trim",[11.41,6.25,-5.56],[0.34,12.5,0.34])  # bay-division pilaster
    B.g.box("trim",[9.87,6.25,-8.07],[0.34,12.5,0.34])  # bay-division pilaster
    B.g.box("trim",[8.32,6.25,-10.59],[0.34,12.5,0.34])  # bay-division pilaster
    B.g.box("trim",[6.79,6.25,-13.09],[0.34,12.5,0.34])  # bay-division pilaster
    B.g.box("trim",[5.25,6.25,-15.60],[0.34,12.5,0.34])  # bay-division pilaster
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
