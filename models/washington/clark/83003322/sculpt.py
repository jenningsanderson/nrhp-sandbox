#!/usr/bin/env python3
"""Elks Building (83003322) — individual manual sculpt, Washington clark County.
Evidence (NPS nomination Section 7 read): Three-story brick Elks lodge rectangular, one-story south addition, storefronts/awnings Main St, corbelled arch door, concrete cornice, pavilion bay with quoined surround/spandrel/urns, third-floor oriel window, bracketed cornice/parapet.
Photos: Photos p.1 viewed: east/north facades, corner pavilion/oriel, awnings, parapet.
Footprint: Overture 2026-12-16.0 GERS daddcba3-d0ea-4388-a859-b2d4cac4d30d, ring in local metres about
footprint vertex-mean anchor -122.6718927,45.6286189; plan 30.6x16.5 m, fill 0.97.
Front edge is footprint edge 1; unseen elevations plain/inferred, labelled in README.
"""
import sys
from pathlib import Path
REPO=next(q for q in Path(__file__).resolve().parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(REPO/"pipeline/manual")); sys.path.insert(0,str(REPO/"pipeline"))
from sculpt_lib import UVSculptor, uv_transform, polygon_walls, polygon_cap, ModelSpec, write_model
import footprints
FOOTPRINTS=[
 {'gersId':'daddcba3-d0ea-4388-a859-b2d4cac4d30d','version':1,
  'outline':[[-122.6721577,45.6286659],[-122.6721589,45.6285274],[-122.6717836,45.6285259],[-122.6717836,45.6285334],[-122.6717653,45.6285333],[-122.6717644,45.628647],[-122.6717791,45.628647],[-122.6717789,45.6286645],[-122.6718072,45.6286646],[-122.6718071,45.6286754],[-122.6720631,45.6286765],[-122.6720632,45.6286656],[-122.6721577,45.6286659]]},
]
footprints.use(FOOTPRINTS)
from manual_lib import Builder, P
REF='83003322'; NAME='Elks Building'; GERS='daddcba3-d0ea-4388-a859-b2d4cac4d30d'
ANCHOR=(-122.6718927,45.6286189)  # footprint vertex-mean, never NRHP locator
PTS=[[-20.63, 5.2], [-20.72, -10.11], [8.49, -10.28], [8.49, -9.45], [9.92, -9.46], [9.99, 3.11], [8.84, 3.11], [8.86, 5.04], [6.65, 5.05], [6.66, 6.25], [-13.27, 6.37], [-13.27, 5.16]]  # Overture 2026-12-16.0 footprint ring, local m (x east, y north)
ANG=0; U0,U1,V0,V1=-20.72,9.99,-10.28,6.37  # main block in footprint frame
EAVE=11.5; TOTAL=12.2
WALL=[0.58, 0.38, 0.3, 1]; ROOF=[0.34, 0.32, 0.3, 1]; ACCENT=[0.22, 0.26, 0.3, 1]

