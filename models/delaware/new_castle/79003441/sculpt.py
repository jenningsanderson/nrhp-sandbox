#!/usr/bin/env python3
"""Greenbank Historic Area (Boundary Increase) (Greenbank Mill Road, N. of jct. of DE 41 and DE 2, Marshallton).
Evidence: NPS amended Text Sec.7 + Photos (W.G. Philips House, 2300 Greenbank Road) viewed. Quoted: 'The newly added parcel includes the mid-nineteenth-century mill owner's house' across Newport Gap Pike (W.G. Philips House, frame/clapboard, 2-storey 3-bay front + 3-storey hip rear); 'Behind the mill on the same side of Greenbank Road stands the Robert Philips House, a stone structure with a date stone marked "1783"'; 'two-and-a-half stories high with a gable roof pierced by two segmentally-arched dormers on the facade and two gable-roofed dormers on the rear'; 'five-bay facade and a double-pile plan'; 'Victorian porch with its turned posts'; 'Two chimneys break the peak of the roof'.
MATCH: Top candidate is Robert Philips House (score 60.5, dist 9.5 m, polygon-overlap 1.00), a distinct contributing building, NOT the Greenbank Mill footprint already modelled under 73000513 (candidate 3, GERS 3d92342c). Modelled here per tranche instruction. Caveat recorded honestly: the 1979 boundary-increase parcel itself is the W.G. Philips House west across Newport Gap Pike, for which no candidate footprint is in the match data (all 5 candidates are the mill-side complex); W.G. Philips House remains unmodelled pending rematch. Footprint merged eastward: stone house read as west block u-9.4..3.8, v-5.2..6.4 (13.2x11.6 m double-pile); east merged fabric modelled as low shed ranges, flagged.
Frame u at -15 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="79003441"; NAME="Greenbank Historic Area (Boundary Increase)"; GERS="b9a19778-5603-4a51-9895-215e17c9841e"
ANG=-15; EAVE=6.8; TOTAL=10.0
WALL=[0.55, 0.5, 0.44, 1]; ROOF=[0.34, 0.32, 0.3, 1]; ACCENT=[0.16, 0.18, 0.2, 1]; TEXTURE="stone"
ANCHOR=(-75.63322899166667, 39.740657408333334)
FOOTPRINTS=[
 {'gersId': 'b9a19778-5603-4a51-9895-215e17c9841e', 'version': 2, 'outline': [[-75.6333162, 39.7405816], [-75.6331043, 39.7405383], [-75.6330587, 39.7406621], [-75.633174, 39.7406837], [-75.6331673, 39.7407033], [-75.6332518, 39.7407219], [-75.6332571, 39.7407074], [-75.6333215, 39.7407208], [-75.6333349, 39.7406806], [-75.6332196, 39.7406538], [-75.6332384, 39.7406105], [-75.6333041, 39.7406249], [-75.6333162, 39.7405816]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000d000000bac1ab4088e852c07a02bc60cbde43403fdde5c784e852c0bcf781f5c9de4340b13ca30884e852c07f710404cede43405cab3dec85e852c0131736b9cede4340629923d085e852c007c5a05dcfde434085c88e3287e852c02af7a7f9cfde43406d9dc94887e852c0dd730580cfde4340a296e65688e852c0c5bb6df0cfde434096ba1a8f88e852c00de4349fcede4340eb4b80ab86e852c03d5464becdde434091a45afa86e852c080492a53ccde43400e7beb0d88e852c0380df6cbccde4340bac1ab4088e852c07a02bc60cbde4340",-75.63322899166667,39.740657408333334)
T,_th=uv_transform(ANG)
def massing(s):
 s.walls(-9.4,3.8,-5.2,6.4,0,6.8); s.roof_gable(-9.4,3.8,-5.2,6.4,6.8,9.6,axis='u',over=0.35)  # Robert Philips House
 s.walls(3.8,13.9,-9.9,4.2,0,2.8); s.roof_shed_v(3.8,13.9,-9.9,4.2,2.8,3.6)  # east merged fabric, subordinate
 s.walls(-9.4,3.8,6.4,8.0,0,0.35,mat='trim')  # porch deck

def openings(s):
 for t in (0.14,0.32,0.5,0.68,0.86):
  s.win(((-9.4,6.4),(3.8,6.4)),t,0.95,4.2,6.1)  # facade upper: five windows
  s.win(((3.8,-5.2),(-9.4,-5.2)),t,0.95,1.1,3.1); s.win(((3.8,-5.2),(-9.4,-5.2)),t,0.9,4.2,6.0)
 for t in (0.32,0.5,0.68): s.win(((-9.4,6.4),(3.8,6.4)),t,1.0,1.1,3.2)  # facade ground centre three windows
 # Facade ground = exactly five bays: door-window-window-window-door (Sec.7: doors at south/north ends)
 s.win(((-9.4,6.4),(3.8,6.4)),0.14,1.15,0.2,2.9,'door'); s.win(((-9.4,6.4),(3.8,6.4)),0.86,1.15,0.2,2.9,'door')
 for t in (0.3,0.7):
  s.win(((3.8,-5.2),(3.8,6.4)),t,0.9,1.2,3.0); s.win(((-9.4,6.4),(-9.4,-5.2)),t,0.9,1.2,3.0)
 for t in (0.25,0.55,0.85): s.win(((13.9,-9.9),(3.8,-9.9)),t,1.0,0.8,2.3)

def refine(s):
 s.band(-9.4,3.8,-5.2,6.4,6.5,6.8,mat='trim',off=0.1)  # box cornice
 s.chimney(-6.0,0.6,8.2,10.0,w=0.9); s.chimney(1.0,0.6,8.2,10.0,w=0.9)  # two chimneys break the peak
 s.dormer(-5.5,6.1,'N',6.9,w=1.1,h=1.3); s.dormer(-0.5,6.1,'N',6.9,w=1.1,h=1.3)  # facade dormers
 s.dormer(-5.5,-4.9,'S',6.9,w=1.1,h=1.3); s.dormer(-0.5,-4.9,'S',6.9,w=1.1,h=1.3)  # rear dormers
 # Victorian porch across facade: shed roof on turned posts (columns)
 s.roof_shed_v(-9.4,3.8,6.4,8.1,3.7,3.25)
 for u in (-9.0,-6.2,-3.4,-0.6,2.2,3.5): s.column(u,7.85,0.35,3.3,0.09)
 s.steps(((-9.4,6.4),(3.8,6.4)),0.14,w=2.4,top=0.35,n=2)  # steps at main (south-end) door, not centre window

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.8/ridge 9.6 m, chimneys 10.0 m from 2.5-storey stone house text; Overture height 4.69 m is below eave, not used.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
