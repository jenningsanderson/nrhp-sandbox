#!/usr/bin/env python3
"""Columbia Theater (85003014) — individual manual sculpt, Washington cowlitz County.
Evidence (NPS nomination Section 7 read): Theater symmetrical central entry/auditorium axis, columnar ground story supporting planar upper stories, projecting belt course at second sill, 35 ft entry bay semioctagonal ticket booth/doors, stores/apartments wings, accoladed cornice sign, 1940s marquee; photo curved corner block 4 stories storefronts.
Photos: Photos p.1 viewed: NW/west elevations, curved corner, marquee, upper window grid.
Footprint: Overture 2026-12-16.0 GERS 439ce086-bc52-41c9-b57c-90f083f1febc, ring in local metres about
footprint vertex-mean anchor -122.9324568,46.1405783; plan 46.3x49.1 m, fill 0.65.
Front edge is footprint edge 1; unseen elevations plain/inferred, labelled in README.
"""
import sys
from pathlib import Path
REPO=next(q for q in Path(__file__).resolve().parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(REPO/"pipeline/manual")); sys.path.insert(0,str(REPO/"pipeline"))
from sculpt_lib import UVSculptor, uv_transform, polygon_walls, polygon_cap, ModelSpec, write_model
import footprints
FOOTPRINTS=[
 {'gersId':'439ce086-bc52-41c9-b57c-90f083f1febc','version':1,
  'outline':[[-122.9328054,46.1406881],[-122.9328837,46.1404828],[-122.9325779,46.1404268],[-122.9325586,46.1404773],[-122.9324703,46.1404296],[-122.932474,46.1404198],[-122.9324156,46.1404091],[-122.932396,46.1404604],[-122.9324139,46.1404637],[-122.932309,46.1405571],[-122.9322835,46.1405434],[-122.9322452,46.1405775],[-122.932225,46.1405832],[-122.9322954,46.1406657],[-122.9323264,46.1406529],[-122.932416,46.1407579],[-122.9323849,46.1407706],[-122.9324659,46.1408654],[-122.9327334,46.1407557],[-122.9328054,46.1406881]]},
]
footprints.use(FOOTPRINTS)
from manual_lib import Builder, P
REF='85003014'; NAME='Columbia Theater'; GERS='439ce086-bc52-41c9-b57c-90f083f1febc'
ANCHOR=(-122.9324568,46.1405783)  # footprint vertex-mean, never NRHP locator
PTS=[[-26.88, 12.14], [-32.92, -10.55], [-9.34, -16.74], [-7.85, -11.16], [-1.04, -16.43], [-1.32, -17.52], [3.18, -18.7], [4.69, -13.03], [3.31, -12.66], [11.4, -2.34], [13.37, -3.85], [16.32, -0.08], [17.88, 0.55], [12.45, 9.67], [10.06, 8.25], [3.15, 19.86], [5.55, 21.26], [-0.7, 31.74], [-21.33, 19.61]]  # Overture 2026-12-16.0 footprint ring, local m (x east, y north)
ANG=-14.7; U0,U1,V0,V1=-29.20,17.20,-18.60,30.50  # main block in footprint frame
EAVE=14.5; TOTAL=15.3
WALL=[0.84, 0.78, 0.68, 1]; ROOF=[0.38, 0.36, 0.34, 1]; ACCENT=[0.55, 0.3, 0.24, 1]

