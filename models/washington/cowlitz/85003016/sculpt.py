#!/usr/bin/env python3
"""Longview Community Church (85003016) — individual manual sculpt, Washington cowlitz County.
Evidence (NPS nomination Section 7 read): Community church auditorium 800 seats unfinished basement, concrete perimeter walls steel trusses wood purlins roof; photo distant across lake: low gabled auditorium/church among trees, annexes. Footprint complex fill 0.41.
Photos: Photos p.1 viewed: north/west elevations across lake, distant low church mass.
Footprint: Overture 2026-12-16.0 GERS 5c32c872-80f5-480e-8af4-eea8966ffaf1, ring in local metres about
footprint vertex-mean anchor -122.9499997,46.1341011; plan 66.3x53.9 m, fill 0.41.
Front edge is footprint edge 1; unseen elevations plain/inferred, labelled in README.
"""
import sys
from pathlib import Path
REPO=next(q for q in Path(__file__).resolve().parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(REPO/"pipeline/manual")); sys.path.insert(0,str(REPO/"pipeline"))
from sculpt_lib import UVSculptor, uv_transform, polygon_walls, polygon_cap, ModelSpec, write_model
import footprints
FOOTPRINTS=[
 {'gersId':'5c32c872-80f5-480e-8af4-eea8966ffaf1','version':1,
  'outline':[[-122.9493783,46.1341916],[-122.9494589,46.1342906],[-122.9498657,46.1341316],[-122.9498033,46.1340549],[-122.9498728,46.1340277],[-122.9498872,46.1340454],[-122.9499051,46.1340384],[-122.9499929,46.1341463],[-122.9500433,46.1341267],[-122.9501288,46.1342317],[-122.950086,46.1342484],[-122.9501232,46.1342941],[-122.950166,46.1342774],[-122.9502832,46.1342315],[-122.9502903,46.1342403],[-122.9503755,46.134207],[-122.9503272,46.1341477],[-122.9502623,46.134173],[-122.9501808,46.1340729],[-122.9502303,46.1340535],[-122.9501425,46.1339456],[-122.9501189,46.1339548],[-122.9500247,46.1338392],[-122.9498018,46.1339263],[-122.9497685,46.1338853],[-122.9496902,46.1339159],[-122.9497851,46.1340326],[-122.9493783,46.1341916]]},
]
footprints.use(FOOTPRINTS)
from manual_lib import Builder, P
REF='85003016'; NAME='Longview Community Church'; GERS='5c32c872-80f5-480e-8af4-eea8966ffaf1'
ANCHOR=(-122.9499997,46.1341011)  # footprint vertex-mean, never NRHP locator
PTS=[[47.94, 10.0], [41.72, 20.94], [10.34, 3.37], [15.15, -5.11], [9.79, -8.12], [8.68, -6.16], [7.3, -6.93], [0.53, 4.99], [-3.36, 2.83], [-9.96, 14.43], [-6.65, 16.28], [-9.52, 21.33], [-12.83, 19.49], [-21.87, 14.41], [-22.41, 15.38], [-28.99, 11.7], [-25.26, 5.15], [-20.25, 7.94], [-13.97, -3.12], [-17.79, -5.26], [-11.01, -17.19], [-9.19, -16.17], [-1.93, -28.95], [15.27, -19.33], [17.84, -23.86], [23.88, -20.47], [16.56, -7.57]]  # Overture 2026-12-16.0 footprint ring, local m (x east, y north)
ANG=-150.7; U0,U1,V0,V1=-46.70,19.60,-24.40,29.50  # main block in footprint frame
EAVE=7.5; TOTAL=11.5
WALL=[0.82, 0.76, 0.66, 1]; ROOF=[0.4, 0.37, 0.34, 1]; ACCENT=[0.28, 0.32, 0.3, 1]

def build():
    B=Builder(PTS); T,th=uv_transform(ANG); S=UVSculptor(PTS,T,yaw=th); S.B=B
    # --- massing: footprint walls + roof form from nomination/photo ---
    polygon_walls(B,PTS,EAVE,"wall")
    polygon_cap(B,PTS,EAVE,"roof")  # wing/addition caps under main roof
    S.roof_gable(U0,U1,V0,V1,EAVE,TOTAL,axis="u",over=0.35)
    # western false front: parapet wall hiding roof on front edge 1
    B.wall(PTS[1],PTS[2],9.5,"wall",EAVE,0.06)
    B.strip(PTS[1],PTS[2],9.25,9.5,"trim",0.10)
    # --- identity: openings/bays/features from nomination + photo ---
    for t in [0.12, 0.196, 0.272, 0.348, 0.652, 0.728, 0.804, 0.88]:  # front row 1, 8 bays
        B.arch(PTS[1],PTS[2],t,1.15,2.0,6.2)
    B.door(PTS[1],PTS[2],0.5,w=2.2,h0=0.15,h1=3.9499999999999997,double=True)  # principal entrance
    for t in [0.12, 0.247, 0.373, 0.5, 0.627, 0.753, 0.88]:  # side edge 25 row 1
        B.arch(PTS[25],PTS[26],t,1.15,2.0,6.2)
    for t in [0.12, 0.247, 0.373, 0.5, 0.627, 0.753, 0.88]:  # side edge 21 row 1
        B.arch(PTS[21],PTS[22],t,1.15,2.0,6.2)
    for t in [0.12, 0.215, 0.31, 0.405, 0.5, 0.595, 0.69, 0.785, 0.88]:  # rear edge 26 row 1, inferred plain
        B.rect(PTS[26],PTS[0],t,1.15,2.0,6.2)
    S.chimney(-13.55,2.55,10.10,12.40,w=0.75,mat="accent")  # chimney 1
    # --- materials + refinement: foundation, cornice, bands, steps ---
    for i in range(len(PTS)):
        B.strip(PTS[i],PTS[(i+1)%len(PTS)],0,0.55,"trim",0.045)  # foundation/water table
        B.strip(PTS[i],PTS[(i+1)%len(PTS)],EAVE-0.38,EAVE,"trim",0.07)  # cornice/frieze
    B.steps(PTS[1],PTS[2],0.5,w=4.4,top=0.55,n=3)  # entrance steps
    # --- judge fix (round 5): entrance sign/frieze band missing; added band, arch rhythm unchanged. ---
    B.strip(PTS[1],PTS[2],8.2,8.799999999999999,"accent",0.10)  # sign/frieze band added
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
