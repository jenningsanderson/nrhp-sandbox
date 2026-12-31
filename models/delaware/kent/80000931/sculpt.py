#!/usr/bin/env python3
"""Wyoming Railroad Station (E. Railroad Ave., Wyoming).
Evidence: NPS Text Sec.7 + Photos (8 views/details) viewed. Quote: 'one-sided type, single level, brick passenger depot constructed in 1872'; 'low mass of the 1-story brick building is offset by a regular placement of arch-headed doorways and windows defining three principal chambers'; 'low-hipped composition shingled roof with shallow bracketless eaves'; 'central bay of the building, defined on the facade by a projecting bow-front window, housed the ticket office'; flanking waiting rooms 'each with an arch-headed double door on both facade and rear elevations'; tall two-over-two sash, stretcher-brick arch heads. Photos: long brick depot, hipped roof, central bow/gablet on track facade, arched double doors, 2 windows on end walls, chimney.
MATCH: Top candidate chosen: score 38.7, dist 1.3 m, area 98.9 m2. FOOTPRINT PROBLEM (merged lobe): outline is L-shaped - station rectangle 12.1x6.1 m plus a 6.2x4.0 m lobe on the NE half of the track side, which the rectangular-plan nomination/photos do not show (likely ML merge with canopy/platform or adjacent structure). Model builds the documented rectangular depot + central bow-front, and stage-5 fix removed the invented canopy/platform in the lobe (judge KJ5) and added the documented central bow-front gablet; merged lobe left empty. Identity confident by 1.3 m distance + depot form; second candidate is a large building 10.7 m away.
Frame u at 51.1 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above. No Mapillary used; NPS photos sufficient."""
import math, sys
from pathlib import Path
REF="80000931"; NAME="Wyoming Railroad Station"; GERS="49d94892-f495-480c-b865-ddd2e5796db8"
ANG=51.1; EAVE=4.3; TOTAL=7.3
WALL=[0.52, 0.31, 0.24, 1]; ROOF=[0.27, 0.26, 0.26, 1]; ACCENT=[0.15, 0.17, 0.19, 1]; TEXTURE="brick"
ANCHOR=(-75.55830297142857, 39.1186943)
FOOTPRINTS=[
 {'gersId': '49d94892-f495-480c-b865-ddd2e5796db8', 'version': 4, 'outline': [[-75.5583093, 39.1186971], [-75.5583519, 39.1186558], [-75.5582963, 39.1186213], [-75.5582086, 39.1187063], [-75.5583001, 39.1187631], [-75.5583453, 39.1187194], [-75.5583093, 39.1186971]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("010300000001000000070000005f23ee56bbe352c0a5507177318f4340358a9b09bce352c0883dfe1c308f4340947e6720bbe352c0f40d96fb2e8f4340245690b0b9e352c0222a9ec4318f4340a0b65730bbe352c05d3c17a1338f434005d8ecedbbe352c04c338232328f43405f23ee56bbe352c0a5507177318f4340",-75.55830297142857,39.1186943)
T,_th=uv_transform(ANG)
def at(s,seg,positions,w,h0,h1,kind="rect"):
    """Openings at absolute u/v positions along seg (hand-specified bays)."""
    (x0,y0),(x1,y1)=seg
    for p in positions:
        t=(p-x0)/(x1-x0) if abs(x1-x0)>abs(y1-y0) else (p-y0)/(y1-y0)
        s.win(seg,t,w,h0,h1,kind)

def massing(s):
    s.box(-6.15,6.35,-5.7,1.7,0,0.22,mat='trim')
    s.walls(-5.97,6.15,-5.52,0.62,0,4.3)  # rectangular depot, track facade v=0.62
    s.roof_hip(-5.97,6.15,-5.52,0.62,4.3,5.9,inset=3.0,over=0.55)  # low shallow hip, deep eaves (photos)
    s.prism([(-1.35,0.62),(-1.05,1.32),(-0.35,1.62),(0.55,1.62),(1.25,1.32),(1.55,0.62)],0,4.0)  # faceted bow-front ticket office
    s.roof_gable(-1.35,1.55,0.55,1.62,4.0,5.35,axis="v",over=0.28)  # central bow-front gablet (facade photo)
def openings(s):
    at(s,((-5.97,0.62),(6.15,0.62)),[-3.9,4.1],1.6,0.15,3.1,"door")  # waiting-room double doors, facade
    at(s,((-5.97,0.62),(6.15,0.62)),[-5.2,-2.75,2.95,5.4],0.95,1.0,3.3,"arch")
    at(s,((-0.35,1.62),(0.55,1.62)),[-0.12,0.32],0.62,1.0,3.3,"arch")  # bow-front windows
    at(s,((-5.97,-5.52),(6.15,-5.52)),[-3.9,4.1],1.6,0.15,3.1,"door")  # rear double doors
    at(s,((-5.97,-5.52),(6.15,-5.52)),[-5.2,-1.5,0.1,2.6,5.4],0.95,1.0,3.3,"arch")
    at(s,((-5.97,-5.52),(-5.97,0.62)),[-3.9,-1.0],0.95,1.0,3.3,"arch")  # end walls, 2 windows (photos)
    at(s,((6.15,-5.52),(6.15,0.62)),[-3.9,-1.0],0.95,1.0,3.3,"arch")
def refine(s):
    s.band(-5.97,6.15,-5.52,0.62,3.95,4.3,mat='trim',off=0.08)  # eave course
    s.band(-5.97,6.15,-5.52,0.62,0.22,0.75,mat='trim',off=0.06)  # lighter brick base course (window detail photo)
    s.box(-0.65,0.85,1.6,1.72,3.5,3.92,mat='trim')  # station sign board under gablet (photo; lettering not modelled)
    s.chimney(2.2,-2.45,5.0,7.3,w=0.65)

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.3 m / hip ridge 5.9 m (stage-5 lowered) from Photos proportions (1 story, low hip); Overture height 6.00 m consistent with ridge scale.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
