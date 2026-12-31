#!/usr/bin/env python3
"""Voshell, John M., House (E of Smyrna, Smyrna).
John M. Voshell House (west side Route 9, E of Smyrna), after 1848. Evidence: NPS Text Sec.7 + Photos 1,3 viewed. 5-bay 2-story brick house, L-shaped, faces south, center hall, rear service wing, 9-course common bond throughout, 6/6 sash with dark shutters, plain Federal entrance 4-panel door + transom, Greek Revival facade porch/portico with square recessed-panel columns and flat roof, heavy Italianate cornice/wide overhang without brackets, interior end chimneys, recent enclosed 1-story porch filling the L (Photo 3, glazed). MATCH: top candidate chosen, exact Overture name, point-in-footprint, score 106.2, dist 0.0 m, area 265.1 m2; footprint is a near-square ML rectangle merging main block + rear wing + enclosed porch + portico, decomposed accordingly. 535.5 m2 candidate north is modern farm buildings, rejected. Anchor unverified.
Frame u at -10 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="83003507"; NAME="Voshell, John M., House"; GERS="3290838a-0a3e-4bf1-b090-2156b25a1dcc"
ANG=-10; EAVE=6.4; TOTAL=10.0
WALL=[0.52,0.3,0.24,1]; ROOF=[0.45,0.44,0.42,1]; ACCENT=[0.13,0.15,0.17,1]; TEXTURE="brick"
ANCHOR=(-75.518196375, 39.30151195)
FOOTPRINTS=[
 {'gersId': '3290838a-0a3e-4bf1-b090-2156b25a1dcc', 'version': 2, 'outline': [[-75.518272, 39.3015973], [-75.5183054, 39.3014519], [-75.5181207, 39.3014266], [-75.5180874, 39.301572], [-75.518272, 39.3015973]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000005000000ae9b525e2be152c0ec0786bd9aa64340c69569ea2be152c096e8d1f995a643405c78b9e328e152c07e92962595a643400fde0d5828e152c0d5b14ae999a64340ae9b525e2be152c0ec0786bd9aa64340",-75.518196375,39.30151195)
T,_th=uv_transform(ANG)

def massing(s):
    s.box(-8.1,8.1,-8.4,7.7,0,0.3,mat='trim')
    s.walls(-7.9,7.9,-7.2,-1.0,0,6.4)  # 5-bay main block, facade south
    s.roof_gable(-7.9,7.9,-7.2,-1.0,6.4,9.5,axis="u",over=0.55)  # wide Italianate overhang
    s.walls(0.8,7.9,-1.0,7.5,0,5.6)  # rear service wing, east arm of L
    s.roof_gable(0.8,7.9,-1.0,7.5,5.6,8.1,axis="v",over=0.45)
    s.walls(-7.0,0.8,-1.0,3.8,0,3.1,mat='trim')  # enclosed porch filling L, pale/glazed
    s.roof_shed_v(-7.0,0.8,-1.0,3.9,3.45,3.1,over=0.15)
    s.box(-1.9,1.9,-8.5,-7.2,0,0.4,mat='trim')  # portico deck
    s.box(-2.05,2.05,-8.65,-7.1,3.35,3.65,mat='trim')  # flat portico roof/cornice
def openings(s):
    W=lambda seg,ts,w,h0,h1,k="rect": [s.win(seg,t,w,h0,h1,k) for t in ts]
    seg=((-7.9,-7.2),(7.9,-7.2))
    W(seg,[0.5],1.15,0.15,2.85,"door")  # 4-panel door + transom
    W(seg,[0.11,0.3,0.7,0.89],0.95,0.95,3.05); W(seg,[0.11,0.3,0.5,0.7,0.89],0.95,3.95,5.85)  # 6/6
    for u in (-7.9,7.9):
        W(((u,-7.2),(u,-1.0)),[0.35,0.7],0.9,1.0,3.0); W(((u,-7.2),(u,-1.0)),[0.35,0.7],0.9,4.0,5.8)
        W(((u,-7.2),(u,-1.0)),[0.42,0.6],0.6,7.0,7.9)  # attic pair Photo 3
    W(((7.9,-1.0),(7.9,7.5)),[0.3,0.65],0.9,1.0,3.0); W(((7.9,-1.0),(7.9,7.5)),[0.3,0.65],0.9,3.7,5.3)
    W(((0.8,7.5),(7.9,7.5)),[0.35,0.7],0.9,1.0,3.0)
    W(((-7.0,3.8),(0.8,3.8)),[0.14,0.32,0.5,0.68,0.86],1.25,0.55,2.75)  # enclosed-porch glazing
    W(((-7.0,-1.0),(-7.0,3.8)),[0.3,0.65],1.1,0.55,2.75)
def refine(s):
    s.band(-7.9,7.9,-7.2,-1.0,6.02,6.42,mat='trim',off=0.16)  # heavy cornice
    s.band(0.8,7.9,-1.0,7.5,5.28,5.6,mat='trim',off=0.12)
    for u in (-7.15,7.15): s.chimney(u,-4.1,6.4,10.0,w=0.9)
    s.chimney(4.35,6.9,5.6,8.7,w=0.8)
    for u in (-1.65,1.65): s.box(u-0.17,u+0.17,-8.45,-8.11,0.4,3.35,mat='trim')  # square portico columns
    s.steps(((-7.9,-7.2),(7.9,-7.2)),0.5,w=2.0,top=0.4,n=2)
    for u in (-6.15,-3.16,3.16,6.15):  # dark shutters flanking facade sash
        for h0,h1 in ((0.95,3.05),(3.95,5.85)):
            s.box(u-0.78,u-0.52,-7.32,-7.18,h0,h1,mat='accent'); s.box(u+0.52,u+0.78,-7.32,-7.18,h0,h1,mat='accent')

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Main eave 6.4/ridge 9.5 m, chimneys 10.0 m from Photos 1,3 (2-story, heavy Italianate cornice); rear wing eave 5.6/ridge 8.1, enclosed porch 3.1 m. Overture height 4.87 m is below eave, not used.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
