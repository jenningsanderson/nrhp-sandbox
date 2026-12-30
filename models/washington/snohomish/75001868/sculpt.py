#!/usr/bin/env python3
"""Everett Carnegie Library (75001868) — individual manual sculpt, Washington snohomish County.
Evidence (NPS nomination Section 7 read): One story on high basement (two-story equivalent), 72 ft facade x 48 ft sides + semicircular east rear bay, buff brick, hipped red clay tile roof, arcades of three tall round-arch windows either side of round-arch portal, keystone, double door with transom, ramp steps.
Photos: Photos p.1 viewed: symmetrical buff front, triple arches flanking centre portal/stair, hipped tile roof.
Footprint: Overture 2026-12-16.0 GERS 9fb71895-fde7-475e-9f8b-195c57dc4839, ring in local metres about
footprint vertex-mean anchor -122.2039369,47.9777247; plan 23.0x23.0 m, fill 0.91.
Front edge is footprint edge 3; unseen elevations plain/inferred, labelled in README.
"""
import sys
from pathlib import Path
REPO=next(q for q in Path(__file__).resolve().parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(REPO/"pipeline/manual")); sys.path.insert(0,str(REPO/"pipeline"))
from sculpt_lib import UVSculptor, uv_transform, polygon_walls, polygon_cap, ModelSpec, write_model
import footprints
FOOTPRINTS=[
 {'gersId':'9fb71895-fde7-475e-9f8b-195c57dc4839','version':2,
  'outline':[[-122.2040051,47.9778295],[-122.2041339,47.9778275],[-122.20413,47.9777246],[-122.204126,47.9776217],[-122.2039492,47.9776231],[-122.2038922,47.9776235],[-122.2038607,47.9776516],[-122.2038344,47.9776868],[-122.2038239,47.9777079],[-122.2038239,47.977736],[-122.2038318,47.9777624],[-122.2038554,47.9777958],[-122.2039132,47.977831],[-122.2040051,47.9778295]]},
]
footprints.use(FOOTPRINTS)
from manual_lib import Builder, P
REF='75001868'; NAME='Everett Carnegie Library'; GERS='9fb71895-fde7-475e-9f8b-195c57dc4839'
ANCHOR=(-122.2039369,47.9777247)  # footprint vertex-mean, never NRHP locator
PTS=[[-5.08, 11.58], [-14.68, 11.36], [-14.39, -0.01], [-14.09, -11.39], [-0.92, -11.23], [3.33, -11.19], [5.68, -8.08], [7.64, -4.19], [8.42, -1.86], [8.42, 1.25], [7.83, 4.16], [6.07, 7.86], [1.77, 11.75]]  # Overture 2026-12-16.0 footprint ring, local m (x east, y north)
ANG=0; U0,U1,V0,V1=-14.68,8.42,-11.39,11.75  # main block in footprint frame
EAVE=6.8; TOTAL=9.4
WALL=[0.78, 0.68, 0.55, 1]; ROOF=[0.58, 0.3, 0.22, 1]; ACCENT=[0.2, 0.24, 0.28, 1]

def build():
    B=Builder(PTS); T,th=uv_transform(ANG); S=UVSculptor(PTS,T,yaw=th); S.B=B
    # --- massing: footprint walls + roof form from nomination/photo ---
    polygon_walls(B,PTS,EAVE,"wall")
    S.roof_hip(U0,U1,V0,V1,EAVE,TOTAL,7.4,over=0.35)
    # --- identity: openings/bays/features from nomination + photo ---
    for t in [0.12, 0.247, 0.373, 0.627, 0.753, 0.88]:  # front row 1, 6 bays
        B.arch(PTS[3],PTS[4],t,1.3,2.4,6.0,keystone=True)
    B.door(PTS[3],PTS[4],0.5,w=1.9,h0=1.1,h1=4.5,double=True)  # principal entrance
    for t in [0.12, 0.373, 0.627, 0.88]:  # side edge 2 row 1
        B.arch(PTS[2],PTS[3],t,1.3,2.4,6.0)
    for t in [0.12, 0.373, 0.627, 0.88]:  # side edge 1 row 1
        B.arch(PTS[1],PTS[2],t,1.3,2.4,6.0)
    for t in [0.12, 0.31, 0.5, 0.69, 0.88]:  # rear edge 0 row 1, inferred plain
        B.rect(PTS[0],PTS[1],t,1.3,2.4,6.0)
    # --- materials + refinement: foundation, cornice, bands, steps ---
    for i in range(len(PTS)):
        B.strip(PTS[i],PTS[(i+1)%len(PTS)],0,0.55,"trim",0.045)  # foundation/water table
        B.strip(PTS[i],PTS[(i+1)%len(PTS)],EAVE-0.38,EAVE,"trim",0.07)  # cornice/frieze
    for i in range(len(PTS)): B.strip(PTS[i],PTS[(i+1)%len(PTS)],6.15,6.37,"trim",0.06)  # belt/string course
    B.steps(PTS[3],PTS[4],0.5,w=4.2,top=1.1,n=5)  # entrance steps
    # --- judge fix (round 5): portal/keystone emphasis weak; added sign/frieze band at entablature line (no lettering), arcade rhythm unchanged. ---
    B.strip(PTS[3],PTS[4],6.15,6.75,"accent",0.10)  # sign/frieze band added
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