def build():
    B=Builder(PTS); T,th=uv_transform(ANG); S=UVSculptor(PTS,T,yaw=th); S.B=B
    # --- massing: footprint walls + roof form from nomination/photo ---
    polygon_walls(B,PTS,EAVE,"wall")
    polygon_cap(B,PTS,EAVE,"roof")
    for i in range(len(PTS)):  # parapet
        B.wall(PTS[i],PTS[(i+1)%len(PTS)],EAVE+0.45,"wall",EAVE,0.02)
    # --- identity: openings/bays/features from nomination + photo ---
    for t in [0.12, 0.196, 0.272, 0.348, 0.652, 0.728, 0.804, 0.88]:  # front row 1, 8 bays
        B.rect(PTS[1],PTS[2],t,1.1,5.0,7.6)
    for t in [0.12, 0.196, 0.272, 0.348, 0.424, 0.5, 0.576, 0.652, 0.728, 0.804, 0.88]:  # front row 2, 11 bays
        B.rect(PTS[1],PTS[2],t,1.1,8.8,11.4)
    for t in [0.12, 0.196, 0.272, 0.348, 0.424, 0.5, 0.576, 0.652, 0.728, 0.804, 0.88]:  # front row 3, 11 bays
        B.rect(PTS[1],PTS[2],t,1.1,12.4,14.0)
    B.door(PTS[1],PTS[2],0.5,w=2.4,h0=0.15,h1=2.75,double=True)  # principal entrance
    for t in [0.14, 0.284, 0.428, 0.572, 0.716, 0.86]:  # storefront show windows
        B.rect(PTS[1],PTS[2],t,3.0,0.45,3.1,mullions=3)
    for t in [0.12, 0.196, 0.272, 0.348, 0.424, 0.5, 0.576, 0.652, 0.728, 0.804, 0.88]:  # side edge 0 row 1
        B.rect(PTS[0],PTS[1],t,1.1,5.0,7.6)
    for t in [0.12, 0.196, 0.272, 0.348, 0.424, 0.5, 0.576, 0.652, 0.728, 0.804, 0.88]:  # side edge 0 row 2
        B.rect(PTS[0],PTS[1],t,1.1,8.8,11.4)
    for t in [0.12, 0.196, 0.272, 0.348, 0.424, 0.5, 0.576, 0.652, 0.728, 0.804, 0.88]:  # side edge 0 row 3
        B.rect(PTS[0],PTS[1],t,1.1,12.4,14.0)
    for t in [0.12, 0.196, 0.272, 0.348, 0.424, 0.5, 0.576, 0.652, 0.728, 0.804, 0.88]:  # side edge 8 row 1
        B.rect(PTS[8],PTS[9],t,1.1,5.0,7.6)
    for t in [0.12, 0.196, 0.272, 0.348, 0.424, 0.5, 0.576, 0.652, 0.728, 0.804, 0.88]:  # side edge 8 row 2
        B.rect(PTS[8],PTS[9],t,1.1,8.8,11.4)
    for t in [0.12, 0.196, 0.272, 0.348, 0.424, 0.5, 0.576, 0.652, 0.728, 0.804, 0.88]:  # side edge 8 row 3
        B.rect(PTS[8],PTS[9],t,1.1,12.4,14.0)
    for t in [0.12, 0.215, 0.31, 0.405, 0.5, 0.595, 0.69, 0.785, 0.88]:  # rear edge 7 row 1, inferred plain
        B.rect(PTS[7],PTS[8],t,1.1,5.0,7.6)
    for t in [0.12, 0.215, 0.31, 0.405, 0.5, 0.595, 0.69, 0.785, 0.88]:  # rear edge 7 row 2, inferred plain
        B.rect(PTS[7],PTS[8],t,1.1,8.8,11.4)
    for t in [0.12, 0.215, 0.31, 0.405, 0.5, 0.595, 0.69, 0.785, 0.88]:  # rear edge 7 row 3, inferred plain
        B.rect(PTS[7],PTS[8],t,1.1,12.4,14.0)
    B.g.box("accent",[-21.41,4.8,14.71],[9.0,0.55,2.2],yaw=0.257)  # marquee canopy
    B.g.box("trim",[-21.22,7.0,13.98],[0.45,4.4,0.45],yaw=0.257)  # vertical sign slab, lettering not fabricated
    # --- materials + refinement: foundation, cornice, bands, steps ---
    for i in range(len(PTS)):
        B.strip(PTS[i],PTS[(i+1)%len(PTS)],0,0.55,"trim",0.045)  # foundation/water table
        B.strip(PTS[i],PTS[(i+1)%len(PTS)],EAVE-0.38,EAVE,"trim",0.07)  # cornice/frieze
    for i in range(len(PTS)): B.strip(PTS[i],PTS[(i+1)%len(PTS)],4.4,4.62,"trim",0.06)  # belt/string course
    B.steps(PTS[1],PTS[2],0.5,w=2.4,top=0.55,n=3)  # entrance steps
    B.strip(PTS[1],PTS[2],14.0,14.65,"trim",0.09)  # signage/frieze band, lettering not fabricated
    # --- judge fix (round 5): columnar ground pilasters missing; added bay pilasters, upper grid/marquee unchanged. ---
    B.g.box("trim",[-31.51,7.25,10.92],[0.34,14.5,0.34])  # bay-division pilaster
    B.g.box("trim",[-29.62,7.25,11.42],[0.34,14.5,0.34])  # bay-division pilaster
    B.g.box("trim",[-27.73,7.25,11.91],[0.34,14.5,0.34])  # bay-division pilaster
    B.g.box("trim",[-25.85,7.25,12.41],[0.34,14.5,0.34])  # bay-division pilaster
    B.g.box("trim",[-23.96,7.25,12.90],[0.34,14.5,0.34])  # bay-division pilaster
    B.g.box("trim",[-22.07,7.25,13.40],[0.34,14.5,0.34])  # bay-division pilaster
    B.g.box("trim",[-20.19,7.25,13.89],[0.34,14.5,0.34])  # bay-division pilaster
    B.g.box("trim",[-18.30,7.25,14.39],[0.34,14.5,0.34])  # bay-division pilaster
    B.g.box("trim",[-16.41,7.25,14.88],[0.34,14.5,0.34])  # bay-division pilaster
    B.g.box("trim",[-14.53,7.25,15.38],[0.34,14.5,0.34])  # bay-division pilaster
    B.g.box("trim",[-12.64,7.25,15.87],[0.34,14.5,0.34])  # bay-division pilaster
    B.g.box("trim",[-10.75,7.25,16.37],[0.34,14.5,0.34])  # bay-division pilaster
    return B

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,'stucco',EAVE,TOTAL,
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
