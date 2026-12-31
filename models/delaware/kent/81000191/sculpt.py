#!/usr/bin/env python3
"""Felton Railroad Station (E. Railroad Ave., Felton). Evidence: NPS Text Sec.7 + Photos viewed (facade/north/south/rear, window/door details, c.1890 view, supplementary SE/NW). 1868 one-story brick 'truncated Italianate' depot, approx 50x24 ft, low-hipped roof, regular round-headed doors/windows, projecting double header-brick arches, central projecting bow-front ticket-office window on facade, waiting rooms flanking with round-headed double doors front+rear, north baggage doorway widened, tall 2/2 sash. MATCH top candidate score 36.4 dist 3.6m area 150.2 (17.0x8.8m ML rectangle, larger than 15.2x7.3m text dims); no name, identity by proximity/rectangular depot plan only - moderate confidence. Frame u north along long axis, v west; facade (tracks) west v=5.28, rear east v=-3.53, u -10.23..6.82. Anchor unverified."""
import math, sys
from pathlib import Path
REF="81000191"; NAME='Felton Railroad Station'; GERS="c3425f33-06b0-4653-9ece-0bd4be77d0e8"
ANG=87.7; EAVE=3.8; TOTAL=5.0
WALL=[0.52, 0.3, 0.24, 1]; ROOF=[0.28, 0.28, 0.3, 1]; ACCENT=[0.15, 0.18, 0.22, 1]; TEXTURE="brick"
ANCHOR=(-75.57595052, 39.01081144)
FOOTPRINTS=[
 {'gersId': 'c3425f33-06b0-4653-9ece-0bd4be77d0e8', 'version': 4, 'outline': [[-75.5759067, 39.0108718], [-75.5760084, 39.0108749], [-75.5760163, 39.0107209], [-75.5759145, 39.0107178], [-75.5759067, 39.0108718]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("010300000001000000050000000783c6a7dbe452c06db9443f648143402a0e5652dde452c073ec455964814340a19d7873dde452c01d716d4d5f814340b3b27dc8dbe452c0173e6c335f8143400783c6a7dbe452c06db9443f64814340",-75.57595052,39.01081144)
T,_th=uv_transform(ANG)

def massing(s):
    # Stage 5: text dims 50x24 ft (15.2x7.3 m) centred in the oversize
    # 17.0x8.8 m ML rectangle (u -9.3..5.9, v -2.78..4.53); shallow
    # low hip (rise 1.2 m) with deep 0.65 m eaves per photos.
    s.box(-9.45,6.05,-2.93,4.68,0,0.3,mat='trim')
    s.walls(-9.3,5.9,-2.78,4.53,0,3.8)
    s.roof_hip(-9.3,5.9,-2.78,4.53,3.8,5.0,inset=3.9,over=0.65)
    # angled bow-front ticket office (facade centre), not a rectangle
    s.prism([(-3.12,4.53),(-2.72,5.16),(-0.68,5.16),(-0.28,4.53)],0,3.25)
    s.roof_hip(-3.12,-0.28,4.53,5.16,3.25,3.7,inset=0.85,over=0.22)
def openings(s):
    # west facade v=4.53: waiting/baggage double doors + tall round-arch sash, bow centre
    for u in (-7.85,4.44): s.win(((u-0.8,4.53),(u+0.8,4.53)),0.5,1.5,0.15,3.15,"arch")
    for u in (-5.53,2.13): s.win(((u-0.5,4.53),(u+0.5,4.53)),0.5,0.95,0.9,3.25,"arch")
    for u in (-2.38,-1.7,-1.02): s.win(((u-0.3,5.16),(u+0.3,5.16)),0.5,0.55,0.9,3.05,"arch")
    # east rear v=-2.78: matching double doors + windows
    for u in (-7.85,4.44): s.win(((u+0.8,-2.78),(u-0.8,-2.78)),0.5,1.5,0.15,3.15,"arch")
    for u in (-5.35,-1.7,2.13): s.win(((u+0.5,-2.78),(u-0.5,-2.78)),0.5,0.95,0.9,3.25,"arch")
    # end walls: north door (surviving original) + window; south two windows
    s.win(((5.9,2.3),(5.9,0.4)),0.5,1.4,0.15,3.1,"arch"); s.win(((5.9,-0.6),(5.9,-2.1)),0.5,0.9,0.9,3.2,"arch")  # widened north baggage door
    for v in (2.7,0.0): s.win(((-9.3,v-0.75),(-9.3,v+0.75)),0.5,0.9,0.9,3.2,"arch")
def refine(s):
    s.band(-9.3,5.9,-2.78,4.53,3.52,3.8,mat='trim',off=0.09)  # eave course
    s.band(-9.3,5.9,-2.78,4.53,0.3,0.55,mat='trim',off=0.07)
    s.brackets(((-9.3,4.62),(5.9,4.62)),3.8,n=14); s.brackets(((5.9,-2.87),(-9.3,-2.87)),3.8,n=14)  # deep-eave brackets
    s.brackets(((5.99,-2.78),(5.99,4.53)),3.8,n=6); s.brackets(((-9.39,4.53),(-9.39,-2.78)),3.8,n=6)
    s.chimney(1.2,0.88,4.4,5.6,w=0.45,mat='wall')
    s.steps(((-8.65,4.53),(-7.05,4.53)),0.5,w=1.8,top=0.3,n=2)
    s.steps(((3.64,4.53),(5.24,4.53)),0.5,w=1.8,top=0.3,n=2)

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Stage 5: plan shrunk to text 50x24ft centred in oversize ML rectangle; eave 3.8/ridge 5.0m shallow low hip, deep eaves, from Photos.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
