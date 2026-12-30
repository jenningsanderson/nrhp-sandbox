#!/usr/bin/env python3
"""Federal Building and Post Office (90 N. Maine St., Fallon).
Evidence: Federal Building and Post Office (1928-29, Wetmore/Simon), 90 N Maine St, Fallon. Evidence: NPS Text Section 7 read in full; Photos PDF NOT digitized (1 p. placeholder), no Mapillary used - text is bay-by-bay complete. Two stories on raised basement, one-story rear (east) el with covered loading dock/ramp, red brick common bond, nearly flat parapet roof asphalt, limestone water table/sills, terra-cotta dentil cornice between floors and parapet cornice, west facade five bays with projecting end bays, three central arched openings with keystones/roundels, 6/12 sash, U.S. POST OFFICE inscription (not modelled), paired 6/6 second floor, north/south three bays, east el triple 9/9 windows and loading doors with canopy, brick vent stack NE.
MATCH: Chosen d4905fbc (378 m2, point-in, score 90, ML); outline shows main block west + rear el east, converging with Section 7 plan. Duplicate-GERS note: same GERS appears as candidate for Maine Street Historic District 100004098 (district, not sculpted) - no duplicate model. Anchor = ring vertex-mean.
Frame u at 0 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="06000109"; NAME="Federal Building and Post Office"; GERS="d4905fbc-c62c-48f6-803a-cad97b188483"
ANG=0; EAVE=8.6; TOTAL=9.4
WALL=[0.6, 0.34, 0.27, 1]; ROOF=[0.36, 0.35, 0.34, 1]; ACCENT=[0.78, 0.76, 0.7, 1]; TEXTURE="brick"
ANCHOR=(-118.77667031666665, 39.47594383333333)
FOOTPRINTS=[
 {'gersId': 'd4905fbc-c62c-48f6-803a-cad97b188483', 'version': 4, 'outline': [[-118.776689, 39.4760489], [-118.7768312, 39.4760486], [-118.7768304, 39.4758436], [-118.7766936, 39.4758439], [-118.7766938, 39.4758853], [-118.7766214, 39.4758855], [-118.7766215, 39.4759165], [-118.7765652, 39.4759166], [-118.7765653, 39.4759643], [-118.7766217, 39.4759641], [-118.7766218, 39.4760044], [-118.7766889, 39.4760043], [-118.776689, 39.4760489]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d0000006e8ac745b5b15dc0fd659c2befbc4340cca0359ab7b15dc03e271829efbc434078a2da96b7b15dc065016e71e8bc4340cdc01259b5b15dc02440f273e8bc43406280e959b5b15dc0d6123ccfe9bc4340eb973e2ab4b15dc0ff91e9d0e9bc4340b6f7a92ab4b15dc03a90f5d4eabc43408c4d863eb3b15dc0cf4fccd5eabc434057adf13eb3b15dc02248ef65ecbc43404bb7802bb4b15dc0f8c84164ecbc43401517ec2bb4b15dc0456051b6edbc4340a32a5c45b5b15dc0b0a07ab5edbc43406e8ac745b5b15dc0fd659c2befbc4340",-118.77667031666665,39.47594383333333)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(p,q,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win((p,q),t,w,h0,h1,kind)
    s.box(-9,9,-11.5,11.5,0,1.2,mat='trim')  # raised basement
    s.walls(-8.8,3,-11.3,11.3,1.2,8.6)  # main block, long N-S
    s.box(-9.1,3.3,-11.6,11.6,8.6,8.95,mat='roof')
    s.walls(3,13.8,-6.5,6.5,1.2,5.2)  # one-story east el
    s.box(2.8,14.0,-6.7,6.7,5.2,5.55,mat='roof')
    s.walls(-9.4,-8.8,-11.3,-7.5,1.2,8.6,sides='W'); s.walls(-9.4,-8.8,7.5,11.3,1.2,8.6,sides='W')  # projecting end bays
    W((-8.8,-11.3),(-8.8,11.3),[0.36,0.5,0.64],1.7,1.3,5.1,'arch')
    W((-8.8,-11.3),(-8.8,11.3),[0.1,0.9],1.25,1.7,4.9); W((-8.8,-11.3),(-8.8,11.3),[0.1,0.36,0.5,0.64,0.9],1.2,5.9,8.1)
    W((-8.8,11.3),(3,11.3),[0.22,0.5,0.78],1.2,1.7,4.9); W((-8.8,11.3),(3,11.3),[0.22,0.5,0.78],1.2,5.9,8.1)
    W((3,-11.3),(-8.8,-11.3),[0.22,0.5,0.78],1.2,1.7,4.9); W((3,-11.3),(-8.8,-11.3),[0.22,0.5,0.78],1.2,5.9,8.1)
    W((3,-6.5),(13.8,-6.5),[0.3,0.5,0.7],1.15,1.8,4.7); W((13.8,6.5),(3,6.5),[0.3,0.5,0.7],1.15,1.8,4.7)
    W((13.8,-6.5),(13.8,6.5),[0.38,0.62],2.0,1.25,4.3,'door'); W((13.8,-6.5),(13.8,6.5),[0.12,0.88],1.15,1.8,4.7)
    s.band(-8.8,3,-11.3,11.3,5.35,5.75,mat='trim',off=0.1)  # terra-cotta dentil cornice
    s.band(-8.8,3,-11.3,11.3,8.25,8.6,mat='trim',off=0.1)
    s.band(-8.8,3,-11.3,11.3,1.2,1.65,mat='trim',off=0.08)  # limestone water table
    s.win(((-8.8,-11.3),(-8.8,11.3)),0.43,0.65,5.0,5.65,'disc'); s.win(((-8.8,-11.3),(-8.8,11.3)),0.57,0.65,5.0,5.65,'disc')  # roundels
    s.box(-9.25,-8.95,-2.2,2.2,5.15,5.6,mat='trim')  # inscription band, lettering not modelled
    s.chimney(1.5,9.5,8.9,10.1,0.9,mat='wall')  # NE vent stack
    s.steps(((-8.8,-11.3),(-8.8,11.3)),0.5,w=4.2,top=1.2,n=6)
    s.box(13.8,15.2,-3.2,3.2,4.45,4.65,mat='accent')  # loading canopy
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave/parapet 8.6, vent stack 9.4 m from two-story+raised-basement form; Overture height 7.4 m noted as ML eave approx.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
