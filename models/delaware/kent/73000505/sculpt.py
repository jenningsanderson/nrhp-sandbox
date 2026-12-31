#!/usr/bin/env python3
"""Thomas Sutton House (DE 79, with Woodland Beach Wildlife Area, Woodland Beach).
Evidence: NPS Text Sec.7 + 1 Photo viewed. Quote: 'two-story brick house, constructed on a single pile, hall and parlor plan. The stuccoed north frontage features a belt course and a simple box cornice. The facade is composed of three bays. The center entry is surmounted by a rectangular light, but the center bay receives no fenestration on the second floor'; 'To the west is a lower two-story wing... two bays on the first floor, but receives only one window on the second'; completely stuccoed except rear five-course common-bond brick, segmental arches, rear similar to north, rear door to kitchen in west wing. Photo: white stucco main block right with gable roof + end chimneys, lower west wing left, screened porch across wing front.
MATCH: Top candidate chosen: Overture name 'Thomas Sutton House', score 38.8, dist 17.0 m, area 123.1 m2, clean 17.2x7.1 m rectangle. Footprint includes screened porch strip in front of west wing (wing front wall recessed in model, porch fills footprint edge); main/wing split inferred from photo proportions. Identity confident by name+form.
Frame u at 13.7 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above. No Mapillary used; NPS photos sufficient."""
import math, sys
from pathlib import Path
REF="73000505"; NAME="Thomas Sutton House"; GERS="9e1ae216-1d31-43ba-b4fa-8e435e783d19"
ANG=13.7; EAVE=6.2; TOTAL=9.3
WALL=[0.93, 0.91, 0.86, 1]; ROOF=[0.28, 0.26, 0.25, 1]; ACCENT=[0.15, 0.17, 0.18, 1]; TEXTURE="stucco"
ANCHOR=(-75.50595804, 39.3254234)
FOOTPRINTS=[
 {'gersId': '9e1ae216-1d31-43ba-b4fa-8e435e783d19', 'version': 1, 'outline': [[-75.5058883, 39.3254631], [-75.5060825, 39.3254263], [-75.5060626, 39.3253638], [-75.5058685, 39.3254007], [-75.5058883, 39.3254631]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000500000075fb517960e052c003475dc6a8a94340fda4daa763e052c00fe1a991a7a94340a42e635463e052c0b1266085a5a94340e7e4452660e052c03a4ceabaa6a9434075fb517960e052c003475dc6a8a94340",-75.50595804,39.3254234)
T,_th=uv_transform(ANG)
def at(s,seg,positions,w,h0,h1,kind="rect"):
    """Openings at absolute u/v positions along seg (hand-specified bays)."""
    (x0,y0),(x1,y1)=seg
    for p in positions:
        t=(p-x0)/(x1-x0) if abs(x1-x0)>abs(y1-y0) else (p-y0)/(y1-y0)
        s.win(seg,t,w,h0,h1,kind)

def massing(s):
    s.box(-10.5,7.05,-4.45,3.0,0,0.25,mat='trim')
    s.walls(-2.0,6.9,-4.27,2.85,0,6.2)  # main block (east), north front v=2.85
    s.roof_gable(-2.0,6.9,-4.27,2.85,6.2,8.8,axis="u",over=0.35)
    s.walls(-10.34,-2.0,-4.27,0.7,0,5.0)  # lower west wing, front recessed behind porch
    s.roof_gable(-10.34,-2.0,-4.27,0.7,5.0,7.0,axis="u",over=0.35)
def openings(s):
    at(s,((-2.0,2.85),(6.9,2.85)),[2.45],1.15,0.15,2.65,"door")  # center entry, north
    at(s,((-2.0,2.85),(6.9,2.85)),[2.45],1.15,2.75,3.25)  # rectangular light over entry
    at(s,((-2.0,2.85),(6.9,2.85)),[-0.1,5.0],1.0,0.9,2.9)
    at(s,((-2.0,2.85),(6.9,2.85)),[-0.1,5.0],1.0,3.8,5.8)  # no center 2nd-floor window (text)
    at(s,((-10.34,0.7),(-2.0,0.7)),[-8.2],1.05,0.15,2.55,"door")  # wing front, 2 bays
    at(s,((-10.34,0.7),(-2.0,0.7)),[-4.4],0.95,0.9,2.8)
    at(s,((-10.34,0.7),(-2.0,0.7)),[-6.2],0.95,3.4,4.8)  # one wing 2nd-floor window
    at(s,((6.9,-4.27),(6.9,2.85)),[-0.7],0.95,0.9,2.9); at(s,((6.9,-4.27),(6.9,2.85)),[-0.7],0.95,3.8,5.8)
    at(s,((-10.34,-4.27),(-10.34,0.7)),[-1.8],0.9,3.4,4.8)
    at(s,((-2.0,-4.27),(6.9,-4.27)),[-0.1,2.45,5.0],1.0,0.9,2.9)  # rear similar to north
    at(s,((-2.0,-4.27),(6.9,-4.27)),[-0.1,5.0],1.0,3.8,5.8)
    at(s,((-10.34,-4.27),(-2.0,-4.27)),[-6.2],1.05,0.15,2.55,"door")  # rear kitchen door
    at(s,((-10.34,-4.27),(-2.0,-4.27)),[-8.6,-3.8],0.9,0.9,2.8)
def refine(s):
    s.band(-2.0,6.9,-4.27,2.85,3.15,3.4,mat='trim',off=0.09)  # belt course
    s.band(-2.0,6.9,-4.27,2.85,5.85,6.2,mat='trim',off=0.12)  # box cornice
    s.band(-10.34,-2.0,-4.27,0.7,4.7,5.0,mat='trim',off=0.1)
    # screened porch across wing front (photo), filling footprint strip v 0.7..2.85
    s.roof_shed_v(-10.2,-2.2,0.7,2.85,3.45,3.05,over=0.15)
    for u in (-10.0,-7.6,-5.2,-2.8): s.column(u,2.7,0.25,3.05,0.08)
    at(s,((-10.2,2.85),(-2.2,2.85)),[-8.8,-6.2,-3.6],2.1,0.35,2.9)
    s.chimney(-9.9,-1.8,6.0,7.9,w=0.85); s.chimney(-2.3,-0.7,7.6,9.3,w=0.9); s.chimney(6.5,-0.7,7.6,9.3,w=0.9)
    s.steps(((-2.0,2.85),(6.9,2.85)),0.5,w=1.8,top=0.3,n=2)

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Main eave 6.2 m / ridge 8.8 m, wing eave 5.0/ridge 7.0 m from Photo proportions (two-story + lower wing); no Overture height.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
