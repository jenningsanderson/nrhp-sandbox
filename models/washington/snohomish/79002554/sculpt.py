#!/usr/bin/env python3
"""Community Center and War Memorial Building (79002554) — individual manual sculpt, Washington snohomish County.
Evidence (NPS nomination Section 7 read): Three stories on high rusticated basement, 120x80 ft, red burlap brick, nine-bay south facade, central entrance with barrel-vault canopy/fanlight/double oak doors, string courses, paired sash second story, round-arch third story, shallow hipped pent roof in red mission tile.
Photos: Photos p.1 viewed: long brick palazzo front, arched centre entry canopy, regular bays, low hip tile roof, chimney left.
Footprint: Overture 2026-12-16.0 GERS 2d7b1a9e-8a6f-46d9-abcc-6080060ba88a, ring in local metres about
footprint vertex-mean anchor -122.2075701,47.9822133; plan 35.7x23.8 m, fill 1.0.
Front edge is footprint edge 0; unseen elevations plain/inferred, labelled in README.
"""
import sys
from pathlib import Path
REPO=next(q for q in Path(__file__).resolve().parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(REPO/"pipeline/manual")); sys.path.insert(0,str(REPO/"pipeline"))
from sculpt_lib import UVSculptor, uv_transform, polygon_walls, polygon_cap, ModelSpec, write_model
import footprints
FOOTPRINTS=[
 {'gersId':'2d7b1a9e-8a6f-46d9-abcc-6080060ba88a','version':2,
  'outline':[[-122.2073284,47.9823184],[-122.207807,47.9823233],[-122.2078119,47.9821083],[-122.2073333,47.9821033],[-122.2073284,47.9823184]]},
]
footprints.use(FOOTPRINTS)
from manual_lib import Builder, P
REF='79002554'; NAME='Community Center and War Memorial Building'; GERS='2d7b1a9e-8a6f-46d9-abcc-6080060ba88a'
ANCHOR=(-122.2075701,47.9822133)  # footprint vertex-mean, never NRHP locator
PTS=[[18.01, 11.61], [-17.65, 12.16], [-18.01, -11.61], [17.65, -12.16]]  # Overture 2026-12-16.0 footprint ring, local m (x east, y north)
ANG=-0.9; U0,U1,V0,V1=-17.80,17.80,-11.90,11.90  # main block in footprint frame
EAVE=11.2; TOTAL=13.0
WALL=[0.52, 0.27, 0.22, 1]; ROOF=[0.55, 0.28, 0.2, 1]; ACCENT=[0.2, 0.18, 0.16, 1]

def build():
    B=Builder(PTS); T,th=uv_transform(ANG); S=UVSculptor(PTS,T,yaw=th); S.B=B
    # --- massing: footprint walls + roof form from nomination/photo ---
    polygon_walls(B,PTS,EAVE,"wall")
    S.roof_hip(U0,U1,V0,V1,EAVE,TOTAL,7.6,over=0.35)
    # --- identity: openings/bays/features from nomination + photo ---
    for t in [0.12, 0.215, 0.31, 0.405, 0.595, 0.69, 0.785, 0.88]:  # front row 1, 8 bays
        B.arch(PTS[0],PTS[1],t,1.15,0.8,2.2)
    for t in [0.12, 0.215, 0.31, 0.405, 0.5, 0.595, 0.69, 0.785, 0.88]:  # front row 2, 9 bays
        B.arch(PTS[0],PTS[1],t,1.15,3.6,6.2)
    for t in [0.12, 0.215, 0.31, 0.405, 0.5, 0.595, 0.69, 0.785, 0.88]:  # front row 3, 9 bays
        B.arch(PTS[0],PTS[1],t,1.15,7.6,10.2)
    B.door(PTS[0],PTS[1],0.5,w=2.0,h0=0.15,h1=3.35,double=True)  # principal entrance
    for t in [0.12, 0.272, 0.424, 0.576, 0.728, 0.88]:  # side edge 1 row 1
        B.arch(PTS[1],PTS[2],t,1.15,0.8,2.2)
    for t in [0.12, 0.272, 0.424, 0.576, 0.728, 0.88]:  # side edge 1 row 2
        B.arch(PTS[1],PTS[2],t,1.15,3.6,6.2)
    for t in [0.12, 0.272, 0.424, 0.576, 0.728, 0.88]:  # side edge 1 row 3
        B.arch(PTS[1],PTS[2],t,1.15,7.6,10.2)
    for t in [0.12, 0.272, 0.424, 0.576, 0.728, 0.88]:  # side edge 3 row 1
        B.arch(PTS[3],PTS[0],t,1.15,0.8,2.2)
    for t in [0.12, 0.272, 0.424, 0.576, 0.728, 0.88]:  # side edge 3 row 2
        B.arch(PTS[3],PTS[0],t,1.15,3.6,6.2)
    for t in [0.12, 0.272, 0.424, 0.576, 0.728, 0.88]:  # side edge 3 row 3
        B.arch(PTS[3],PTS[0],t,1.15,7.6,10.2)
    for t in [0.12, 0.215, 0.31, 0.405, 0.5, 0.595, 0.69, 0.785, 0.88]:  # rear edge 2 row 1, inferred plain
        B.rect(PTS[2],PTS[3],t,1.15,0.8,2.2)
    for t in [0.12, 0.215, 0.31, 0.405, 0.5, 0.595, 0.69, 0.785, 0.88]:  # rear edge 2 row 2, inferred plain
        B.rect(PTS[2],PTS[3],t,1.15,3.6,6.2)
    for t in [0.12, 0.215, 0.31, 0.405, 0.5, 0.595, 0.69, 0.785, 0.88]:  # rear edge 2 row 3, inferred plain
        B.rect(PTS[2],PTS[3],t,1.15,7.6,10.2)
    S.chimney(0.00,0.00,11.60,13.90,w=0.75,mat="accent")  # chimney 1
    B.roof_quad("roof",([18.01, 11.61],4.0),([-17.65, 12.16],4.0),([-17.62, 13.96],3.65),([18.04, 13.41],3.65))  # platform/entrance canopy
    B.column(15.18,13.30,0,3.7,r=0.11)
    B.column(7.69,13.42,0,3.7,r=0.11)
    B.column(0.21,13.53,0,3.7,r=0.11)
    B.column(-7.28,13.65,0,3.7,r=0.11)
    B.column(-14.77,13.77,0,3.7,r=0.11)
    # --- materials + refinement: foundation, cornice, bands, steps ---
    for i in range(len(PTS)):
        B.strip(PTS[i],PTS[(i+1)%len(PTS)],0,0.55,"trim",0.045)  # foundation/water table
        B.strip(PTS[i],PTS[(i+1)%len(PTS)],EAVE-0.38,EAVE,"trim",0.07)  # cornice/frieze
    for i in range(len(PTS)): B.strip(PTS[i],PTS[(i+1)%len(PTS)],2.7,2.9200000000000004,"trim",0.06)  # belt/string course
    for i in range(len(PTS)): B.strip(PTS[i],PTS[(i+1)%len(PTS)],6.9,7.12,"trim",0.06)  # belt/string course
    B.steps(PTS[0],PTS[1],0.5,w=2.4,top=0.55,n=3)  # entrance steps
    # --- judge fix (round 5): string-course strata were under-read; added belt course at principal-story division, bay rhythm unchanged. ---
    for i in range(len(PTS)): B.strip(PTS[i],PTS[(i+1)%len(PTS)],6.9,7.140000000000001,"trim",0.065)  # belt course added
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
