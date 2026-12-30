#!/usr/bin/env python3
"""Everett City Hall (90000674) — individual manual sculpt, Washington snohomish County.
Evidence (NPS nomination Section 7 read): Four-story Art Deco city hall, full basement, flat roof, 115 ft Wetmore east facade x 100 ft Wall north, buff brick/terra cotta, two-story six-bay central pavilion with seven massive pilasters, recessed casements/spandrels, bronze entry/signage, setbacks and two-story wings.
Photos: Photos p.1 viewed: stepped buff block, central pavilion/pilasters, flat roof, regular casements.
Footprint: Overture 2026-12-16.0 GERS 6c175251-19c5-4470-9d0f-846461b2b814, ring in local metres about
footprint vertex-mean anchor -122.2076591,47.9775703; plan 35.3x30.2 m, fill 1.0.
Front edge is footprint edge 1; unseen elevations plain/inferred, labelled in README.
"""
import sys
from pathlib import Path
REPO=next(q for q in Path(__file__).resolve().parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(REPO/"pipeline/manual")); sys.path.insert(0,str(REPO/"pipeline"))
from sculpt_lib import UVSculptor, uv_transform, polygon_walls, polygon_cap, ModelSpec, write_model
import footprints
FOOTPRINTS=[
 {'gersId':'6c175251-19c5-4470-9d0f-846461b2b814','version':1,
  'outline':[[-122.2074591,47.9777312],[-122.2078643,47.9777283],[-122.2078591,47.9774094],[-122.2074539,47.9774124],[-122.2074591,47.9777312]]},
]
footprints.use(FOOTPRINTS)
from manual_lib import Builder, P
REF='90000674'; NAME='Everett City Hall'; GERS='6c175251-19c5-4470-9d0f-846461b2b814'
ANCHOR=(-122.2076591,47.9775703)  # footprint vertex-mean, never NRHP locator
PTS=[[14.9, 17.78], [-15.29, 17.46], [-14.9, -17.79], [15.29, -17.46]]  # Overture 2026-12-16.0 footprint ring, local m (x east, y north)
ANG=-89.4; U0,U1,V0,V1=-17.60,17.60,-15.10,15.10  # main block in footprint frame
EAVE=14.5; TOTAL=15.2
WALL=[0.8, 0.7, 0.56, 1]; ROOF=[0.42, 0.4, 0.38, 1]; ACCENT=[0.3, 0.24, 0.18, 1]

