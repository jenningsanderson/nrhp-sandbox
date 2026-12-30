#!/usr/bin/env python3
"""Chehalis Downtown Historic District (97001407) — individual manual sculpt, Washington lewis County.
Evidence (NPS nomination Section 7 read): Historic district, not single building: brick/concrete commercial buildings brick/stone veneers cement detailing flat parapets cornices piers, storefronts, some stucco/pressed metal. Matched footprint is one unidentified contributing commercial building 267 m2; model that footprint only, district identity flagged.
Photos: Photos p.1 viewed: 583-595 N Market Blvd district building storefront/upper windows facing W; matched building identity not confirmed.
Footprint: Overture 2026-12-16.0 GERS 65e1ea52-6393-4279-913b-8384d988f4b8, ring in local metres about
footprint vertex-mean anchor -122.9703701,46.6651681; plan 30.9x8.7 m, fill 1.0.
Front edge is footprint edge 4; unseen elevations plain/inferred, labelled in README.
"""
import sys
from pathlib import Path
REPO=next(q for q in Path(__file__).resolve().parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(REPO/"pipeline/manual")); sys.path.insert(0,str(REPO/"pipeline"))
from sculpt_lib import UVSculptor, uv_transform, polygon_walls, polygon_cap, ModelSpec, write_model
import footprints
FOOTPRINTS=[
 {'gersId':'65e1ea52-6393-4279-913b-8384d988f4b8','version':1,
  'outline':[[-122.9702489,46.6650319],[-122.9701735,46.6650905],[-122.9703993,46.6652275],[-122.9704766,46.6652745],[-122.9705521,46.6652159],[-122.9702489,46.6650319]]},
]
footprints.use(FOOTPRINTS)
from manual_lib import Builder, P
REF='97001407'; NAME='Chehalis Downtown Historic District'; GERS='65e1ea52-6393-4279-913b-8384d988f4b8'
ANCHOR=(-122.9703701,46.6651681)  # footprint vertex-mean, never NRHP locator
PTS=[[9.26, -15.05], [15.02, -8.57], [-2.23, 6.57], [-8.14, 11.77], [-13.91, 5.29]]  # Overture 2026-12-16.0 footprint ring, local m (x east, y north)
ANG=-41.3; U0,U1,V0,V1=-13.90,16.90,-5.20,3.50  # main block in footprint frame
EAVE=9.5; TOTAL=10.2
WALL=[0.7, 0.56, 0.46, 1]; ROOF=[0.38, 0.36, 0.34, 1]; ACCENT=[0.26, 0.3, 0.32, 1]

def build():
    B=Builder(PTS); T,th=uv_transform(ANG); S=UVSculptor(PTS,T,yaw=th); S.B=B
    # --- massing: footprint walls + roof form from nomination/photo ---
    polygon_walls(B,PTS,EAVE,"wall")
    polygon_cap(B,PTS,EAVE,"roof")
    for i in range(len(PTS)):  # parapet
        B.wall(PTS[i],PTS[(i+1)%len(PTS)],EAVE+0.45,"wall",EAVE,0.02)
    # --- identity: openings/bays/features from nomination + photo ---
    for t in [0.12, 0.215, 0.31, 0.405, 0.595, 0.69, 0.785, 0.88]:  # front row 1, 8 bays
        B.rect(PTS[4],PTS[0],t,1.15,5.4,8.6)
    B.door(PTS[4],PTS[0],0.5,w=1.7,h0=0.15,h1=2.75,double=True)  # principal entrance
    for t in [0.14, 0.38, 0.62, 0.86]:  # storefront show windows
        B.rect(PTS[4],PTS[0],t,3.4,0.45,3.1,mullions=3)
    for t in [0.12, 0.5, 0.88]:  # side edge 3 row 1
        B.rect(PTS[3],PTS[4],t,1.15,5.4,8.6)
    for t in [0.12, 0.5, 0.88]:  # side edge 0 row 1
        B.rect(PTS[0],PTS[1],t,1.15,5.4,8.6)
    for t in [0.12, 0.247, 0.373, 0.5, 0.627, 0.753, 0.88]:  # rear edge 1 row 1, inferred plain
        B.rect(PTS[1],PTS[2],t,1.15,5.4,8.6)
    # --- materials + refinement: foundation, cornice, bands, steps ---
    for i in range(len(PTS)):
        B.strip(PTS[i],PTS[(i+1)%len(PTS)],0,0.55,"trim",0.045)  # foundation/water table
        B.strip(PTS[i],PTS[(i+1)%len(PTS)],EAVE-0.38,EAVE,"trim",0.07)  # cornice/frieze
    for i in range(len(PTS)): B.strip(PTS[i],PTS[(i+1)%len(PTS)],4.8,5.02,"trim",0.06)  # belt/string course
    B.steps(PTS[4],PTS[0],0.5,w=2.4,top=0.55,n=3)  # entrance steps
    B.strip(PTS[4],PTS[0],9.0,9.65,"trim",0.09)  # signage/frieze band, lettering not fabricated
    # --- judge fix (round 5): storefront transom row missing; added transoms, district commercial rhythm unchanged. ---
    B.rect(PTS[4],PTS[0],0.14,1.15,3.25,3.75,mullions=2)  # transom row
    B.rect(PTS[4],PTS[0],0.23,1.15,3.25,3.75,mullions=2)  # transom row
    B.rect(PTS[4],PTS[0],0.32,1.15,3.25,3.75,mullions=2)  # transom row
    B.rect(PTS[4],PTS[0],0.41,1.15,3.25,3.75,mullions=2)  # transom row
    B.rect(PTS[4],PTS[0],0.5,1.15,3.25,3.75,mullions=2)  # transom row
    B.rect(PTS[4],PTS[0],0.59,1.15,3.25,3.75,mullions=2)  # transom row
    B.rect(PTS[4],PTS[0],0.68,1.15,3.25,3.75,mullions=2)  # transom row
    B.rect(PTS[4],PTS[0],0.77,1.15,3.25,3.75,mullions=2)  # transom row
    B.rect(PTS[4],PTS[0],0.86,1.15,3.25,3.75,mullions=2)  # transom row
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
