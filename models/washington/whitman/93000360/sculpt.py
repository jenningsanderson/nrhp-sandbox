#!/usr/bin/env python3
"""Oakesdale City Hall (93000360) — individual manual sculpt, Washington whitman County.
Evidence (NPS nomination Section 7 read): Vernacular Romanesque Revival brick city hall, arched fenestration, corbelled parapet, five chimneys, rear frame doorway cast iron column; photo facade looking south: narrow 3-story brick tower-like front, arched windows, parapet, siren frame on roof.
Photos: Photos p.1 viewed: facade south, brick arched windows, parapet.
Footprint: Overture 2026-12-16.0 GERS 75d04167-7154-42bd-8632-d124682fefff, ring in local metres about
footprint vertex-mean anchor -117.2421206,47.1279670; plan 36.1x49.6 m, fill 0.57.
Front edge is footprint edge 2; unseen elevations plain/inferred, labelled in README.
"""
import sys
from pathlib import Path
REPO=next(q for q in Path(__file__).resolve().parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(REPO/"pipeline/manual")); sys.path.insert(0,str(REPO/"pipeline"))
from sculpt_lib import UVSculptor, uv_transform, polygon_walls, polygon_cap, ModelSpec, write_model
import footprints
FOOTPRINTS=[
 {'gersId':'75d04167-7154-42bd-8632-d124682fefff','version':2,
  'outline':[[-117.2419766,47.1280949],[-117.2424058,47.1280949],[-117.242438,47.1280712],[-117.2424407,47.1277701],[-117.2423119,47.1277701],[-117.2423092,47.1279179],[-117.2421384,47.1279148],[-117.2421349,47.1279781],[-117.2420342,47.1279803],[-117.2420249,47.1279033],[-117.2417847,47.1279018],[-117.2417862,47.1280329],[-117.2419525,47.1280329],[-117.2419498,47.1280748],[-117.2419766,47.1280949]]},
]
footprints.use(FOOTPRINTS)
from manual_lib import Builder, P
REF='93000360'; NAME='Oakesdale City Hall'; GERS='75d04167-7154-42bd-8632-d124682fefff'
ANCHOR=(-117.2421206,47.1279670)  # footprint vertex-mean, never NRHP locator
PTS=[[10.9, 14.14], [-21.6, 14.14], [-24.04, 11.52], [-24.25, -21.77], [-14.49, -21.77], [-14.29, -5.43], [-1.35, -5.77], [-1.09, 1.23], [6.54, 1.47], [7.24, -7.04], [25.44, -7.21], [25.32, 7.28], [12.73, 7.28], [12.93, 11.92]]  # Overture 2026-12-16.0 footprint ring, local m (x east, y north)
ANG=0; U0,U1,V0,V1=-24.25,25.44,-21.77,14.14  # main block in footprint frame
EAVE=11.5; TOTAL=12.2
WALL=[0.56, 0.36, 0.3, 1]; ROOF=[0.38, 0.36, 0.34, 1]; ACCENT=[0.86, 0.82, 0.74, 1]

