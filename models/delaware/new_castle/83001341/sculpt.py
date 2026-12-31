#!/usr/bin/env python3
"""Steel, James, House (1016 W. Church St., Newark).
Evidence: Text: "eighteenth century main block doubled by a facade addition in the 1880s, rear additions created an overall T-plan...original two story, two bay, double pile, brick dwelling stuccoed, wood-shingled gable roof, interior end chimney at west endwall, nine-over-six first floor, six-over-six second, pent eave on facade, Greek Revival door surround...1880s two story two bay frame wing, balanced four bay facade, two story bay window on endwall, pointed-arch attic window, German siding, two-over-two sash, shutters...rear two story two bay frame wing with interior end chimney, one story pantry later two story, shed-roofed porch along east elevation of rear wing". Photos pp.1,3 viewed (facade; rear/east with dormer and porch).
MATCH: REASSIGNED from top candidates inside the 15.76-acre nominated parcel (scores 60.0/49.0/45.0, unnamed, modern houses on the subdivided parcel) to candidate b3258ab7 named "James Steel House" (score 46.2, dist 102.6 m from the parcel locator point, polygon-overlap 1.00, area 250.8 m2). Corroborated by text: church ~200 ft west of the Steel House, and this footprint sits east of the Head of Christiana footprint; T-plan outline matches. Identity confident by exact name + plan.
Frame u at -2 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="83001341"; NAME="Steel, James, House"; GERS="b3258ab7-e291-4a35-8358-239536e2d0a6"
ANG=-2; EAVE=6.4; TOTAL=10.0
WALL=[0.9, 0.88, 0.82, 1]; ROOF=[0.38, 0.35, 0.32, 1]; ACCENT=[0.12, 0.14, 0.13, 1]; TEXTURE="clapboard"
ANCHOR=(-75.78587096666666, 39.691234466666664)
FOOTPRINTS=[
 {'gersId': 'b3258ab7-e291-4a35-8358-239536e2d0a6', 'version': 2, 'outline': [[-75.7859451, 39.6912501], [-75.7859499, 39.6911444], [-75.785777, 39.6911397], [-75.7857692, 39.6913103], [-75.7858908, 39.6913136], [-75.7858938, 39.6912487], [-75.7859451, 39.6912501]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000007000000e53cadec4cf252c0a96d1ee27ad84340d932cf004df252c02268716b77d84340bc3c9d2b4af252c0cf3b044477d84340100de60a4af252c0a8f11cdb7cd843408c0eed084cf252c0d8a3cbf67cd84340444882154cf252c086f35fd67ad84340e53cadec4cf252c0a96d1ee27ad84340",-75.78587096666666,39.691234466666664)
T,_th=uv_transform(ANG)
def W(s,seg,ts,w,h0,h1,k="rect"):
    for t in ts: s.win(seg,t,w,h0,h1,k)

def massing(s):
    s.box(-6.6,8.6,-10.4,8.9,0,0.3,mat='trim')
    s.walls(-6.4,8.4,-10.2,-0.5,0,6.4)  # facade block: brick west + frame east
    s.roof_gable(-6.4,8.4,-10.2,-0.5,6.4,9.4,axis="u",over=0.4)
    s.walls(-1.6,5.2,-0.5,8.7,0,5.8)  # rear T wing
    s.roof_gable(-1.6,5.2,-0.5,8.7,5.8,8.6,axis="v",over=0.35)
    s.walls(5.2,8.4,1.5,8.7,0,5.4)  # pantry, later two story
    s.roof_shed_u(5.2,8.4,1.5,8.7,6.1,5.4,over=0.25)
    s.walls(8.4,9.15,-7.6,-3.4,0,5.6)  # two-story east bay window
    s.roof_hip(8.4,9.15,-7.6,-3.4,5.6,6.5,0.7,over=0.18)
def openings(s):
    ts=[0.14,0.38,0.62,0.86]
    W(s,((8.4,-10.2),(-6.4,-10.2)),[0.14,0.38,0.62,0.86],1.0,3.9,5.8)
    W(s,((8.4,-10.2),(-6.4,-10.2)),[0.14,0.38,0.86],1.0,1.3,3.4)
    W(s,((8.4,-10.2),(-6.4,-10.2)),[0.62],1.15,0.3,3.3,"door")  # Greek Revival surround door
    W(s,((9.15,-7.6),(9.15,-3.4)),[0.5],1.6,1.2,3.3)
    W(s,((9.15,-7.6),(9.15,-3.4)),[0.5],1.6,3.8,5.5)
    W(s,((8.4,-10.2),(8.4,-7.6)),[0.5],0.8,6.9,8.3,"gothic")  # pointed-arch attic window, east gable
    W(s,((-6.4,-0.5),(-6.4,-10.2)),[0.3,0.7],0.9,1.3,3.4)
    W(s,((-6.4,-0.5),(-6.4,-10.2)),[0.3,0.7],0.9,3.9,5.8)
    W(s,((-1.6,8.7),(-1.6,-0.5)),[0.3,0.7],0.9,1.3,3.3)
    W(s,((-1.6,8.7),(-1.6,-0.5)),[0.3,0.7],0.9,3.8,5.5)
    W(s,((-1.6,8.7),(5.2,8.7)),[0.3,0.7],0.9,1.3,3.3)
    W(s,((-1.6,8.7),(5.2,8.7)),[0.3,0.7],0.9,3.8,5.5)
    W(s,((8.4,1.5),(8.4,8.7)),[0.3,0.7],0.9,1.3,3.3)
    W(s,((8.4,1.5),(8.4,8.7)),[0.3,0.7],0.9,3.8,5.2)
def refine(s):
    s.roof_shed_v(-6.5,1.0,-10.75,-10.05,3.55,3.95,over=0.1)  # pent eave, west facade
    s.box(-1.35,0.15,-10.42,-10.18,0.3,3.55,mat='trim')  # door surround pilasters/cornice mass
    s.band(-6.4,8.4,-10.2,-0.5,6.15,6.4,mat='trim',off=0.08)
    for u in (-4.33,-0.78,2.78,6.33):  # dark shutters, facade
        for h0,h1 in ((1.3,3.4),(3.9,5.8)):
            if h0<2 and abs(u+0.78)<0.1: continue
            s.box(u-0.85,u-0.55,-10.34,-10.2,h0,h1,mat='accent')
            s.box(u+0.55,u+0.85,-10.34,-10.2,h0,h1,mat='accent')
    s.roof_shed_u(8.4,10.0,-0.5,8.7,3.5,3.0,over=0.15)  # shed porch, east of rear wing (Photo p.3)
    for v in (0.2,3.2,6.2,8.4):
        s.column(9.8,v,0,3.0,0.09)
    s.dormer(4.4,5.2,"E",6.3,w=1.1,h=1.3,depth=1.6)
    s.chimney(-5.9,-5.35,8.2,10.0,w=0.95)
    s.chimney(7.9,-5.35,8.2,10.0,w=0.95)
    s.chimney(1.8,8.1,7.4,9.2,w=0.85)

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Main eave 6.4/ridge 9.4 m, rear wing eave 5.8/ridge 8.6 m from Photos pp.1,3; Overture height 5.74 m approx eave of rear wing, not total.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