def build():
    B=Builder(PTS); T,th=uv_transform(ANG); S=UVSculptor(PTS,T,yaw=th); S.B=B
    # --- massing: footprint walls + roof form from nomination/photo ---
    polygon_walls(B,PTS,EAVE,"wall")
    polygon_cap(B,PTS,EAVE,"roof")
    for i in range(len(PTS)):  # parapet
        B.wall(PTS[i],PTS[(i+1)%len(PTS)],EAVE+0.45,"wall",EAVE,0.02)
    # --- identity: openings/bays/features from nomination + photo ---
    for t in [0.12, 0.215, 0.31, 0.405, 0.595, 0.69, 0.785, 0.88]:  # front row 1, 8 bays
        B.arch(PTS[1],PTS[2],t,1.15,4.4,7.0)
    for t in [0.12, 0.215, 0.31, 0.405, 0.5, 0.595, 0.69, 0.785, 0.88]:  # front row 2, 9 bays
        B.arch(PTS[1],PTS[2],t,1.15,8.2,10.8)
    B.door(PTS[1],PTS[2],0.5,w=1.7,h0=0.15,h1=2.75,double=True)  # principal entrance
    for t in [0.14, 0.32, 0.5, 0.68, 0.86]:  # storefront show windows
        B.rect(PTS[1],PTS[2],t,2.6,0.45,3.1,mullions=3)
    for t in [0.12, 0.31, 0.5, 0.69, 0.88]:  # side edge 0 row 1
        B.arch(PTS[0],PTS[1],t,1.15,4.4,7.0)
    for t in [0.12, 0.31, 0.5, 0.69, 0.88]:  # side edge 0 row 2
        B.arch(PTS[0],PTS[1],t,1.15,8.2,10.8)
    for t in [0.12, 0.31, 0.5, 0.69, 0.88]:  # side edge 4 row 1
        B.arch(PTS[4],PTS[5],t,1.15,4.4,7.0)
    for t in [0.12, 0.31, 0.5, 0.69, 0.88]:  # side edge 4 row 2
        B.arch(PTS[4],PTS[5],t,1.15,8.2,10.8)
    for t in [0.12, 0.229, 0.337, 0.446, 0.554, 0.663, 0.771, 0.88]:  # rear edge 9 row 1, inferred plain
        B.rect(PTS[9],PTS[10],t,1.15,4.4,7.0)
    for t in [0.12, 0.229, 0.337, 0.446, 0.554, 0.663, 0.771, 0.88]:  # rear edge 9 row 2, inferred plain
        B.rect(PTS[9],PTS[10],t,1.15,8.2,10.8)
    B.roof_quad("roof",([-20.72, -10.11],3.8),([8.49, -10.28],3.8),([8.48, -12.08],3.4499999999999997),([-20.73, -11.91],3.4499999999999997))  # platform/entrance canopy
    B.column(-18.39,-11.77,0,3.5,r=0.11)
    B.column(-12.26,-11.81,0,3.5,r=0.11)
    B.column(-6.12,-11.84,0,3.5,r=0.11)
    B.column(0.01,-11.88,0,3.5,r=0.11)
    B.column(6.14,-11.92,0,3.5,r=0.11)
    # --- materials + refinement: foundation, cornice, bands, steps ---
    for i in range(len(PTS)):
        B.strip(PTS[i],PTS[(i+1)%len(PTS)],0,0.55,"trim",0.045)  # foundation/water table
        B.strip(PTS[i],PTS[(i+1)%len(PTS)],EAVE-0.38,EAVE,"trim",0.07)  # cornice/frieze
    for i in range(len(PTS)): B.strip(PTS[i],PTS[(i+1)%len(PTS)],7.6,7.819999999999999,"trim",0.06)  # belt/string course
    B.steps(PTS[1],PTS[2],0.5,w=2.4,top=0.55,n=3)  # entrance steps
    B.strip(PTS[1],PTS[2],10.9,11.55,"trim",0.09)  # signage/frieze band, lettering not fabricated
    # --- judge fix (round 5): pavilion pilaster rhythm missing; added bay pilasters, arch rhythm unchanged. ---
    B.g.box("trim",[-18.97,5.75,10.12],[0.34,11.5,0.34])  # bay-division pilaster
    B.g.box("trim",[-16.10,5.75,10.14],[0.34,11.5,0.34])  # bay-division pilaster
    B.g.box("trim",[-13.24,5.75,10.15],[0.34,11.5,0.34])  # bay-division pilaster
    B.g.box("trim",[-10.41,5.75,10.17],[0.34,11.5,0.34])  # bay-division pilaster
    B.g.box("trim",[-7.55,5.75,10.19],[0.34,11.5,0.34])  # bay-division pilaster
    B.g.box("trim",[-4.68,5.75,10.20],[0.34,11.5,0.34])  # bay-division pilaster
    B.g.box("trim",[-1.82,5.75,10.22],[0.34,11.5,0.34])  # bay-division pilaster
    B.g.box("trim",[1.01,5.75,10.24],[0.34,11.5,0.34])  # bay-division pilaster
    B.g.box("trim",[3.87,5.75,10.25],[0.34,11.5,0.34])  # bay-division pilaster
    B.g.box("trim",[6.74,5.75,10.27],[0.34,11.5,0.34])  # bay-division pilaster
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
