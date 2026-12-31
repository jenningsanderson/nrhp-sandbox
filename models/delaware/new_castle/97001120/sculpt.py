#!/usr/bin/env python3
"""Penn Farm farmhouse, 807 Frenchtown Pike. Evidence: NPS Text Sec.7 + Photos viewed (south p.3, east/north p.5). Three sections E-W, heights descending: 2-storey 3-bay brick (American common bond, weathered ochre/white paint), 2-storey 4-bay frame (aluminum siding) with 6-bay south porch, 1-storey frame shed with low shed roof; all single pile, brick/shed slightly wider; 6/6 sash, 6-panel front door, east gable 2 attic windows flanking interior chimney, two frame brick chimneys. Barn/granary/outbuildings NOT modelled. MATCH: top candidate chosen (Trustees of the New Castle Commons Office, score 66, dist 22.1m, area 300.4m2, polygon-overlap 1.0) -- its 25m strip is the farmhouse (now Trustees office); 2nd candidate named Penn Farm (179.9m2 rectangle west) is the bank barn, rejected. North block of footprint is a merged later addition, not modelled. Anchor=ring vertex-mean, unverified."""
import math, sys
from pathlib import Path
REF="97001120"; NAME="Penn Farm of the Trustees of the New Castle Common"; GERS="23f6a77e-ebbc-49f7-beed-40ad4cf2ea32"
ANG=-30; EAVE=6.4; TOTAL=10.1
WALL=[0.58, 0.4, 0.34, 1]; ROOF=[0.28, 0.27, 0.26, 1]; ACCENT=[0.14, 0.16, 0.18, 1]; TEXTURE="brick"
ANCHOR=(-75.59226677777778, 39.667245933333334)
FOOTPRINTS=[{'gersId': '23f6a77e-ebbc-49f7-beed-40ad4cf2ea32', 'version': 2, 'outline': [[-75.5923277, 39.667261], [-75.592391, 39.6672861], [-75.5924231, 39.6672345], [-75.5921764, 39.667123], [-75.5921281, 39.6671808], [-75.5922139, 39.6672159], [-75.5921484, 39.6673019], [-75.5922647, 39.6673492], [-75.5923277, 39.667261]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000009000000f40071b2e8e552c0b972f6ce68d5434077dcf0bbe9e552c0a64984a169d5434047f99342eae552c0a721aaf067d54340a2ddd737e6e552c067b4554964d54340ba22426de5e552c07242322e66d54340252f21d5e6e552c084efa25467d543403d1867c2e5e552c082870e266ad54340d14433aae7e552c08181d6b26bd54340f40071b2e8e552c0b972f6ce68d54340",-75.59226677777778,39.667245933333334)
T,_th=uv_transform(ANG)
def W(s,p,q,ts,w,h0,h1,k="rect"):
    for t in ts: s.win((p,q),t,w,h0,h1,k)

def massing(s):
    # footprint uv at -30deg: farmhouse strip u-11..13.9,v-7.9..-0.3;
    # north block u-5.5..5.7,v-0.6..10.4 is a merged later (Trustees office)
    # addition, NOT modelled (flagged in README)
    s.walls(5.0,13.9,-6.6,-0.3,0,6.4)                     # 2-storey 3-bay brick east
    s.roof_gable(5.0,13.9,-6.6,-0.3,6.4,9.2,axis="u",over=0.35)
    s.walls(-6.0,5.0,-6.2,-0.3,0,5.9,mat='trim')          # 2-storey 4-bay frame middle
    s.roof_gable(-6.0,5.0,-6.2,-0.3,5.9,8.4,axis="u",over=0.35,gable='trim')
    s.walls(-11.0,-6.0,-6.6,-0.3,0,3.2,mat='trim')        # 1-storey frame shed west
    s.roof_shed_v(-11.0,-6.0,-6.6,-0.3,3.2,4.1,over=0.25)
    s.box(-8.5,5.0,-7.9,-6.2,0.25,0.45,mat='trim')        # 6-bay south porch deck
    s.roof_shed_v(-8.5,5.0,-8.0,-6.2,3.0,3.6,over=0.12)
    for u in (-8.2,-5.5,-2.8,-0.1,2.6,4.7): s.column(u,-7.7,0.45,3.0,0.09)
def openings(s):
    # south brick: door + 2 windows, 3 above (Photo p.3); north 3+3
    W(s,(5.0,-6.6),(13.9,-6.6),[0.18],1.05,0.25,2.5,"door")
    W(s,(5.0,-6.6),(13.9,-6.6),[0.52,0.84],0.9,0.9,2.7)
    W(s,(5.0,-6.6),(13.9,-6.6),[0.18,0.52,0.84],0.9,4.1,5.7)
    W(s,(13.9,-0.3),(5.0,-0.3),[0.18,0.52,0.84],0.9,0.9,2.7)
    W(s,(13.9,-0.3),(5.0,-0.3),[0.18,0.52,0.84],0.9,4.1,5.7)
    # east gable: 2 first + 2 attic flanking interior chimney (Sec7, Photo p.5)
    W(s,(13.9,-6.6),(13.9,-0.3),[0.28,0.72],0.9,0.9,2.7)
    W(s,(13.9,-6.6),(13.9,-0.3),[0.32,0.68],0.65,7.0,8.0)
    # frame south regular 4-bay under porch, 4 above; north irregular 3-bay
    W(s,(-6.0,-6.2),(5.0,-6.2),[0.14,0.38,0.86],0.9,0.9,2.6)
    W(s,(-6.0,-6.2),(5.0,-6.2),[0.62],1.0,0.45,2.5,"door")
    W(s,(-6.0,-6.2),(5.0,-6.2),[0.14,0.38,0.62,0.86],0.9,3.9,5.4)
    W(s,(5.0,-0.3),(-6.0,-0.3),[0.20,0.52,0.84],0.9,0.9,2.6)
    W(s,(5.0,-0.3),(-6.0,-0.3),[0.20,0.52,0.84],0.9,3.9,5.4)
    # shed south/north/west windows; frame west attic pair
    W(s,(-11.0,-6.6),(-6.0,-6.6),[0.35],0.85,0.9,2.4)
    W(s,(-6.0,-0.3),(-11.0,-0.3),[0.5],0.85,0.9,2.4)
    W(s,(-11.0,-0.3),(-11.0,-6.6),[0.5],0.85,0.9,2.4)
    W(s,(-6.0,-0.3),(-6.0,-6.2),[0.35,0.65],0.55,6.4,7.3)
def refine(s):
    s.chimney(13.4,-3.45,8.0,10.1,w=1.05)                  # brick east interior stack
    s.chimney(-0.5,-3.25,7.4,9.3,w=0.95)                   # frame ridge midpoint
    s.chimney(-5.7,-3.25,7.4,9.3,w=0.95)                   # frame west interior
    s.band(5.0,13.9,-6.6,-0.3,6.15,6.42,mat='trim',off=0.08)   # brick cornice
    s.band(-6.0,5.0,-6.2,-0.3,5.68,5.92,mat='trim',off=0.08)   # frame box cornice
    s.steps(((5.0,-6.6),(13.9,-6.6)),0.18,w=1.8,top=0.45,n=2)

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Brick eave 6.4/ridge 9.2m, chimney 10.1m; frame lower, shed lowest, per Sec.7 descending heights + Photos; no Overture height.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
