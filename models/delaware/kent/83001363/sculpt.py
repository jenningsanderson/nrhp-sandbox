#!/usr/bin/env python3
"""Benjamin Blackiston House (Off DE 6, Kenton).
Evidence: Text K-1320: c.1760 '3-bay, 1-1/2-story, frame house on raised brick foundation', Penn plan, enlarged to 6 bays with east gable addition; core 36x18ft, interior gable-end chimneys, Federal dormers by 1803; by 1842 '2-story, 3-bay frame service wing' east gable end; early-20th-c 1-story rear sheds; brick-patterned asphalt shingle siding, metal roof. Photo NW: long north facade, dormers, tall end chimneys, raised brick foundation, vacant/deteriorated.
MATCH: TOP candidate chosen: named 'Benjamin Blackiston House' OSM, score47.9 dist8.1m area134.3m2, 18.5x7.2m rectangle = core+ east wing+rear sheds merged in one outline; core/wing split inferred from 36ft core length. Identity high (name+distance+length).
Frame u at 175 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="83001363"; NAME="Benjamin Blackiston House"; GERS="f468d5b7-85fb-4496-8b40-2944dbf879c3"
ANG=175; EAVE=4.6; TOTAL=8.2
# Stage 5: brick-pattern asphalt-shingle walls in accent slot (flat renders ignore wall
# texture colour); pale gable/dormer cheeks in wall slot; windows in dark roof slot.
WALL=[0.75, 0.7, 0.62, 1]; ROOF=[0.28, 0.28, 0.3, 1]; ACCENT=[0.45, 0.3, 0.24, 1]; TEXTURE="brick"
ANCHOR=(-75.73688603999999, 39.25200206)
FOOTPRINTS=[
 {'gersId': 'f468d5b7-85fb-4496-8b40-2944dbf879c3', 'version': 1, 'outline': [[-75.7369684, 39.2520341], [-75.736976, 39.2519689], [-75.7367625, 39.251954], [-75.7367549, 39.2520192], [-75.7369684, 39.2520341]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000005000000de0b827d2aef52c0087d44a742a04340f67b629d2aef52c0f78d548440a04340d49ae61d27ef52c0560c570740a04340bc2a06fe26ef52c067fb462a42a04340de0b827d2aef52c0087d44a742a04340",-75.73688603999999,39.25200206)
T,_th=uv_transform(ANG)

def massing(s):
    s.box(-11.3,7.6,-3.1,2.8,0,0.9,mat='trim')  # raised whitewashed brick foundation (photo), core+wing only
    s.walls(-4.0,7.4,-2.9,2.6,0.4,4.6,mat='accent'); s.roof_gable(-4.0,7.4,-2.9,2.6,4.6,7.4,axis="u",over=0.35)
    s.walls(-11.1,-4.0,-2.9,2.6,0.4,5.0,mat='accent'); s.roof_gable(-11.1,-4.0,-2.9,2.6,5.0,7.0,axis="u",over=0.3)
    # rear sheds (plural, early-20th-c.): two low grey segments with a gap, not one full-length strip
    for a,b in ((-10.6,-5.2),(-1.6,6.6)):
        s.walls(a,b,2.6,4.35,0.2,2.25,mat='trim'); s.roof_shed_v(a,b,2.6,4.35,2.7,2.25,over=0.12)
def openings(s):
    W=lambda p,q,ts,w,h0,h1,k="rect": [s.win((p,q),t,w,h0,h1,k,mat="roof") for t in ts]
    W((7.4,-2.9),(-4.0,-2.9),[0.22,0.78],0.95,1.1,3.1); W((7.4,-2.9),(-4.0,-2.9),[0.5],1.05,0.7,3.0,"door")
    W((-4.0,-2.9),(-11.1,-2.9),[0.22,0.78],0.9,1.1,2.9); W((-4.0,-2.9),(-11.1,-2.9),[0.22,0.78],0.85,3.5,4.8)
    W((-4.0,-2.9),(-11.1,-2.9),[0.5],1.0,0.7,2.9,"door")
    W((7.4,-2.9),(7.4,2.6),[0.5],0.8,1.2,2.9); W((-11.1,2.6),(-11.1,-2.9),[0.5],0.8,1.2,2.9)
    W((-10.6,4.35),(-5.2,4.35),[0.3,0.7],0.8,0.9,2.0); W((-1.6,4.35),(6.6,4.35),[0.25,0.55,0.85],0.8,0.9,2.0)  # shed windows
def refine(s):
    # Federal dormers enlarged/proud of eave so they read against the roof (photo: 2 on north slope)
    s.dormer(-1.2,-3.05,"S",4.15,w=1.35,h=1.55,depth=2.1); s.dormer(4.2,-3.05,"S",4.15,w=1.35,h=1.55,depth=2.1)
    s.dormer(-1.2,2.75,"N",4.15,w=1.35,h=1.55,depth=2.1); s.dormer(4.2,2.75,"N",4.15,w=1.35,h=1.55,depth=2.1)  # south pair inferred, mirrors north
    s.chimney(6.8,-0.15,6.2,8.2,w=1.0,mat='accent'); s.chimney(-3.5,-0.15,6.2,8.0,w=0.95,mat='accent')
    s.chimney(-10.5,-0.15,5.8,7.6,w=0.85,mat='accent')
    s.band(-4.0,7.4,-2.9,2.6,4.35,4.6,mat='trim',off=0.07)

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Core eave 4.6/ridge 7.4m (1.5-story), wing eave 5.0, chimneys 8.2m from Photo proportions; no Overture height.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