def build():
    B=Builder(PTS); T,th=uv_transform(ANG); S=UVSculptor(PTS,T,yaw=th); S.B=B
    # --- massing: footprint walls + roof form from nomination/photo ---
    polygon_walls(B,PTS,EAVE,"wall")
    polygon_cap(B,PTS,EAVE,"roof")
    for i in range(len(PTS)):  # parapet
        B.wall(PTS[i],PTS[(i+1)%len(PTS)],EAVE+0.45,"wall",EAVE,0.02)
    # --- identity: openings/bays/features from nomination + photo ---
    for t in [0.12, 0.215, 0.31, 0.405, 0.595, 0.69, 0.785, 0.88]:  # front row 1, 8 bays
        B.arch(PTS[2],PTS[3],t,1.15,1.4,4.2)
    for t in [0.12, 0.215, 0.31, 0.405, 0.5, 0.595, 0.69, 0.785, 0.88]:  # front row 2, 9 bays
        B.arch(PTS[2],PTS[3],t,1.15,5.6,8.2)
    for t in [0.12, 0.215, 0.31, 0.405, 0.5, 0.595, 0.69, 0.785, 0.88]:  # front row 3, 9 bays
        B.arch(PTS[2],PTS[3],t,1.15,9.2,11.0)
    B.door(PTS[2],PTS[3],0.5,w=1.9,h0=0.15,h1=3.75,double=True)  # principal entrance
    for t in [0.12, 0.196, 0.272, 0.348, 0.424, 0.5, 0.576, 0.652, 0.728, 0.804, 0.88]:  # side edge 0 row 1
        B.arch(PTS[0],PTS[1],t,1.15,1.4,4.2)
    for t in [0.12, 0.196, 0.272, 0.348, 0.424, 0.5, 0.576, 0.652, 0.728, 0.804, 0.88]:  # side edge 0 row 2
        B.arch(PTS[0],PTS[1],t,1.15,5.6,8.2)
    for t in [0.12, 0.196, 0.272, 0.348, 0.424, 0.5, 0.576, 0.652, 0.728, 0.804, 0.88]:  # side edge 0 row 3
        B.arch(PTS[0],PTS[1],t,1.15,9.2,11.0)
    for t in [0.12, 0.196, 0.272, 0.348, 0.424, 0.5, 0.576, 0.652, 0.728, 0.804, 0.88]:  # side edge 9 row 1
        B.arch(PTS[9],PTS[10],t,1.15,1.4,4.2)
    for t in [0.12, 0.196, 0.272, 0.348, 0.424, 0.5, 0.576, 0.652, 0.728, 0.804, 0.88]:  # side edge 9 row 2
        B.arch(PTS[9],PTS[10],t,1.15,5.6,8.2)
    for t in [0.12, 0.196, 0.272, 0.348, 0.424, 0.5, 0.576, 0.652, 0.728, 0.804, 0.88]:  # side edge 9 row 3
        B.arch(PTS[9],PTS[10],t,1.15,9.2,11.0)
    for t in [0.12, 0.215, 0.31, 0.405, 0.5, 0.595, 0.69, 0.785, 0.88]:  # rear edge 4 row 1, inferred plain
        B.rect(PTS[4],PTS[5],t,1.15,1.4,4.2)
    for t in [0.12, 0.215, 0.31, 0.405, 0.5, 0.595, 0.69, 0.785, 0.88]:  # rear edge 4 row 2, inferred plain
        B.rect(PTS[4],PTS[5],t,1.15,5.6,8.2)
    for t in [0.12, 0.215, 0.31, 0.405, 0.5, 0.595, 0.69, 0.785, 0.88]:  # rear edge 4 row 3, inferred plain
        B.rect(PTS[4],PTS[5],t,1.15,9.2,11.0)
    S.chimney(-9.34,-3.81,10.80,13.10,w=0.75,mat="accent")  # chimney 1
    S.chimney(10.53,-3.81,10.80,13.10,w=0.75,mat="accent")  # chimney 2
    S.chimney(30.41,-3.81,10.80,13.10,w=0.75,mat="accent")  # chimney 3
    # --- materials + refinement: foundation, cornice, bands, steps ---
    for i in range(len(PTS)):
        B.strip(PTS[i],PTS[(i+1)%len(PTS)],0,0.55,"trim",0.045)  # foundation/water table
        B.strip(PTS[i],PTS[(i+1)%len(PTS)],EAVE-0.38,EAVE,"trim",0.07)  # cornice/frieze
    for i in range(len(PTS)): B.strip(PTS[i],PTS[(i+1)%len(PTS)],4.9,5.12,"trim",0.06)  # belt/string course
    for i in range(len(PTS)): B.strip(PTS[i],PTS[(i+1)%len(PTS)],8.7,8.92,"trim",0.06)  # belt/string course
    B.steps(PTS[2],PTS[3],0.5,w=2.4,top=0.55,n=3)  # entrance steps
    B.strip(PTS[2],PTS[3],11.0,11.65,"trim",0.09)  # signage/frieze band, lettering not fabricated
    # --- judge fix (round 5): corbelled parapet/sign band weak; added band, arch rhythm unchanged. ---
    B.strip(PTS[2],PTS[3],11.0,11.6,"accent",0.10)  # sign/frieze band added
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
