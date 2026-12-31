#!/usr/bin/env python3
"""St. Mary's School (502 Pine St., Wilmington).
Evidence: Text Sec.7: "three-story square building fronting on Pine Street...57 feet wide by 48-1/2 feet long, five bays wide across the facade and four bays on the side...pressed brick...cornice is bracketed, roof line is low-hipped...brick pilasters separating each bay...six-over-six sash windows with segmental arches...low-hipped roof topped with a rectangular base which once supported a cupola...round arch...fanlight...ST. MARY'S SCHOOL 1866". Photos pp.1-6 viewed (facade from west, door detail, church to north).
MATCH: REASSIGNED from top candidate ab4cd062 (score 35.6, 4.4 m, 130.3 m2, unnamed, far below the documented 57x48.5 ft = 257 m2) to candidate 4109a019 named "Elementary Workshop Montessori School" (score 22.7, dist 17.3 m, area 361.0 m2): the nomination itself names the Elementary Workshop as present occupant of this building, and its anchor matches the published school location. Identity confident by occupant name; footprint oversized (see uncertainties).
Frame u at 63 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="83001339"; NAME="St. Mary's School"; GERS="4109a019-243c-4d36-a74d-b6bc3d28d17c"
ANG=63; EAVE=11.2; TOTAL=13.6
WALL=[0.42, 0.24, 0.2, 1]; ROOF=[0.32, 0.33, 0.35, 1]; ACCENT=[0.14, 0.17, 0.2, 1]; TEXTURE="brick"
ANCHOR=(-75.54422782500001, 39.738854475)
FOOTPRINTS=[
 {'gersId': '4109a019-243c-4d36-a74d-b6bc3d28d17c', 'version': 2, 'outline': [[-75.5442791, 39.7389691], [-75.5443766, 39.7388197], [-75.5441781, 39.7387403], [-75.5440775, 39.7388888], [-75.5442791, 39.7389691]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("010300000001000000050000005d990178d5e252c095a01a8a96de43404b6df310d7e252c0fd91d8a491de4340c3ac61d0d3e252c05e5eca0a8fde4340533f6f2ad2e252c0bab07fe893de43405d990178d5e252c095a01a8a96de4340",-75.54422782500001,39.738854475)
T,_th=uv_transform(ANG)
def W(s,seg,ts,w,h0,h1,k="rect"):
    for t in ts: s.win(seg,t,w,h0,h1,k)

def massing(s):
    s.box(-8.9,8.9,-5.3,9.9,0,0.35,mat='trim')
    s.walls(-8.7,8.7,-5.1,9.7,0,11.2)
    s.roof_hip(-8.7,8.7,-5.1,9.7,11.2,12.8,5.2,over=0.55)
    s.box(-1.6,1.6,0.6,3.8,12.5,13.1,mat='wall')  # cupola base (cupola lost)
def openings(s):
    ts=[0.1,0.3,0.5,0.7,0.9]
    for h0,h1 in ((4.7,7.3),(8.1,10.5)):
        W(s,((-8.7,9.7),(8.7,9.7)),ts,1.05,h0,h1,"arch")
        W(s,((8.7,-5.1),(-8.7,-5.1)),ts,1.05,h0,h1,"arch")
    W(s,((-8.7,9.7),(8.7,9.7)),[0.1,0.3,0.7,0.9],1.05,1.15,3.75,"arch")
    W(s,((-8.7,9.7),(8.7,9.7)),[0.5],1.7,0.3,3.9,"arch")  # arched door + fanlight
    W(s,((8.7,-5.1),(-8.7,-5.1)),[0.3,0.5,0.7],1.0,0.3,3.4,"door")  # rear centre doors
    W(s,((8.7,-5.1),(-8.7,-5.1)),[0.1,0.9],1.05,1.15,3.75,"arch")
    for seg in (((8.7,-5.1),(8.7,9.7)),((-8.7,9.7),(-8.7,-5.1))):
        for h0,h1 in ((1.15,3.75),(4.7,7.3),(8.1,10.5)):
            W(s,seg,[0.14,0.38,0.62,0.86],1.05,h0,h1,"arch")
def refine(s):
    s.band(-8.7,8.7,-5.1,9.7,10.75,11.2,mat='trim',off=0.16)  # box cornice
    s.brackets(((-8.7,9.85),(8.7,9.85)),10.75,n=18)
    s.brackets(((8.85,-5.1),(8.85,9.7)),10.75,n=14); s.brackets(((-8.85,9.7),(-8.85,-5.1)),10.75,n=14)
    for u in (-8.55,-5.22,-1.74,1.74,5.22,8.55):  # facade pilasters
        s.box(u-0.22,u+0.22,9.68,9.92,0.35,10.75,mat='wall')
    for v in (-4.95,-1.25,2.45,6.15,9.55):
        s.box(8.68,8.92,v-0.22,v+0.22,0.35,10.75,mat='wall')
        s.box(-8.92,-8.68,v-0.22,v+0.22,0.35,10.75,mat='wall')
    s.box(-0.75,0.75,9.7,9.86,4.05,4.55,mat='trim')  # 1866 datestone (lettering not modelled)
    s.steps(((-8.7,9.7),(8.7,9.7)),0.5,w=2.2,top=0.35,n=2)
    s.chimney(2.6,-0.6,11.6,13.6,w=0.85)

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 11.2 m / hip ridge 12.8 m from three tall stories in Photos pp.1,5; Overture height 7.40 m rejected as below eave.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
