#!/usr/bin/env python3
"""Mifflin-Marim Agricultural Complex (DE 9, Dover).
Mifflin-Marim Agricultural Complex dwelling (east side Route 9, Dover vicinity), c.1820, modelled; contributing outbuildings north/east (cow barn, dairy, stable, corncrib/granary, sheds; Photos 3,5) NOT modelled. Evidence: NPS Text Sec.7+continuation + Photos 1,3,5 viewed. Five-bay center-hall 2-story brick dwelling, ell plan with low 2-story rear wing (two rooms, brick bearing wall, north rear porch entrance, rebuilt rear fireplace), raised foundation/full basement, Flemish-bond facade, gable roof, porch across centre bays with pale shutters (Photo 1). MATCH: top candidate chosen, score 39.8, dist 0.2 m, area 95.9 m2, clean 13.2x7.2 m rectangle = main block; second candidate 997c192b (score 31.9, dist 8.1 m, 33.9 m2) immediately east/rear read as the rear wing and included as second FOOTPRINT. 144.2 m2 candidate north is an outbuilding, rejected. Anchor unverified.
Frame u at -69.4 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="84000269"; NAME="Mifflin-Marim Agricultural Complex"; GERS="6e11c64b-e2b6-4f21-9828-4942ee02f977"
ANG=-69.4; EAVE=6.0; TOTAL=9.3
WALL=[0.5,0.29,0.23,1]; ROOF=[0.48,0.47,0.45,1]; ACCENT=[0.16,0.18,0.2,1]; TEXTURE="brick"
ANCHOR=(-75.50123675, 39.2112535)
FOOTPRINTS=[
 {'gersId': '6e11c64b-e2b6-4f21-9828-4942ee02f977', 'version': 4, 'outline': [[-75.5012249, 39.2113208], [-75.5013034, 39.2112977], [-75.5012486, 39.2111862], [-75.5011701, 39.2112093], [-75.5012249, 39.2113208]]},
 {'gersId': '997c192b-9110-4925-a7b7-6d753f2529ef', 'version': 4, 'outline': [[-75.501167, 39.2112213], [-75.5010989, 39.2112502], [-75.5011271, 39.2112902], [-75.5011952, 39.2112613], [-75.501167, 39.2112213]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000005000000375c9a1114e052c0777b5a8f0c9b4340e917db5a15e052c02a9c93cd0b9b43409c0a027514e052c0ea2e3f26089b4340ea4ec12b13e052c0370e06e8089b4340375c9a1114e052c0777b5a8f0c9b4340",-75.50123675,39.2112535)
T,_th=uv_transform(ANG)

def massing(s):
    s.box(-6.7,6.7,-5.3,3.7,0,0.55,mat='trim')  # raised foundation
    s.walls(-6.5,6.5,-3.5,3.5,0.4,6.0)  # 5-bay main block, facade west v=-3.5, u along facade
    s.roof_gable(-6.5,6.5,-3.5,3.5,6.0,8.8,axis="u",over=0.35)
    s.walls(0.4,4.5,3.5,10.8,0,4.6)  # low 2-story rear wing (2nd GERS footprint, east)
    s.roof_gable(0.4,4.5,3.5,10.8,4.6,6.6,axis="v",over=0.3)
    s.box(-3.5,3.5,-5.2,-3.5,0.35,0.7,mat='trim')  # facade porch deck
    s.roof_shed_u(-3.5,3.5,-5.2,-3.4,3.15,3.65,over=0.12)
def openings(s):
    W=lambda seg,ts,w,h0,h1,k="rect": [s.win(seg,t,w,h0,h1,k) for t in ts]
    seg=((6.5,-3.5),(-6.5,-3.5))  # facade, t left-to-right in Photo 1
    W(seg,[0.5],1.1,0.7,3.0,"door")
    W(seg,[0.11,0.3,0.7,0.89],0.95,1.25,3.25); W(seg,[0.11,0.3,0.5,0.7,0.89],0.95,4.05,5.7)
    for u in (-6.5,6.5):
        W(((u,-3.5),(u,3.5)),[0.35,0.7],0.9,1.3,3.2); W(((u,-3.5),(u,3.5)),[0.35,0.7],0.9,4.1,5.7)
    W(((4.5,3.5),(4.5,10.8)),[0.3,0.65],0.85,1.0,2.8); W(((0.4,10.8),(0.4,3.5)),[0.35,0.7],0.85,1.0,2.8)
    W(((0.4,10.8),(4.5,10.8)),[0.5],0.95,0.15,2.4,"door")
def refine(s):
    s.band(-6.5,6.5,-3.5,3.5,5.75,6.0,mat='trim',off=0.09)
    s.chimney(5.9,0,6.0,9.3,w=0.9); s.chimney(-5.9,0,6.0,9.3,w=0.9)
    s.chimney(2.45,10.2,4.6,7.2,w=0.8)  # rebuilt rear-wing fireplace stack
    for u in (-3.3,-1.1,1.1,3.3): s.column(u,-5.0,0.7,3.15,0.09)
    s.steps(((6.5,-3.5),(-6.5,-3.5)),0.5,w=1.8,top=0.7,n=3)
    for u in (-5.07,-2.6,2.6,5.07):  # pale shutters, Photo 1
        s.box(u-0.8,u-0.53,-3.62,-3.48,1.25,3.25,mat='trim'); s.box(u+0.53,u+0.8,-3.62,-3.48,1.25,3.25,mat='trim')

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Main eave 6.0/ridge 8.8 m, chimney 9.3 m from Photo 1 (5-bay 2-story, raised foundation); low 2-story rear wing eave 4.6/ridge 6.6. Overture height 6.97 m sits between eave and ridge, consistent.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
