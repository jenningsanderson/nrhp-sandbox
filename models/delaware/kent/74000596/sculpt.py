#!/usr/bin/env python3
"""Brecknock (0.5 mi. N of Camden off U.S. 13, Camden).
Evidence: NPS Text Sec.7 + Photos (east view, interior, northwest view) viewed. Quote: 'built in four sections, two of brick and two of frame'; oldest one-room common-bond brick section shed-roofed; 1740s two-story brick addition at right angles, shed-roofed; mid-18th-c. frame 2.5-story section, roof raised 'creating a gable roof'; 1880s frame section 'completed the front of the house, taking the same roof pitch'; 'four corner fireplaces, built in outside corners'. East photo: long pale weatherboard front, 2.5 stories, shuttered sash, gable roof, brick chimney; NW photo: brick rear section, massive exterior chimney, shed roof slope, small windows, lean-to porch.
MATCH: Top candidate chosen: exact Overture name 'Brecknock', score 53.4, dist 11.6 m, area 159.9 m2, clean L footprint (front block 14.2x5.4 m + rear wing 10.8x7.7 m). Section split within L inferred from text/photos; front frame block modelled pale (trim mat), rear brick sections in wall brick. Identity confident by exact name.
Frame u at -20.8 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above. No Mapillary used; NPS photos sufficient."""
import math, sys
from pathlib import Path
REF="74000596"; NAME="Brecknock"; GERS="b3ff8409-eb9b-40b8-9cd2-2c799454d838"
ANG=-20.8; EAVE=6.3; TOTAL=9.2
WALL=[0.52, 0.32, 0.25, 1]; ROOF=[0.32, 0.3, 0.29, 1]; ACCENT=[0.16, 0.18, 0.17, 1]; TEXTURE="brick"
ANCHOR=(-75.53581568571428, 39.123849099999994)
FOOTPRINTS=[
 {'gersId': 'b3ff8409-eb9b-40b8-9cd2-2c799454d838', 'version': 2, 'outline': [[-75.5357165, 39.1238707], [-75.5358703, 39.1239163], [-75.5358926, 39.123871], [-75.5358554, 39.12386], [-75.5358876, 39.1237948], [-75.5357709, 39.1237602], [-75.5357165, 39.1238707]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("010300000001000000070000005edbdb2d49e252c060b7befeda8f43407459f1b24be252c07df8437ddc8f4340c7ca79104ce252c01ff64201db8f4340a49872744be252c02ba4fca4da8f43403e1581fb4be252c01ab50c82d88f4340816907124ae252c0f1c5cd5fd78f43405edbdb2d49e252c060b7befeda8f4340",-75.53581568571428,39.123849099999994)
T,_th=uv_transform(ANG)
def at(s,seg,positions,w,h0,h1,kind="rect"):
    """Openings at absolute u/v positions along seg (hand-specified bays)."""
    (x0,y0),(x1,y1)=seg
    for p in positions:
        t=(p-x0)/(x1-x0) if abs(x1-x0)>abs(y1-y0) else (p-y0)/(y1-y0)
        s.win(seg,t,w,h0,h1,kind)

def massing(s):
    s.box(-7.25,7.35,-0.28,5.45,0,0.25,mat='trim')  # stage5: L-plan base, front leg only (notch left open)
    s.box(-3.85,7.29,-8.0,-0.1,0,0.25,mat='trim')  # L-plan base, rear leg
    s.walls(-7.07,7.16,-0.1,5.27,0,6.3,mat='trim')  # frame front sections (pale weatherboard), east front v=5.27
    s.roof_gable(-7.07,7.16,-0.1,5.27,6.3,8.4,axis="u",over=0.35,gable='trim')
    s.walls(-3.67,7.11,-7.82,-0.1,0,5.6)  # brick rear sections (oldest + 1740s addition)
    s.roof_shed_v(-3.67,7.11,-7.82,-0.1,4.6,6.4,over=0.3)  # shed roof rising to front block
def openings(s):
    bays=[-5.6,-3.2,-0.8,1.6,4.0,6.0]
    at(s,((-7.07,5.27),(7.16,5.27)),[0.4],1.1,0.15,2.6,"door")
    at(s,((-7.07,5.27),(7.16,5.27)),[-5.6,-3.2,2.8,5.6],1.0,0.9,2.9)
    at(s,((-7.07,5.27),(7.16,5.27)),bays,1.0,3.8,5.8)
    at(s,((-7.07,-0.1),(-7.07,5.27)),[1.2,3.8],0.95,0.9,2.9)
    at(s,((-7.07,-0.1),(-7.07,5.27)),[2.6],0.9,3.8,5.8)
    at(s,((7.16,-0.1),(7.16,5.27)),[2.6],0.95,0.9,2.9); at(s,((7.16,-0.1),(7.16,5.27)),[2.6],0.9,3.8,5.8)
    at(s,((-3.67,-7.82),(7.11,-7.82)),[-1.5,2.0,5.0],0.85,0.9,2.6)  # brick rear wall, small windows
    at(s,((-3.67,-7.82),(7.11,-7.82)),[0.2,3.8],0.8,3.4,4.7)
    at(s,((-3.67,-7.82),(-3.67,-0.1)),[-5.5,-2.0],0.85,0.9,2.6)
    at(s,((7.11,-7.82),(7.11,-0.1)),[-6.0,-2.5],0.85,0.9,2.6)
    at(s,((7.11,-7.82),(7.11,-0.1)),[-4.2],0.8,3.4,4.7)
def refine(s):
    s.band(-7.07,7.16,-0.1,5.27,5.95,6.3,mat='trim',off=0.1)
    s.box(6.15,7.25,-4.9,-3.5,0,8.2,mat='wall'); s.box(6.35,7.05,-4.7,-3.7,8.2,9.2,mat='wall')  # massive exterior brick chimney (NW photo)
    s.chimney(-6.4,2.6,7.4,8.9,w=0.85)  # front-block end chimney (east photo)
    s.chimney(-3.2,-7.3,4.2,6.0,w=0.9)  # corner fireplace chimney, rear
    s.roof_shed_v(1.5,6.8,-8.32,-7.82,2.9,3.3,over=0.05)  # lean-to porch, rear (NW photo); stage5 projection halved
    for u in (1.8,4.1,6.5): s.column(u,-8.22,0.2,2.9,0.08)
    for u in (-5.6,-3.2,2.8,5.6):  # stage5: shutters, east front ground sash (photo)
        s.box(u-0.78,u-0.53,5.25,5.43,0.9,2.9,mat='accent'); s.box(u+0.53,u+0.78,5.25,5.43,0.9,2.9,mat='accent')
    for u in (-5.6,-3.2,-0.8,1.6,4.0,6.0):  # shutters, east front upper sash (photo)
        s.box(u-0.78,u-0.53,5.25,5.43,3.8,5.8,mat='accent'); s.box(u+0.53,u+0.78,5.25,5.43,3.8,5.8,mat='accent')
    s.steps(((-7.07,5.27),(7.16,5.27)),0.525,w=1.8,top=0.3,n=2)

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Front eave 6.3 m (Overture height 6.31 m) / ridge 8.4 m, rear brick eave 5.6 m, massive chimney 9.2 m, from Photos proportions.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
