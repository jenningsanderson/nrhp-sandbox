#!/usr/bin/env python3
"""George Read, II, House (42 The Strand, New Castle), NHL.
Evidence: NHL nomination Sec.7 + Photos 1-3 viewed (Text/Photos PDFs
are 2KB stubs; cached NHL PDF used). Federal/Adamesque, 1804: 'three
attached, telescoping blocks. The main block is two-and-one-half stories
high and measures 49'-2" across its front and 48'-0" deep'; second block
21x32 ft 3.5 stories, third 16x26 ft 2 stories; 'truncated side gable
roof topped with a widow's walk', clay tile; five-bay symmetrical facade,
Palladian window + balcony over raised entry, paired chimneys connected
by masonry bridges at both roof ends, pedimented dormers, Flemish bond.
MATCH: top candidate, exact name, polygon-overlap 1.00, score 62.1,
dist 32.9 m (locator point), area 361.2 m2. Frame ANG=51: u NE along
facade, v NW inward; main u-9.4..6.7 x v-11.1..4.5 (16.1x15.6 m vs
documented 15.0x14.6 m), ell telescoping NW on the NE side.
Anchor = footprint ring vertex-mean, unverified."""
import math, sys
from pathlib import Path
REF="100000872"; NAME="George Read, II, House"; GERS="e7de5ab9-853b-4898-89ca-9a7a48420b6d"
ANG=51; EAVE=8.4; TOTAL=11.6
WALL=[0.58, 0.32, 0.24, 1]; ROOF=[0.47, 0.37, 0.32, 1]; ACCENT=[0.15, 0.19, 0.25, 1]; TEXTURE="brick"
ANCHOR=(-75.56156777692307, 39.65969760769231)
FOOTPRINTS=[
 {'gersId': 'e7de5ab9-853b-4898-89ca-9a7a48420b6d', 'version': 2, 'outline': [[-75.5614229, 39.6596846], [-75.5617134, 39.6598657], [-75.5617499, 39.659831], [-75.5616816, 39.6597884], [-75.5616971, 39.6597737], [-75.5616116, 39.6597204], [-75.5616779, 39.6596574], [-75.5615356, 39.6595687], [-75.5614875, 39.6596145], [-75.5614716, 39.6596046], [-75.5614439, 39.659631], [-75.5614652, 39.6596443], [-75.5614229, 39.6596846]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000d0000006eae505aeee352c06156838b70d4434066aec21cf3e352c046a0b07a76d443400042dab5f3e352c088f19a5775d44340f5b06197f2e352c0dc2340f273d4434084b064d8f2e352c06621f07673d4434079c3c771f1e352c08440d3b771d44340b4d8dc87f2e352c03ec857a76fd443408b620333f0e352c08dfb45bf6cd4434038674469efe352c0d4bb783f6ed4434080e89326efe352c045a56cec6dd443407a4265b2eee352c0c136e2c96ed44340e5f5bb0befe352c014bf73396fd443406eae505aeee352c06156838b70d44340",-75.56156777692307,39.65969760769231)
T,_th=uv_transform(ANG)
def W(s,p,q,ts,w,h0,h1,k="rect"):
    for t in ts: s.win((p,q),t,w,h0,h1,k)

def massing(s):
    s.box(-9.55,6.85,-11.25,4.65,0,0.55,mat='trim')          # stone foundation
    s.walls(-9.39,6.7,-11.11,4.54,0,8.4)                     # main block 2.5 stories
    s.roof_gable(-9.39,6.7,-11.11,4.54,8.4,11.0,axis="u",over=0.4)  # truncated side gable (deck below)
    s.box(-8.9,6.2,-3.1,0.4,10.62,10.85,mat='roof')          # widow's-walk deck
    s.walls(-0.44,6.59,4.54,13.91,0,7.6)                     # second block, 3.5 stories
    s.roof_gable(-0.44,6.59,4.54,13.91,7.6,9.8,axis="v",over=0.32)
    s.walls(1.64,6.59,13.91,21.41,0,5.6)                     # third block, 2 stories
    s.roof_gable(1.64,6.59,13.91,21.41,5.6,7.6,axis="v",over=0.32)
    s.box(-2.8,0.96,-12.88,-11.11,0,1.05,mat='trim')         # raised entry platform (footprint step)
def openings(s):
    F=((-9.39,-11.11),(6.7,-11.11)); bays=[0.09,0.27,0.5,0.73,0.91]
    W(s,*F,[0.5],1.85,1.05,4.75,"arch")                      # raised entry, fanlight, sidelights
    W(s,*F,[0.09,0.27,0.73,0.91],1.15,1.7,4.7); W(s,*F,[0.09,0.27,0.73,0.91],1.15,5.5,8.0)
    W(s,*F,[0.5],2.1,5.4,8.15,"arch")                        # Palladian window over entry
    W(s,*F,[0.18,0.38,0.62,0.82],0.95,0.25,1.25)             # cellar windows
    W(s,(-9.39,4.54),(-9.39,-11.11),[0.25,0.55,0.85],1.1,1.7,4.6)   # south gable end
    W(s,(-9.39,4.54),(-9.39,-11.11),[0.35,0.7],1.1,5.5,8.0); W(s,(-9.39,4.54),(-9.39,-11.11),[0.42,0.62],0.8,8.9,10.1)
    W(s,(6.7,-11.11),(6.7,4.54),[0.3,0.62,0.88],1.1,1.7,4.6)         # north end + stair Palladian
    W(s,(6.7,-11.11),(6.7,4.54),[0.5],1.9,4.9,7.6,"arch")
    W(s,(-0.44,4.54),(-9.39,4.54),[0.25,0.55,0.85],1.1,1.6,4.7)     # exposed west elevation, 3 bays
    W(s,(-0.44,4.54),(-9.39,4.54),[0.25,0.55,0.85],1.1,5.5,8.0)
    W(s,(6.59,4.54),(6.59,21.41),[0.12,0.3,0.5,0.72,0.9],1.0,1.5,4.2)   # ell NE side
    W(s,(6.59,4.54),(6.59,13.91),[0.25,0.55,0.85],1.0,5.0,7.2)
    W(s,(-0.44,13.91),(-0.44,4.54),[0.3,0.7],1.0,1.5,4.2); W(s,(-0.44,13.91),(-0.44,4.54),[0.5],1.0,5.0,7.2)
    W(s,(1.64,21.41),(1.64,13.91),[0.35,0.75],1.0,1.5,4.0)
    W(s,(6.59,21.41),(1.64,21.41),[0.35,0.7],1.0,1.5,4.0); W(s,(6.59,21.41),(1.64,21.41),[0.5],0.85,6.1,7.1)
def refine(s):
    s.band(-9.39,6.7,-11.11,4.54,8.05,8.45,mat='trim',off=0.26)  # modillioned wood cornice
    for u in (-5.6,2.9):                                         # pedimented dormers, front + rear slopes
        s.dormer(u,-10.75,"S",8.75,w=1.15,h=1.45,depth=1.7)
        s.dormer(u,4.2,"N",8.75,w=1.15,h=1.45,depth=1.7)
    for u in (-8.85,6.15):                                       # paired chimneys + masonry bridge, both ends
        s.chimney(u,-5.6,9.4,11.6,w=1.0); s.chimney(u,-0.6,9.9,11.6,w=1.0)
        s.box(u-0.42,u+0.42,-5.6,-0.6,11.05,11.6,mat='wall')
    s.chimney(5.9,9.0,8.6,10.6,w=0.85); s.chimney(5.9,17.5,6.6,8.5,w=0.8)  # ell chimneys, north slopes
    s.rail(((-8.9,-3.1),(6.2,-3.1)),10.85,11.75,n=16); s.rail(((6.2,0.4),(-8.9,0.4)),10.85,11.75,n=16)  # widow's walk balustrade
    for u in (-8.9,-5.1,-1.35,2.4,6.2):
        s.cyl(u,-3.1,0.14,10.85,11.9,mat='trim',seg=8); s.cyl(u,0.4,0.14,10.85,11.9,mat='trim',seg=8)  # posts with urns
    s.rail(((-2.5,-11.45),(0.65,-11.45)),5.25,6.05,n=7)          # Palladian balcony
    s.steps(((-9.39,-11.11),(6.7,-11.11)),0.5,w=2.8,top=1.05,n=5)  # wide marble entry steps

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Main eave 8.4 m (13 ft first-floor ceilings), truncated ridge/widow's walk 10.8 m, chimney bridges to 11.6 m; Overture height 7.83 m is below eave, not used. Ell eaves 7.6/5.6 m.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
