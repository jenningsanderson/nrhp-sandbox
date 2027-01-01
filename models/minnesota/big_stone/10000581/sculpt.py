#!/usr/bin/env python3
"""St. Pauli Norwegian Evangelical Lutheran Church (10000581), 33022 U.S. HWY 75, Almond Township.
Evidence: 1896 white wood-frame Late Victorian/Gothic church, main body 46x30 ft, 1911 north addition 30x20 ft, front entrance west to US-75, stone foundation, asphalt shingle roof; photo 1 shows tall front tower/steeple. Section 7 summary + Photos viewed.
MATCH: GERS 01975916-82f1-4e1a-8b9c-a320a5d77d2b v4 score 0.0 dist 43.6m area 268.7m2 sources ['Microsoft ML Buildings'] evidence []. awaiting judge; identity_held: score 0/dist 43.6m but sole rural candidate and outline shape (main block + north addition + west tower notch) converges with nomination; ML outline inflated vs 46ft length
Anchor = footprint ring vertex-mean (-96.43113424,45.42652172), never NRHP point [-96.43114753799995, 45.42606387600006].
Frame: u at 0deg, modelled bounds u -6.6..12.4 v -7.4..2.8 m in footprint frame.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="10000581"; NAME="St. Pauli Norwegian Evangelical Lutheran Church"; GERS="01975916-82f1-4e1a-8b9c-a320a5d77d2b"
ANG=0; EAVE=4.5; TOTAL=16.0
U0,U1,V0,V1=-6.6,12.4,-7.4,2.8
WALL=[0.92, 0.9, 0.85, 1]; ROOF=[0.25, 0.24, 0.24, 1]; ACCENT=[0.35, 0.3, 0.25, 1]; TEXTURE="clapboard"
ANCHOR=(-96.43113424,45.42652172)
FOOTPRINTS=[{'gersId': '01975916-82f1-4e1a-8b9c-a320a5d77d2b', 'version': 4, 'outline': [[-96.4309776, 45.4265475], [-96.4310246, 45.4265469], [-96.4310259, 45.4266015], [-96.4311975, 45.4265995], [-96.4311954, 45.426511], [-96.4312544, 45.4265104], [-96.431254, 45.4264934], [-96.4312192, 45.4264938], [-96.4312183, 45.4264552], [-96.4309755, 45.426458], [-96.4309776, 45.4265475]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b000000c0531223951b58c06458c51b99b64640603134e8951b58c0e7dabc1699b64640a70ea8ed951b58c05776c1e09ab646407c2766bd981b58c0b77efacf9ab64640e14b97b4981b58c02f3196e997b6464064100eac991b58c0b2b38de497b646403a9160aa991b58c0dc7af25597b64640115a6a18991b58c030794d5997b64640f3fba314991b58c0c59a801596b646402578431a951b58c00c8ffd2c96b64640c0531223951b58c06458c51b99b64640",-96.43113424,45.42652172)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0,U1,V0,V1,0,EAVE); s.roof_gable(U0,U1,V0,V1,EAVE,8.0,axis='u',over=0.35)
    s.walls(-4.9,8.5,2.8,8.8,0,3.8); s.roof_gable(-4.9,8.5,2.8,8.8,3.8,6.0,axis='v',over=0.3)
    s.walls(-9.2,-6.4,-4.0,-0.6,0,9.0); s.pyramid(-7.8,-2.3,1.7,2.0,9.0,15.2)
    # Stage 2: openings/features
    W=((U0,V1),(U0,V0)); S=((U1,V0),(U0,V0)); N=((U0,V1),(U1,V1))
    s.win(((-9.2,-0.6),(-9.2,-4.0)),0.5,1.3,0.2,2.8,'gothic')
    s.win(((-9.2,-0.6),(-9.2,-4.0)),0.5,0.9,5.2,7.6,'gothic')
    for t in (0.18,0.38,0.58,0.78,0.93):
        s.win(S,t,1.0,1.4,3.9,'gothic')
    for t in (0.08,0.92):
        s.win(N,t,1.0,1.4,3.9,'gothic')
    for t in (0.25,0.5,0.75):
        s.win(((-4.9,8.8),(8.5,8.8)),t,0.95,1.2,3.2,'gothic')
    s.win(((U1,V0),(U1,V1)),0.5,1.2,1.6,4.2,'gothic')
    # Stage 3: materials/refinement
    s.band(-9.2,-6.4,-4.0,-0.6,8.55,9.0,mat='trim',off=0.08)
    s.column(-7.8,-2.3,15.0,16.4,0.05,mat='trim')
    s.box(-8.25,-7.35,-2.36,-2.24,15.75,15.85,mat='trim')
    s.steps(((-9.2,-0.6),(-9.2,-4.0)),0.5,w=2.0,top=0.45,n=3)
    s.band(U0,U1,V0,V1,0,0.55,mat='accent',off=0.05)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.5m, steeple total ~16m from photo proportion; nomination gives plan dims only.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
