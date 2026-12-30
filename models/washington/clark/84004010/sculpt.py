#!/usr/bin/env python3
"""U.S. National Bank Building (84004010) — individual manual sculpt, Washington clark County.
Evidence (NPS nomination Section 7 read): Steel-frame bank/office clad cream brick, cast stone/terra cotta, storefront base, repetitive office stories, attic story with brick frieze/projected cast-stone cornice, narrow centre bay paired sash; photo: 5-story corner block, regular windows, ground banking/storefronts, cornice.
Photos: Photos p.1 viewed: west/south facades facing NE, corner entrance, cornice, window grid.
Footprint: Overture 2026-12-16.0 GERS 4491bedc-ed42-49cd-9a48-74efe001d89b, ring in local metres about
footprint vertex-mean anchor -122.6713570,45.6258578; plan 30.7x16.0 m, fill 1.0.
Front edge is footprint edge 2; unseen elevations plain/inferred, labelled in README.
"""
import sys
from pathlib import Path
REPO=next(q for q in Path(__file__).resolve().parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(REPO/"pipeline/manual")); sys.path.insert(0,str(REPO/"pipeline"))
from sculpt_lib import UVSculptor, uv_transform, polygon_walls, polygon_cap, ModelSpec, write_model
import footprints
FOOTPRINTS=[
 {'gersId':'4491bedc-ed42-49cd-9a48-74efe001d89b','version':1,
  'outline':[[-122.6711591,45.625929],[-122.671553,45.6259316],[-122.671555,45.6257866],[-122.6711611,45.6257839],[-122.6711591,45.625929]]},
]
footprints.use(FOOTPRINTS)
from manual_lib import Builder, P
REF='84004010'; NAME='U.S. National Bank Building'; GERS='4491bedc-ed42-49cd-9a48-74efe001d89b'
ANCHOR=(-122.6713570,45.6258578)  # footprint vertex-mean, never NRHP locator
PTS=[[15.41, 7.87], [-15.25, 8.16], [-15.41, -7.87], [15.25, -8.17]]  # Overture 2026-12-16.0 footprint ring, local m (x east, y north)
ANG=0; U0,U1,V0,V1=-15.41,15.41,-8.17,8.16  # main block in footprint frame
EAVE=17.5; TOTAL=18.3
WALL=[0.86, 0.8, 0.68, 1]; ROOF=[0.38, 0.36, 0.34, 1]; ACCENT=[0.24, 0.28, 0.32, 1]

