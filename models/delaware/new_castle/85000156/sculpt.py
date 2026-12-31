#!/usr/bin/env python3
"""Schagrin, Charles, Building (608 N. Market St., Wilmington).
Evidence: NPS Text Sec.7 + Photos p.1 viewed (Schagrin LEFT, Louis McLane House 606 RIGHT). Early-19th-c. three-story single-bay Flemish-bond brick (mock glazed headers), 1918 facade, 1948 Art Deco remodel: recessed aluminium-frame display storefront, vertical black granite strips to 2nd-floor sill, stucco sign between copper bands, large single-light central window floors 2-3 in stepped concrete frame flanked by downward-chevron bands, pressed-metal cornice on two large modillions + battlement-shaped concrete wall caps hiding flat roof.
MATCH DECISION (merged footprint): top candidate f4cddbbe (score 35.9, dist 4.1 m, 590.6 m2, h 12.51) is the east-side Market frontage block merging 606 McLane (south) + 608 Schagrin (north) - frontage 20.9 m, depth 28.0 m. Schagrin lot is 21 ft (6.4 m) wide x 110.5 ft deep beginning 83 ft from SE corner E.6th/Market, extending easterly; photo shows Schagrin as the narrow northern unit beside wider McLane. Model ONLY the northern 6.4 m strip (u -10.4..-4.0) of the merged footprint; southern remainder is McLane, not modelled. East-side rear footprint e8fbad8f (King St side) and west-side c2ee78ee rejected. Frame u N->S along frontage (242 deg), v east into building; facade v=-14.0. Anchor = merged footprint ring vertex-mean, unverified.
No procedural generator; explicit dimensions from evidence above."""
import sys
from pathlib import Path
REF="85000156"; NAME="Schagrin, Charles, Building"; GERS="f4cddbbe-fbc6-4653-bfb1-18d5c51ae858"
ANG=242; EAVE=11.4; TOTAL=12.0
WALL=[0.45, 0.3, 0.24, 1]; ROOF=[0.32, 0.32, 0.34, 1]; ACCENT=[0.14, 0.14, 0.16, 1]; TEXTURE="brick"
ANCHOR=(-75.5498195, 39.742138975)
FOOTPRINTS=[
 {'gersId': 'f4cddbbe-fbc6-4653-bfb1-18d5c51ae858', 'version': 2, 'outline': [[-75.5499074, 39.742281], [-75.5500217, 39.7421148], [-75.5497316, 39.7419969], [-75.5496173, 39.7421632], [-75.5499074, 39.742281]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000004b5ceae31e352c099b8551003df4340c865378e33e352c055f0259efdde4340fae472cd2ee352c0df9d21c1f9de434036340aee2ce352c0b9252834ffde434004b5ceae31e352c099b8551003df4340",-75.5498195,39.742138975)
T,_th=uv_transform(ANG)

def massing(s):
    s.box(-10.4,-4.0,-14.0,14.0,0,0.3,mat='trim')  # northern 6.4 m strip only
    s.walls(-10.4,-4.0,-14.0,14.0,0,11.4)
    s.box(-10.3,-4.1,-13.9,13.9,11.4,11.6,mat='roof')  # flat roof behind caps
def openings(s):
    F=((-10.4,-14.0),(-4.0,-14.0))
    s.win(F,0.55,3.6,0.3,3.4)  # recessed display window
    s.win(F,0.13,1.1,0.1,3.2,"door")
    for h0,h1 in ((5.0,7.6),(8.2,10.8)):  # large single-light central windows
        s.win(F,0.5,2.3,h0,h1)
    R=((-4.0,14.0),(-10.4,14.0))
    for h0,h1 in ((1.0,3.2),(5.0,7.4),(8.2,10.6)): s.win(R,0.5,1.1,h0,h1)  # rear inferred
def refine(s):
    for u in (-10.15,-4.25):  # black granite strips to 2nd-floor sill
        s.box(u-0.22,u+0.22,-14.08,-13.92,0,5.0,mat='accent')
    s.box(-10.4,-4.0,-14.1,-13.9,3.7,4.6,mat='trim')  # stucco sign between copper bands
    s.box(-10.4,-4.0,-14.12,-13.9,3.62,3.72,mat='accent'); s.box(-10.4,-4.0,-14.12,-13.9,4.58,4.68,mat='accent')
    for u in (-9.55,-4.85):  # chevron bands flanking central window (stacked blocks)
        for i in range(6): s.box(u-0.32,u+0.32,-14.1,-13.9,4.9+i*1.02,5.55+i*1.02,mat='trim')
    for u in (-8.7,-5.7): s.box(u-0.18,u+0.18,-14.1,-13.92,4.85,11.0,mat='trim')  # stepped frame side strips
    s.box(-8.85,-5.55,-14.1,-13.92,10.85,11.05,mat='trim')
    s.band(-10.4,-4.0,-14.0,-13.2,11.05,11.45,mat='accent',off=0.18)  # pressed-metal cornice, front
    for u in (-9.6,-4.8): s.box(u-0.35,u+0.35,-14.35,-13.9,10.45,11.1,mat='trim')  # two modillions
    for u in (-10.0,-8.4,-6.8,-5.2):  # battlement wall caps
        s.box(u-0.55,u+0.55,-14.15,-13.75,11.4,12.0,mat='trim')

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"3-story single-bay; eave 11.4/battlement caps 12.0 m from Photo p.1 vs McLane neighbour; merged-footprint Overture height 12.51 m corroborates.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
