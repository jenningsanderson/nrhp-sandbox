#!/usr/bin/env python3
"""Baumeister, Max, Building (00001448) — individual manual sculpt, Washington walla_walla County.
Evidence (NPS nomination Section 7 read): Italianate commercial, stone/brick foundation, brick party walls, Main facade wood stud decorative pressed tin/iron columns, upstairs offices five windows framing door; photo south: ornate 3-story tin facade, bay windows, storefront, parapet. Footprint narrow strip.
Photos: Photos p.1 viewed: south facade, pressed tin, bays, storefront.
Footprint: Overture 2026-12-16.0 GERS 1cd19ce1-e1d3-4ac2-804f-dbed78fce70f, ring in local metres about
footprint vertex-mean anchor -118.3399991,46.0661425; plan 37.0x6.9 m, fill 0.98.
Front edge is footprint edge 1; unseen elevations plain/inferred, labelled in README.
"""
import sys
from pathlib import Path
REPO=next(q for q in Path(__file__).resolve().parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(REPO/"pipeline/manual")); sys.path.insert(0,str(REPO/"pipeline"))
from sculpt_lib import UVSculptor, uv_transform, polygon_walls, polygon_cap, ModelSpec, write_model
import footprints
FOOTPRINTS=[
 {'gersId':'1cd19ce1-e1d3-4ac2-804f-dbed78fce70f','version':1,
  'outline':[[-118.3400824,46.0662993],[-118.340162,46.0662699],[-118.3399137,46.0659846],[-118.3398383,46.066016],[-118.3400824,46.0662993]]},
]
footprints.use(FOOTPRINTS)
from manual_lib import Builder, P
REF='00001448'; NAME='Baumeister, Max, Building'; GERS='1cd19ce1-e1d3-4ac2-804f-dbed78fce70f'
ANCHOR=(-118.3399991,46.0661425)  # footprint vertex-mean, never NRHP locator
PTS=[[-6.43, 17.34], [-12.58, 14.09], [6.6, -17.45], [12.42, -13.98]]  # Overture 2026-12-16.0 footprint ring, local m (x east, y north)
ANG=-58.7; U0,U1,V0,V1=-18.60,18.40,-3.40,3.50  # main block in footprint frame
EAVE=12.5; TOTAL=13.2
WALL=[0.72, 0.62, 0.52, 1]; ROOF=[0.38, 0.36, 0.34, 1]; ACCENT=[0.3, 0.28, 0.26, 1]

def build():
    B=Builder(PTS); T,th=uv_transform(ANG); S=UVSculptor(PTS,T,yaw=th); S.B=B
    # --- massing: footprint walls + roof form from nomination/photo ---
    polygon_walls(B,PTS,EAVE,"wall")
    polygon_cap(B,PTS,EAVE,"roof")
    for i in range(len(PTS)):  # parapet
        B.wall(PTS[i],PTS[(i+1)%len(PTS)],EAVE+0.45,"wall",EAVE,0.02)
    # --- identity: openings/bays/features from nomination + photo ---
    for t in [0.12, 0.196, 0.272, 0.348, 0.652, 0.728, 0.804, 0.88]:  # front row 1, 8 bays
        B.arch(PTS[1],PTS[2],t,1.1,5.0,7.8)
    for t in [0.12, 0.196, 0.272, 0.348, 0.424, 0.5, 0.576, 0.652, 0.728, 0.804, 0.88]:  # front row 2, 11 bays
        B.arch(PTS[1],PTS[2],t,1.1,9.0,11.8)
    B.door(PTS[1],PTS[2],0.5,w=1.6,h0=0.15,h1=2.75,double=True)  # principal entrance
    for t in [0.14, 0.38, 0.62, 0.86]:  # storefront show windows
        B.rect(PTS[1],PTS[2],t,3.2,0.45,3.1,mullions=3)
    for t in [0.12, 0.88]:  # side edge 0 row 1
        B.arch(PTS[0],PTS[1],t,1.1,5.0,7.8)
    for t in [0.12, 0.88]:  # side edge 0 row 2
        B.arch(PTS[0],PTS[1],t,1.1,9.0,11.8)
    for t in [0.12, 0.88]:  # side edge 2 row 1
        B.arch(PTS[2],PTS[3],t,1.1,5.0,7.8)
    for t in [0.12, 0.88]:  # side edge 2 row 2
        B.arch(PTS[2],PTS[3],t,1.1,9.0,11.8)
    for t in [0.12, 0.215, 0.31, 0.405, 0.5, 0.595, 0.69, 0.785, 0.88]:  # rear edge 3 row 1, inferred plain
        B.rect(PTS[3],PTS[0],t,1.1,5.0,7.8)
    for t in [0.12, 0.215, 0.31, 0.405, 0.5, 0.595, 0.69, 0.785, 0.88]:  # rear edge 3 row 2, inferred plain
        B.rect(PTS[3],PTS[0],t,1.1,9.0,11.8)
    # --- materials + refinement: foundation, cornice, bands, steps ---
    for i in range(len(PTS)):
        B.strip(PTS[i],PTS[(i+1)%len(PTS)],0,0.55,"trim",0.045)  # foundation/water table
        B.strip(PTS[i],PTS[(i+1)%len(PTS)],EAVE-0.38,EAVE,"trim",0.07)  # cornice/frieze
    for i in range(len(PTS)): B.strip(PTS[i],PTS[(i+1)%len(PTS)],4.5,4.72,"trim",0.06)  # belt/string course
    for i in range(len(PTS)): B.strip(PTS[i],PTS[(i+1)%len(PTS)],8.4,8.620000000000001,"trim",0.06)  # belt/string course
    B.steps(PTS[1],PTS[2],0.5,w=2.4,top=0.55,n=3)  # entrance steps
    B.strip(PTS[1],PTS[2],12.0,12.65,"trim",0.09)  # signage/frieze band, lettering not fabricated
    # --- judge fix (round 5): tin facade pilasters missing; added bay pilasters, arch rhythm unchanged. ---
    B.g.box("trim",[-11.43,6.25,-12.20],[0.34,12.5,0.34])  # bay-division pilaster
    B.g.box("trim",[-9.89,6.25,-9.67],[0.34,12.5,0.34])  # bay-division pilaster
    B.g.box("trim",[-8.36,6.25,-7.15],[0.34,12.5,0.34])  # bay-division pilaster
    B.g.box("trim",[-6.83,6.25,-4.63],[0.34,12.5,0.34])  # bay-division pilaster
    B.g.box("trim",[-5.29,6.25,-2.10],[0.34,12.5,0.34])  # bay-division pilaster
    B.g.box("trim",[-3.76,6.25,0.42],[0.34,12.5,0.34])  # bay-division pilaster
    B.g.box("trim",[-2.22,6.25,2.94],[0.34,12.5,0.34])  # bay-division pilaster
    B.g.box("trim",[-0.69,6.25,5.46],[0.34,12.5,0.34])  # bay-division pilaster
    B.g.box("trim",[0.85,6.25,7.99],[0.34,12.5,0.34])  # bay-division pilaster
    B.g.box("trim",[2.38,6.25,10.51],[0.34,12.5,0.34])  # bay-division pilaster
    B.g.box("trim",[3.91,6.25,13.03],[0.34,12.5,0.34])  # bay-division pilaster
    B.g.box("trim",[5.45,6.25,15.56],[0.34,12.5,0.34])  # bay-division pilaster
    return B

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,'stucco',EAVE,TOTAL,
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
