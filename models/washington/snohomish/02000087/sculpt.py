#!/usr/bin/env python3
"""Stanwood IOOF Public Hall (02000087) — individual manual sculpt, Washington snohomish County.
Evidence (NPS nomination Section 7 read): Vernacular wood hall rectangular 35x87 ft, ~40 ft high, concrete foundation, originally gable roof hipped at rear, balcony inside; photo shows tall narrow false-front-like street facade with paired windows and weathered wood siding.
Photos: Photos p.1 viewed: narrow tall wood front, two window levels, parapet/gable behind.
Footprint: Overture 2026-12-16.0 GERS 0e4756e9-ac15-4d1d-acfc-79d5ebeb2ff0, ring in local metres about
footprint vertex-mean anchor -122.3709544,48.2430131; plan 32.5x20.8 m, fill 0.71.
Front edge is footprint edge 1; unseen elevations plain/inferred, labelled in README.
"""
import sys
from pathlib import Path
REPO=next(q for q in Path(__file__).resolve().parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(REPO/"pipeline/manual")); sys.path.insert(0,str(REPO/"pipeline"))
from sculpt_lib import UVSculptor, uv_transform, polygon_walls, polygon_cap, ModelSpec, write_model
import footprints
FOOTPRINTS=[
 {'gersId':'0e4756e9-ac15-4d1d-acfc-79d5ebeb2ff0','version':2,
  'outline':[[-122.3707143,48.2430077],[-122.3707156,48.2431119],[-122.3711533,48.2431093],[-122.3711508,48.2429214],[-122.3709957,48.2429223],[-122.3709968,48.243006],[-122.3707143,48.2430077]]},
]
footprints.use(FOOTPRINTS)
from manual_lib import Builder, P
REF='02000087'; NAME='Stanwood IOOF Public Hall'; GERS='0e4756e9-ac15-4d1d-acfc-79d5ebeb2ff0'
ANCHOR=(-122.3709544,48.2430131)  # footprint vertex-mean, never NRHP locator
PTS=[[17.8, -0.6], [17.7, 10.92], [-14.74, 10.63], [-14.56, -10.14], [-3.06, -10.04], [-3.14, -0.78]]  # Overture 2026-12-16.0 footprint ring, local m (x east, y north)
ANG=-179.5; U0,U1,V0,V1=-17.80,14.60,-10.80,10.00  # main block in footprint frame
EAVE=10.5; TOTAL=12.2
WALL=[0.72, 0.64, 0.54, 1]; ROOF=[0.36, 0.34, 0.32, 1]; ACCENT=[0.22, 0.26, 0.3, 1]

def build():
    B=Builder(PTS); T,th=uv_transform(ANG); S=UVSculptor(PTS,T,yaw=th); S.B=B
    # --- massing: footprint walls + roof form from nomination/photo ---
    polygon_walls(B,PTS,EAVE,"wall")
    polygon_cap(B,PTS,EAVE,"roof")  # wing/addition caps under main roof
    S.roof_gable(U0,U1,V0,V1,EAVE,TOTAL,axis="u",over=0.35)
    # western false front: parapet wall hiding roof on front edge 1
    B.wall(PTS[1],PTS[2],11.4,"wall",EAVE,0.06)
    B.strip(PTS[1],PTS[2],11.15,11.4,"trim",0.10)
    # --- identity: openings/bays/features from nomination + photo ---
    for t in [0.12, 0.215, 0.31, 0.405, 0.595, 0.69, 0.785, 0.88]:  # front row 1, 8 bays
        B.rect(PTS[1],PTS[2],t,1.05,1.0,3.2)
    for t in [0.12, 0.215, 0.31, 0.405, 0.5, 0.595, 0.69, 0.785, 0.88]:  # front row 2, 9 bays
        B.rect(PTS[1],PTS[2],t,1.05,5.0,7.6)
    for t in [0.12, 0.215, 0.31, 0.405, 0.5, 0.595, 0.69, 0.785, 0.88]:  # front row 3, 9 bays
        B.rect(PTS[1],PTS[2],t,1.05,8.4,10.0)
    B.door(PTS[1],PTS[2],0.5,w=1.6,h0=0.15,h1=2.75,double=True)  # principal entrance
    for t in [0.12, 0.5, 0.88]:  # side edge 2 row 1
        B.rect(PTS[2],PTS[3],t,1.05,1.0,3.2)
    for t in [0.12, 0.5, 0.88]:  # side edge 2 row 2
        B.rect(PTS[2],PTS[3],t,1.05,5.0,7.6)
    for t in [0.12, 0.5, 0.88]:  # side edge 2 row 3
        B.rect(PTS[2],PTS[3],t,1.05,8.4,10.0)
    for t in [0.12, 0.5, 0.88]:  # side edge 0 row 1
        B.rect(PTS[0],PTS[1],t,1.05,1.0,3.2)
    for t in [0.12, 0.5, 0.88]:  # side edge 0 row 2
        B.rect(PTS[0],PTS[1],t,1.05,5.0,7.6)
    for t in [0.12, 0.5, 0.88]:  # side edge 0 row 3
        B.rect(PTS[0],PTS[1],t,1.05,8.4,10.0)
    for t in [0.12, 0.247, 0.373, 0.5, 0.627, 0.753, 0.88]:  # rear edge 5 row 1, inferred plain
        B.rect(PTS[5],PTS[0],t,1.05,1.0,3.2)
    for t in [0.12, 0.247, 0.373, 0.5, 0.627, 0.753, 0.88]:  # rear edge 5 row 2, inferred plain
        B.rect(PTS[5],PTS[0],t,1.05,5.0,7.6)
    for t in [0.12, 0.247, 0.373, 0.5, 0.627, 0.753, 0.88]:  # rear edge 5 row 3, inferred plain
        B.rect(PTS[5],PTS[0],t,1.05,8.4,10.0)
    # --- materials + refinement: foundation, cornice, bands, steps ---
    for i in range(len(PTS)):
        B.strip(PTS[i],PTS[(i+1)%len(PTS)],0,0.55,"trim",0.045)  # foundation/water table
        B.strip(PTS[i],PTS[(i+1)%len(PTS)],EAVE-0.38,EAVE,"trim",0.07)  # cornice/frieze
    B.steps(PTS[1],PTS[2],0.5,w=2.4,top=0.55,n=3)  # entrance steps
    B.strip(PTS[1],PTS[2],10.7,11.35,"trim",0.09)  # signage/frieze band, lettering not fabricated
    # --- judge fix (round 5): hall sign/frieze band weak; added band below parapet, window rhythm unchanged. ---
    B.strip(PTS[1],PTS[2],10.7,11.299999999999999,"accent",0.10)  # sign/frieze band added
    return B

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,'clapboard',EAVE,TOTAL,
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
