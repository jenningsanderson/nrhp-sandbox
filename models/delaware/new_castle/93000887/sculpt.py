#!/usr/bin/env python3
"""Pyle, Joshua, House and Wagon Barn (2603 Foulk Rd., Brandywine Hundred, Wilmington).
Evidence: NPS Text Sec.7 + Photos viewed in cache-NC34. Sec.7: c.1840 stone two-story centre-hall double-pile house 38x30 ft (south facade, east endwall to Foulk Rd, c.1900 wraparound porch, stuccoed/whitewashed, 6/6 sash, paired parapet chimneys, pedimented dormers) AND adjacent bi-level Wagon Barn between house east endwall and Foulk Rd, 22x30 ft, gable-roofed, stone on three sides stuccoed/whitewashed, frame east endwall with whitewashed vertical boards, wagon entrance east (sliding garage door replacing side-hinged doors), two 9-light casements upper east, upper level accessed west (batten door, 3/6 sash either side, five stairs), south lower batten door. Photos pp.1,3 (house+barn),5,7,9 house, 29 wagon barn upper level, 31 barn upper door viewed.
MATCH: Top candidate kept (score 37.0>=34): named 'Joshua Pyle Wagon Barn', 20.6 m, 193.6 m2, east/north of NRHP point toward road, consistent with barn position; complex modelled as matched building only (barn), house flagged not modelled (unnamed candidate 801d3707 west is presumably house). Footprint 15.0x12.8 m is far larger than documented 22x30 ft (6.7x9.1 m) — oversize flagged; model rooted in footprint per system, proportions stretched.
Frame u at 4.4 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above. Status held, pending independent judge. Stage-5 fix (NF36, judge NJ33): barn rebuilt at documented 22x30 ft (6.71x9.14 m) instead of stretched to the 15.0x12.8 m oversize footprint, east frame endwall kept at footprint/road edge, invented north/south windows removed, banked west/north grade + raised upper west door added; dwelling house still not modelled (matched GERS is barn only, house is a separate footprint)."""
import math, sys
from pathlib import Path
REF="93000887"; NAME="Pyle, Joshua, House and Wagon Barn"; GERS="b833c566-cab3-496c-9659-4e9f6fca1d73"
ANG=4.4; EAVE=4.6; TOTAL=7.0
WALL=[0.88, 0.85, 0.78, 1]; ROOF=[0.25, 0.25, 0.26, 1]; ACCENT=[0.15, 0.14, 0.12, 1]; TEXTURE="stone"
ANCHOR=(-75.50027434, 39.82916116)
FOOTPRINTS=[
 {'gersId': 'b833c566-cab3-496c-9659-4e9f6fca1d73', 'version': 2, 'outline': [[-75.5003489, 39.829203], [-75.5003373, 39.829088], [-75.5001625, 39.8290984], [-75.5001741, 39.8292134], [-75.5003489, 39.829203]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000005000000bc8564b705e052c05f5feb5223ea4340031ebd8605e052c0c6c03a8e1fea4340e10b93a902e052c03d9578e51fea434099733ada02e052c0d63329aa23ea4340bc8564b705e052c05f5feb5223ea4340",-75.50027434,39.82916116)
T,_th=uv_transform(ANG)

# Documented 22x30 ft barn (6.71x9.14 m), NOT the 15.0x12.8 m footprint:
# east frame endwall at footprint east/road edge u=9.0, v centred on footprint.
U0,U1,V0,V1=-0.14,9.0,-4.63,2.08
def massing(s):
    s.box(U0-0.2,U1+0.2,V0-0.2,V1+0.2,0,0.4,mat='trim')  # stone plinth
    s.walls(U0,U1,V0,V1,0,4.6)  # bi-level wagon barn, long axis E-W
    s.roof_gable(U0,U1,V0,V1,4.6,7.0,axis="u",over=0.3)
    # Banked grade (hill rises north/west, Sec.7): stepped stone/earth bank
    # so west reads one story, east/south lower level exposed to road.
    s.box(U0-2.1,U0,V0,V1,0,1.35,mat='trim')  # west bank, upper-door grade
    s.box(U0-3.1,U0-2.1,V0,V1,0,0.8,mat='trim')
    s.box(U0,U1,V1,V1+1.1,0,1.0,mat='trim')  # north bank
    s.box(U0,U1,V1+1.1,V1+2.0,0,0.5,mat='trim')
def openings(s):
    E=((U1,V0),(U1,V1)); W=((U0,V1),(U0,V0)); S=((U1,V0),(U0,V0))
    s.box(U1+0.09,U1+0.16,-2.98,0.43,0.15,2.6,mat='accent')  # east wagon sliding door, proud of frame endwall
    for t in (0.36,0.64): s.win(E,t,0.85,4.85,5.85)  # upper 9-light casements in gable
    s.box(U0-0.14,U0-0.01,-1.78,-0.78,2.3,4.4,mat='accent')  # west upper batten door, no transom (Photo p.31)
    for t in (0.30,0.70): s.win(W,t,0.8,2.95,4.05)  # 3/6 sash either side, Photo p.29
    for i in range(5):  # five wooden stairs bank grade 1.35 -> sill 2.3, Photo p.31
        s.box(U0-0.32*(i+1),U0-0.32*i,-1.85,-0.70,1.35,2.3-0.19*i,mat='trim')
    s.box(2.86,3.81,V0-0.14,V0-0.01,0.15,2.25,mat='accent')  # south lower batten door, only south opening
    # No north/south windows: none documented (stage-3 inventions removed).
def refine(s):
    s.box(U1-0.04,U1+0.09,V0,V1,0,4.6,mat='trim')  # frame east endwall, vertical boards
    s.band(U0,U1,V0,V1,4.35,4.62,mat='trim',off=0.09)  # eave course
    for v in (V0,V1): s.box(U1-0.1,U1+0.12,v-0.14,v+0.14,0,4.6,mat='accent')  # corner boards
    s.box(U1+0.16,U1+0.22,-1.38,-1.18,0.15,2.6,mat='trim')  # sliding-door centre seam
    s.box(U1+0.09,U1+0.22,-3.1,0.55,2.6,2.77,mat='accent')  # sliding-door track

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Wagon barn eave 4.6 m, gable ridge 7.0 m from bi-level two-storey section + Photos pp.3,29; Overture height 5.25 m between eave and ridge, not used as total.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
