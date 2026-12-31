#!/usr/bin/env python3
"""St. Paul A.M.E. Church (103 W. Mispillion St., Harrington), 1895 vernacular Gothic Revival. Evidence: NPS Text Sec.7 + embedded Photos 1-13 viewed (exterior 1,2,5). One-story frame church, white vinyl over clapboard, steep gable roof, two-story offset corner bell tower with pyramidal bell-cast cap, pent-eave, elongated louvers and double-door entrance with transom, three pointed-arch multi-coloured stained-glass windows on facade and side, enlarged rear chancel/apse with single lancet, one-story lean-to addition. MATCH: top candidate point-in-footprint score 90, area 141.4 m2. Footprint long axis is E-W (14.1 x 10.3 m), but nomination is explicit and internally consistent (south side of W. Mispillion St., north facade, NE tower, east lean-to 30'4x5'7, south apse 14x24, west elevation 3 lancets, parsonage west) and Photos 1-2 (view from NW: NW corner centre, north facade to NE tower, west side receding) confirm it. Stage-5 (judge): model rotated 90 deg to nomination orientation, centred on anchor; it therefore overhangs the merged/swapped ML rectangle N-S and does not fill it E-W -- footprint fit stays poor, map identity correct. Parsonage noncontributing, excluded. Anchor unverified.
Frame u at 0 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="16000726"; NAME="St. Paul A.M.E. Church"; GERS="93220153-37dd-4df7-b199-66736aede81d"
ANG=0; EAVE=3.9; TOTAL=9.35
WALL=[0.93, 0.92, 0.89, 1]; ROOF=[0.32, 0.32, 0.34, 1]; ACCENT=[0.35, 0.45, 0.55, 1]; TEXTURE="clapboard"
ANCHOR=(-75.58309124, 38.92203856)
FOOTPRINTS=[
 {'gersId': '93220153-37dd-4df7-b199-66736aede81d', 'version': 4, 'outline': [[-75.5830276, 38.922076], [-75.5831885, 38.9220742], [-75.5831867, 38.9219824], [-75.5830258, 38.9219842], [-75.5830276, 38.922076]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000500000095aafe5250e552c097361c9606764340d0b9dbf552e552c020be02870676434094fd4eee52e552c069beef84037643405aee714b50e552c0e03609940376434095aafe5250e552c097361c9606764340",-75.58309124,38.92203856)
T,_th=uv_transform(ANG)

def massing(s):
    # Nomination orientation: north facade (+v, to W. Mispillion St.), NE tower,
    # east lean-to (+u), south apse (-v), west elevation 3 lancets. Centred on anchor.
    s.box(-5.25,5.2,-7.15,7.15,0,0.35,mat='trim')       # rough-cast concrete-block foundation
    s.walls(-5.1,3.3,-3.95,4.85,0.3,3.9)                # one-story frame nave, N-S axis
    s.roof_gable(-5.1,3.3,-3.95,4.85,3.9,8.3,axis="v",over=0.45)  # steep gable roof, ridge N-S
    s.walls(-4.2,2.4,-7.0,-3.95,0.3,3.4)                # enlarged chancel / apse, south gable end
    s.roof_gable(-4.2,2.4,-7.0,-3.95,3.4,7.0,axis="v",over=0.4)
    s.walls(3.3,5.05,-5.85,4.15,0.3,2.6)                # one-story lean-to, east elevation
    s.roof_shed_u(3.3,5.05,-5.85,4.15,3.25,2.5,over=0.25)  # slopes down to east
    s.walls(2.55,5.05,4.65,7.0,0.3,6.4)                 # two-story offset NE corner bell tower
    s.pyramid(3.8,5.83,1.55,1.5,6.4,9.0,mat='roof')     # pyramidal cap, bell-cast eaves approx.
    s.cone(3.8,5.83,0.16,8.95,9.35,mat='accent',seg=8)  # apex metal louver (documented)
def openings(s):
    north=((-5.1,4.85),(3.3,4.85))                      # three-bay north facade, wider centre lancet
    s.win(north,0.5,1.05,1.0,3.55,"gothic")
    for u in (-3.6,1.75): s.win(north,(u+5.1)/8.4,0.78,1.0,3.55,"gothic")
    west=((-5.1,4.85),(-5.1,-3.95))                     # three pointed-arch windows, west elevation
    s.win(west,(4.85-0.45)/8.8,1.05,1.0,3.55,"gothic")
    for v in (3.15,-2.25): s.win(west,(4.85-v)/8.8,0.78,1.0,3.55,"gothic")
    s.win(((-4.2,-7.0),(2.4,-7.0)),0.5,0.8,1.1,3.1,"gothic")  # apse rear (south) lancet
    lean=((5.05,4.15),(5.05,-5.85))                     # two 1/1 windows, south end of lean-to (Sec.7)
    for v in (-2.6,-4.8): s.win(lean,(4.15-v)/10.0,0.85,1.05,2.35)
    s.win(((2.55,7.0),(5.05,7.0)),0.5,1.25,0.35,2.75,"door")  # tower double-door + transom, north
    s.win(((2.55,7.0),(5.05,7.0)),0.5,0.62,4.55,5.95,"gothic")  # tower louvers N/E/S (Sec.7)
    s.win(((5.05,7.0),(5.05,4.65)),0.5,0.62,4.55,5.95,"gothic")
    s.win(((5.05,4.65),(2.55,4.65)),0.5,0.62,4.55,5.95,"gothic")
    s.win(((5.05,7.0),(5.05,4.65)),0.5,0.72,1.2,3.2,"gothic")  # tower east lancet (Sec.7)
def refine(s):
    s.band(-5.1,3.3,-3.95,4.85,3.68,3.94,mat='trim',off=0.12)
    s.band(2.55,5.05,4.65,7.0,3.55,3.82,mat='roof',off=0.22)   # pent-eave between tower levels
    s.band(2.55,5.05,4.65,7.0,6.12,6.42,mat='trim',off=0.18)   # bell-cast eave line
    for u,v in ((-5.1,4.85),(-5.1,-3.95),(-4.2,-7.0),(2.4,-7.0)):
        s.box(u-0.1,u+0.1,v-0.1,v+0.1,0.3,3.4,mat='trim')
    s.box(3.15,4.45,6.95,7.8,2.85,3.08,mat='roof')      # pent roof over tower door
    s.steps(((2.55,7.0),(5.05,7.0)),0.5,w=1.7,top=0.38,n=2)
    s.win(((2.4,-7.0),(-4.2,-7.0)),0.5,0.45,5.6,6.25)   # apse apex louver (documented)

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Nave eave 3.9 m, ridge 8.3 m, tower cap 9.35 m from Photos 1-2 proportions and nomination dimensions (tower 8'9 x 7'11); Overture height 3.62 m is eave scale.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
