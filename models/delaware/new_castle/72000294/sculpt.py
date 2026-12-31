#!/usr/bin/env python3
"""Masonic Hall and Grand Theater (818 N. Market St., Wilmington).
Evidence: NPS Text Sec.7 + Photos viewed (cast-iron facade at night looking east from Market St.; interior balcony). Second Empire Masonic Temple/Grand Opera House (1871, Charles L. Carson): entire facade cast iron on structural steel, originally painted light cream (almost white), first-floor columns covered by modern storefronts, fourth floor capped by slate mansard roof (since oversimplified), bronzed/gilded iron crestings and raised cupola/flagpole removed, 92 by 211 foot four-story structure. Photo facade: ground storefronts with central marquee, two tiers of tall arched windows, mansard dormers, central pedimented pavilion. MATCH: REASSIGNED from top candidate f8b96d69 (score 90.0, point-in-footprint, 1133.9 m2, unnamed sub-footprint of the same building) to candidate 1 e1bc1dff 'Grand Opera House', score 39.7, dist 0.3 m, area 1684.3 m2: its 28.5 x 63.5 m plan (frame 62.7 deg) matches the nomination 92 x 211 ft (28.0 x 64.3 m) and the name; the top footprint is only part of the building. Facade is the v=23.5 end (Market St, NW); west-side notch simplified to full rectangle. Anchor unverified.
Frame u at 62.7 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above. No Mapillary used; NPS photos sufficient."""
import math, sys
from pathlib import Path
REF="72000294"; NAME="Masonic Hall and Grand Theater"; GERS="e1bc1dff-1b3b-40b1-b708-8784cc84fbb4"
ANG=62.7; EAVE=14.5; TOTAL=18.6
WALL=[0.87, 0.83, 0.73, 1]; ROOF=[0.3, 0.32, 0.36, 1]; ACCENT=[0.14, 0.16, 0.2, 1]; TEXTURE="stucco"  # painted cast iron, not stone
ANCHOR=(-75.54857744, 39.74376699)
FOOTPRINTS=[
 {'gersId': 'e1bc1dff-1b3b-40b1-b708-8784cc84fbb4', 'version': 1, 'outline': [[-75.5484921, 39.7439079], [-75.54873, 39.7440017], [-75.548882, 39.7437739], [-75.5488668, 39.7437714], [-75.5487189, 39.743708], [-75.5486441, 39.74368], [-75.5486354, 39.7436931], [-75.5482214, 39.743519], [-75.5480822, 39.7437211], [-75.5485015, 39.7438938], [-75.5484921, 39.7439079]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000b00000052e79b7e1ae352c037dec25f38df434062156f641ee352c08ed59c723bdf43403dd7f7e120e352c0270fb0fb33df43400df736a220e352c09e59b7e633df43409d8ce0351ee352c004e3e0d231df43402da924fc1ce352c03a58ffe730df4340621ba7d71ce352c06461e35531df4340e9fd350f16e352c0317a6ea12bdf434043215dc713e352c02eecc44032df4340a51309a61ae352c03d597be937df434052e79b7e1ae352c037dec25f38df4340",-75.54857744,39.74376699)
T,_th=uv_transform(ANG)

def massing(s):
    s.box(-11.5,17.4,-40.2,23.7,0,0.4,mat='trim')
    s.walls(-11.3,17.2,-40.0,23.5,0,14.5)  # 92x211 ft block, facade v=23.5 (Market St)
    # Stage-5: slate mansard belongs to the Market St facade zone only
    # (front ~10 m), not a hip over the full 63.5 m auditorium depth.
    s.roof_hip(-11.3,17.2,13.5,23.5,14.5,17.9,inset=2.6,over=0.3)  # facade mansard
    s.box(-8.7,14.6,16.1,20.9,17.9,18.15,mat='roof')  # flat mansard top
    s.box(-10.9,16.8,-39.6,13.9,14.5,14.95,mat='roof')  # plain flat auditorium roof behind
def openings(s):
    W=lambda seg,ts,w,h0,h1,k="arch": [s.win(seg,t,w,h0,h1,k) for t in ts]
    fac=((17.2,23.5),(-11.3,23.5))
    bays=[(i+0.5)/13 for i in range(13)]  # 13 regular arched bays in Photo
    W(fac,bays,1.35,5.2,9.2)  # facade tier 2 arched
    W(fac,bays,1.3,10.2,13.8)  # facade tier 3 arched
    W(fac,[0.1,0.28,0.72,0.9],3.4,0.2,4.2,"rect")  # ground storefronts
    W(fac,[0.5],3.2,0.1,4.3,"door")  # central entrance under marquee
    for seg in (((-11.3,23.5),(-11.3,-40.0)),((17.2,-40.0),(17.2,23.5))):  # plain side/party walls: no invented arches
        W(seg,[0.16,0.36,0.56,0.76,0.92],1.15,5.6,8.6,"rect")
        W(seg,[0.16,0.36,0.56,0.76,0.92],1.15,10.6,13.4,"rect")
        W(seg,[0.3,0.65],1.3,0.6,4.0,"rect")
    W(((-11.3,-40.0),(17.2,-40.0)),[0.25,0.5,0.75],1.3,5.6,8.6,"rect")  # plain rear
    W(((-11.3,-40.0),(17.2,-40.0)),[0.5],2.2,0.1,4.0,"door")  # stage/rear door inferred
def refine(s):
    for h0,h1 in ((4.6,5.0),(9.5,9.9),(14.0,14.5)):
        s.band(-11.3,17.2,-40.0,23.5,h0,h1,mat='trim',off=0.16)  # cast-iron facade cornices/string courses
    for i in range(14):  # cast-iron pilasters between the 13 facade bays
        s.column(-11.3+28.5*i/13,23.62,4.9,14.1,0.15)
    s.box(-2.2,8.1,23.5,24.2,14.5,16.6,mat='trim')  # central pedimented pavilion, proud of mansard
    s.roof_gable(-2.2,8.1,23.5,24.2,16.6,18.0,axis="u",over=0.15)  # pediment below centre dormer
    # Photo dormer row: wide triple-light dormers at ends/centre, narrow between
    for u,w in ((-6.7,2.6),(-1.9,1.6),(7.8,1.6),(12.6,2.6)):
        s.dormer(u,22.7,'N',14.75,w=w,h=1.9,depth=1.7)
    s.dormer(2.95,20.6,'N',15.9,w=2.4,h=1.4,depth=1.6)  # centre dormer above pediment, apex = total 18.6
    s.box(-1.6,7.5,23.5,26.2,4.3,4.85,mat='accent')  # theatre marquee (Photo)
    s.column(-1.2,25.8,0,4.3,0.09); s.column(7.1,25.8,0,4.3,0.09)

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Mansard base/eave 14.5 m, total 18.6 m (four stories + slate mansard, Photo proportions; Overture height null, 4 floors). Removed cupola/cresting not modelled.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