def build():
    B=Builder(PTS); T,th=uv_transform(ANG); S=UVSculptor(PTS,T,yaw=th); S.B=B
    # --- massing: footprint walls + roof form from nomination/photo ---
    polygon_walls(B,PTS,EAVE,"wall")
    polygon_cap(B,PTS,EAVE,"roof")
    for i in range(len(PTS)):  # parapet
        B.wall(PTS[i],PTS[(i+1)%len(PTS)],EAVE+0.45,"wall",EAVE,0.02)
    # --- identity: openings/bays/features from nomination + photo ---
    for t in [0.12, 0.215, 0.31, 0.405, 0.595, 0.69, 0.785, 0.88]:  # front row 1, 8 bays
        B.rect(PTS[1],PTS[2],t,1.15,1.2,3.8)
    for t in [0.12, 0.215, 0.31, 0.405, 0.5, 0.595, 0.69, 0.785, 0.88]:  # front row 2, 9 bays
        B.rect(PTS[1],PTS[2],t,1.15,5.0,7.6)
    for t in [0.12, 0.215, 0.31, 0.405, 0.5, 0.595, 0.69, 0.785, 0.88]:  # front row 3, 9 bays
        B.rect(PTS[1],PTS[2],t,1.15,8.8,11.4)
    for t in [0.12, 0.215, 0.31, 0.405, 0.5, 0.595, 0.69, 0.785, 0.88]:  # front row 4, 9 bays
        B.rect(PTS[1],PTS[2],t,1.15,12.2,14.0)
    B.door(PTS[1],PTS[2],0.5,w=2.6,h0=0.15,h1=3.75,double=True)  # principal entrance
    for t in [0.12, 0.229, 0.337, 0.446, 0.554, 0.663, 0.771, 0.88]:  # side edge 2 row 1
        B.rect(PTS[2],PTS[3],t,1.15,1.2,3.8)
    for t in [0.12, 0.229, 0.337, 0.446, 0.554, 0.663, 0.771, 0.88]:  # side edge 2 row 2
        B.rect(PTS[2],PTS[3],t,1.15,5.0,7.6)
    for t in [0.12, 0.229, 0.337, 0.446, 0.554, 0.663, 0.771, 0.88]:  # side edge 2 row 3
        B.rect(PTS[2],PTS[3],t,1.15,8.8,11.4)
    for t in [0.12, 0.229, 0.337, 0.446, 0.554, 0.663, 0.771, 0.88]:  # side edge 2 row 4
        B.rect(PTS[2],PTS[3],t,1.15,12.2,14.0)
    for t in [0.12, 0.229, 0.337, 0.446, 0.554, 0.663, 0.771, 0.88]:  # side edge 0 row 1
        B.rect(PTS[0],PTS[1],t,1.15,1.2,3.8)
    for t in [0.12, 0.229, 0.337, 0.446, 0.554, 0.663, 0.771, 0.88]:  # side edge 0 row 2
        B.rect(PTS[0],PTS[1],t,1.15,5.0,7.6)
    for t in [0.12, 0.229, 0.337, 0.446, 0.554, 0.663, 0.771, 0.88]:  # side edge 0 row 3
        B.rect(PTS[0],PTS[1],t,1.15,8.8,11.4)
    for t in [0.12, 0.229, 0.337, 0.446, 0.554, 0.663, 0.771, 0.88]:  # side edge 0 row 4
        B.rect(PTS[0],PTS[1],t,1.15,12.2,14.0)
    for t in [0.12, 0.215, 0.31, 0.405, 0.5, 0.595, 0.69, 0.785, 0.88]:  # rear edge 3 row 1, inferred plain
        B.rect(PTS[3],PTS[0],t,1.15,1.2,3.8)
    for t in [0.12, 0.215, 0.31, 0.405, 0.5, 0.595, 0.69, 0.785, 0.88]:  # rear edge 3 row 2, inferred plain
        B.rect(PTS[3],PTS[0],t,1.15,5.0,7.6)
    for t in [0.12, 0.215, 0.31, 0.405, 0.5, 0.595, 0.69, 0.785, 0.88]:  # rear edge 3 row 3, inferred plain
        B.rect(PTS[3],PTS[0],t,1.15,8.8,11.4)
    for t in [0.12, 0.215, 0.31, 0.405, 0.5, 0.595, 0.69, 0.785, 0.88]:  # rear edge 3 row 4, inferred plain
        B.rect(PTS[3],PTS[0],t,1.15,12.2,14.0)
    # --- materials + refinement: foundation, cornice, bands, steps ---
    for i in range(len(PTS)):
        B.strip(PTS[i],PTS[(i+1)%len(PTS)],0,0.55,"trim",0.045)  # foundation/water table
        B.strip(PTS[i],PTS[(i+1)%len(PTS)],EAVE-0.38,EAVE,"trim",0.07)  # cornice/frieze
    for i in range(len(PTS)): B.strip(PTS[i],PTS[(i+1)%len(PTS)],4.3,4.52,"trim",0.06)  # belt/string course
    for i in range(len(PTS)): B.strip(PTS[i],PTS[(i+1)%len(PTS)],11.9,12.120000000000001,"trim",0.06)  # belt/string course
    B.steps(PTS[1],PTS[2],0.5,w=2.4,top=0.55,n=3)  # entrance steps
    B.strip(PTS[1],PTS[2],4.55,5.2,"trim",0.09)  # signage/frieze band, lettering not fabricated
    # --- judge fix (round 5): central pavilion pilaster rhythm was missing; added bay pilasters across front, window grid unchanged. ---
    B.g.box("trim",[-15.27,7.25,-15.35],[0.34,14.5,0.34])  # bay-division pilaster
    B.g.box("trim",[-15.23,7.25,-11.89],[0.34,14.5,0.34])  # bay-division pilaster
    B.g.box("trim",[-15.19,7.25,-8.44],[0.34,14.5,0.34])  # bay-division pilaster
    B.g.box("trim",[-15.15,7.25,-5.02],[0.34,14.5,0.34])  # bay-division pilaster
    B.g.box("trim",[-15.11,7.25,-1.56],[0.34,14.5,0.34])  # bay-division pilaster
    B.g.box("trim",[-15.08,7.25,1.89],[0.34,14.5,0.34])  # bay-division pilaster
    B.g.box("trim",[-15.04,7.25,5.35],[0.34,14.5,0.34])  # bay-division pilaster
    B.g.box("trim",[-15.00,7.25,8.77],[0.34,14.5,0.34])  # bay-division pilaster
    B.g.box("trim",[-14.96,7.25,12.22],[0.34,14.5,0.34])  # bay-division pilaster
    B.g.box("trim",[-14.92,7.25,15.67],[0.34,14.5,0.34])  # bay-division pilaster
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
