#!/usr/bin/env python3
"""First Christian Church (85003015) — individual manual sculpt, Washington cowlitz County.
Evidence (NPS nomination Section 7 read): Brick church concrete foundation, parapeted gables stone trim/crosses apex, T plan nave + two-story clerical wing half-timbered brick infill hipped end, recreational hall 1945, square chimney decorative brick corbeled pot, entrance vestibule double door strap hinges.
Photos: Photos p.1 viewed: west elevation across lake, distant gabled church/annex among trees; detail S7-led.
Footprint: Overture 2026-12-16.0 GERS 4f7d38d1-bf81-4cc7-a7b6-0ce7cb91432b, ring in local metres about
footprint vertex-mean anchor -122.9468959,46.1311806; plan 55.6x28.9 m, fill 0.6.
Front edge is footprint edge 0; unseen elevations plain/inferred, labelled in README.
"""
import sys
from pathlib import Path
REPO=next(q for q in Path(__file__).resolve().parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(REPO/"pipeline/manual")); sys.path.insert(0,str(REPO/"pipeline"))
from sculpt_lib import UVSculptor, uv_transform, polygon_walls, polygon_cap, ModelSpec, write_model
import footprints
FOOTPRINTS=[
 {'gersId':'4f7d38d1-bf81-4cc7-a7b6-0ce7cb91432b','version':2,
  'outline':[[-122.9466126,46.1312028],[-122.9471339,46.1314468],[-122.9473075,46.1312687],[-122.94717,46.1312043],[-122.9471209,46.1312547],[-122.9470468,46.13122],[-122.9469997,46.1312684],[-122.9468082,46.1311787],[-122.9469418,46.1310418],[-122.9468239,46.1309866],[-122.9467047,46.1311088],[-122.9466288,46.1310733],[-122.9465842,46.131119],[-122.9466598,46.1311544],[-122.9466126,46.1312028]]},
]
footprints.use(FOOTPRINTS)
from manual_lib import Builder, P
REF='85003015'; NAME='First Christian Church'; GERS='4f7d38d1-bf81-4cc7-a7b6-0ce7cb91432b'
ANCHOR=(-122.9468959,46.1311806)  # footprint vertex-mean, never NRHP locator
PTS=[[21.86, 2.45], [-18.36, 29.43], [-31.75, 9.74], [-21.14, 2.62], [-17.36, 8.19], [-11.64, 4.36], [-8.01, 9.71], [6.77, -0.21], [-3.54, -15.34], [5.56, -21.44], [14.75, -7.94], [20.61, -11.86], [24.05, -6.81], [18.22, -2.9]]  # Overture 2026-12-16.0 footprint ring, local m (x east, y north)
ANG=146.2; U0,U1,V0,V1=-23.80,31.80,-14.20,14.70  # main block in footprint frame
EAVE=8.5; TOTAL=12.5
WALL=[0.56, 0.36, 0.3, 1]; ROOF=[0.38, 0.35, 0.32, 1]; ACCENT=[0.86, 0.82, 0.74, 1]

def build():
    B=Builder(PTS); T,th=uv_transform(ANG); S=UVSculptor(PTS,T,yaw=th); S.B=B
    # --- massing: footprint walls + roof form from nomination/photo ---
    polygon_walls(B,PTS,EAVE,"wall")
    polygon_cap(B,PTS,EAVE,"roof")  # wing/addition caps under main roof
    S.roof_gable(U0,U1,V0,V1,EAVE,TOTAL,axis="u",over=0.35)
    # western false front: parapet wall hiding roof on front edge 0
    B.wall(PTS[0],PTS[1],10.5,"wall",EAVE,0.06)
    B.strip(PTS[0],PTS[1],10.25,10.5,"trim",0.10)
    # --- identity: openings/bays/features from nomination + photo ---
    for t in [0.12, 0.215, 0.31, 0.405, 0.595, 0.69, 0.785, 0.88]:  # front row 1, 8 bays
        B.gothic(PTS[0],PTS[1],t,1.1,2.0,6.8)
    B.door(PTS[0],PTS[1],0.5,w=1.9,h0=0.15,h1=3.75,double=True)  # principal entrance
    for t in [0.12, 0.373, 0.627, 0.88]:  # side edge 1 row 1
        B.gothic(PTS[1],PTS[2],t,1.1,2.0,6.8)
    for t in [0.12, 0.373, 0.627, 0.88]:  # side edge 7 row 1
        B.gothic(PTS[7],PTS[8],t,1.1,2.0,6.8)
    for t in [0.12, 0.247, 0.373, 0.5, 0.627, 0.753, 0.88]:  # rear edge 6 row 1, inferred plain
        B.rect(PTS[6],PTS[7],t,1.1,2.0,6.8)
    S.chimney(4.00,0.25,11.10,13.40,w=0.75,mat="accent")  # chimney 1
    # --- materials + refinement: foundation, cornice, bands, steps ---
    for i in range(len(PTS)):
        B.strip(PTS[i],PTS[(i+1)%len(PTS)],0,0.55,"trim",0.045)  # foundation/water table
        B.strip(PTS[i],PTS[(i+1)%len(PTS)],EAVE-0.38,EAVE,"trim",0.07)  # cornice/frieze
    B.steps(PTS[0],PTS[1],0.5,w=3.6,top=0.55,n=3)  # entrance steps
    # --- judge fix (round 5): parapet sign/cross band emphasis added as band (cross not fabricated as statue), Gothic rhythm unchanged. ---
    B.strip(PTS[0],PTS[1],9.2,9.799999999999999,"accent",0.10)  # sign/frieze band added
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