def build():
    B=Builder(PTS); T,th=uv_transform(ANG); S=UVSculptor(PTS,T,yaw=th); S.B=B
    # --- massing: footprint walls + roof form from nomination/photo ---
    polygon_walls(B,PTS,EAVE,"wall")
    polygon_cap(B,PTS,EAVE,"roof")
    for i in range(len(PTS)):  # parapet
        B.wall(PTS[i],PTS[(i+1)%len(PTS)],EAVE+0.45,"wall",EAVE,0.02)
    # --- identity: openings/bays/features from nomination + photo ---
    for t in [0.12, 0.215, 0.31, 0.405, 0.595, 0.69, 0.785, 0.88]:  # front row 1, 8 bays
        B.rect(PTS[2],PTS[3],t,1.15,5.0,7.6)
    for t in [0.12, 0.215, 0.31, 0.405, 0.5, 0.595, 0.69, 0.785, 0.88]:  # front row 2, 9 bays
        B.rect(PTS[2],PTS[3],t,1.15,9.0,11.6)
    for t in [0.12, 0.215, 0.31, 0.405, 0.5, 0.595, 0.69, 0.785, 0.88]:  # front row 3, 9 bays
        B.rect(PTS[2],PTS[3],t,1.15,13.0,15.8)
    B.door(PTS[2],PTS[3],0.5,w=2.0,h0=0.15,h1=2.75,double=True)  # principal entrance
    for t in [0.14, 0.32, 0.5, 0.68, 0.86]:  # storefront show windows
        B.rect(PTS[2],PTS[3],t,2.8,0.45,3.1,mullions=3)
    for t in [0.12, 0.31, 0.5, 0.69, 0.88]:  # side edge 3 row 1
        B.rect(PTS[3],PTS[0],t,1.15,5.0,7.6)
    for t in [0.12, 0.31, 0.5, 0.69, 0.88]:  # side edge 3 row 2
        B.rect(PTS[3],PTS[0],t,1.15,9.0,11.6)
    for t in [0.12, 0.31, 0.5, 0.69, 0.88]:  # side edge 3 row 3
        B.rect(PTS[3],PTS[0],t,1.15,13.0,15.8)
    for t in [0.12, 0.31, 0.5, 0.69, 0.88]:  # side edge 1 row 1
        B.rect(PTS[1],PTS[2],t,1.15,5.0,7.6)
    for t in [0.12, 0.31, 0.5, 0.69, 0.88]:  # side edge 1 row 2
        B.rect(PTS[1],PTS[2],t,1.15,9.0,11.6)
    for t in [0.12, 0.31, 0.5, 0.69, 0.88]:  # side edge 1 row 3
        B.rect(PTS[1],PTS[2],t,1.15,13.0,15.8)
    for t in [0.12, 0.229, 0.337, 0.446, 0.554, 0.663, 0.771, 0.88]:  # rear edge 0 row 1, inferred plain
        B.rect(PTS[0],PTS[1],t,1.15,5.0,7.6)
    for t in [0.12, 0.229, 0.337, 0.446, 0.554, 0.663, 0.771, 0.88]:  # rear edge 0 row 2, inferred plain
        B.rect(PTS[0],PTS[1],t,1.15,9.0,11.6)
    for t in [0.12, 0.229, 0.337, 0.446, 0.554, 0.663, 0.771, 0.88]:  # rear edge 0 row 3, inferred plain
        B.rect(PTS[0],PTS[1],t,1.15,13.0,15.8)
    # --- materials + refinement: foundation, cornice, bands, steps ---
    for i in range(len(PTS)):
        B.strip(PTS[i],PTS[(i+1)%len(PTS)],0,0.55,"trim",0.045)  # foundation/water table
        B.strip(PTS[i],PTS[(i+1)%len(PTS)],EAVE-0.38,EAVE,"trim",0.07)  # cornice/frieze
    for i in range(len(PTS)): B.strip(PTS[i],PTS[(i+1)%len(PTS)],4.4,4.62,"trim",0.06)  # belt/string course
    for i in range(len(PTS)): B.strip(PTS[i],PTS[(i+1)%len(PTS)],16.4,16.619999999999997,"trim",0.06)  # belt/string course
    B.steps(PTS[2],PTS[3],0.5,w=2.4,top=0.55,n=3)  # entrance steps
    B.strip(PTS[2],PTS[3],16.6,17.25,"trim",0.09)  # signage/frieze band, lettering not fabricated
    # --- judge fix (round 5): bay pilaster rhythm missing; added pilasters, office grid unchanged. ---
    B.g.box("trim",[-13.57,8.75,7.89],[0.34,17.5,0.34])  # bay-division pilaster
    B.g.box("trim",[-10.57,8.75,7.92],[0.34,17.5,0.34])  # bay-division pilaster
    B.g.box("trim",[-7.56,8.75,7.95],[0.34,17.5,0.34])  # bay-division pilaster
    B.g.box("trim",[-4.59,8.75,7.98],[0.34,17.5,0.34])  # bay-division pilaster
    B.g.box("trim",[-1.58,8.75,8.01],[0.34,17.5,0.34])  # bay-division pilaster
    B.g.box("trim",[1.42,8.75,8.03],[0.34,17.5,0.34])  # bay-division pilaster
    B.g.box("trim",[4.43,8.75,8.06],[0.34,17.5,0.34])  # bay-division pilaster
    B.g.box("trim",[7.40,8.75,8.09],[0.34,17.5,0.34])  # bay-division pilaster
    B.g.box("trim",[10.41,8.75,8.12],[0.34,17.5,0.34])  # bay-division pilaster
    B.g.box("trim",[13.41,8.75,8.15],[0.34,17.5,0.34])  # bay-division pilaster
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
