#!/usr/bin/env python3
"""New Castle Leather Raw Stock Warehouse (14th and Poplar Sts., Wilmington).
Evidence: NPS Text Sec.7 + continuation + Photos pp.1 aerial,3 facade/side,5 detail viewed (29 pp., mostly interior/detail). 1917 fireproof Commercial Style warehouse, later Kaumagraph Building: 'rectangular 100' wide x 200' deep', steel/concrete frame, brick curtain walls painted cream except brick panels under windows, flat roof, projecting cornice, five-bay three-story west facade, glass entry doors in end bays, three central bays loading dock with awning roof, floors 2-3 sets of three large industrial sash between pilasters, diamond designs at pilaster tops, east rear four stories (basement above grade) with enclosed waste chute on south bay and 1960s one-story storage room at NE corner, north/south sides ten bays, two elevator shafts above roof, two flagpoles.
MATCH: top candidate, point-in-footprint, score 90, name 'Kaumagraph Building' = the nomination's own common name for this warehouse; main rectangle 62x32 m = 203x105 ft, matching 100x200 ft text. Stepped east footprint = storage addition/waste chute zone, modelled low. Main Office candidate 294 m away is a different leather-company building, rejected. Anchor unverified.
Frame u at -27.3 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="83001401"; NAME="New Castle Leather Raw Stock Warehouse"; GERS="27cb0a8a-962a-4aef-ae37-cc52a88f8e6b"
ANG=-27.3; EAVE=12.6; TOTAL=15.5
WALL=[0.85, 0.8, 0.68, 1]; ROOF=[0.42, 0.42, 0.44, 1]; ACCENT=[0.12, 0.16, 0.2, 1]; TEXTURE="brick"
ANCHOR=(-75.54086516999999, 39.74692776)
FOOTPRINTS=[
 {'gersId': '27cb0a8a-962a-4aef-ae37-cc52a88f8e6b', 'version': 1, 'outline': [[-75.540702, 39.7470242], [-75.5413421, 39.7472876], [-75.5415161, 39.7470312], [-75.5408719, 39.7467741], [-75.5408368, 39.7468257], [-75.5407919, 39.746809], [-75.5407624, 39.7468544], [-75.5407047, 39.7468956], [-75.5406028, 39.7468276], [-75.540521, 39.7469482], [-75.540702, 39.7470242]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000b0000006fb88fdc9ae252c008292e7d9edf4340abdc5559a5e252c0695abd1ea7df43407af02433a8e252c0bb8be6b79edf4340d3742ca59de252c0fb7f304b96df43404a1ef4119de252c0faa70afc97df4340451ca1559ce252c0e2adf36f97df434004bae5d99be252c0d56fcbec98df4340c9d2e2e79ae252c05ec367469adf434011887c3c99e252c006e0fa0b98df4340477364e597e252c02d67a5ff9bdf43406fb88fdc9ae252c008292e7d9edf4340",-75.54086516999999,39.74692776)
T,_th=uv_transform(ANG)

def massing(s):
    s.box(-54.9,7.6,-15.6,16.8,0,0.4,mat='trim')
    s.walls(-54.7,7.4,-15.4,16.6,0,12.6)                       # 62x32 m main block, 3 stories
    s.box(-54.9,7.6,-15.6,16.8,12.6,12.95,mat='roof')          # flat concrete roof
    s.walls(7.4,11.6,-8.9,-3.2,0,4.4,mat='wall')               # east waste-chute/storage step
    s.box(7.3,11.7,-9.0,-3.1,4.4,4.65,mat='roof')
    s.walls(7.4,13.8,-3.2,3.1,0,4.4,mat='wall')                # connector
    s.box(7.3,13.9,-3.3,3.2,4.4,4.65,mat='roof')
    s.walls(13.8,25.1,0.4,15.5,0,4.8,mat='wall')               # 1960s one-story NE storage addition (footprint step)
    s.box(13.7,25.2,0.3,15.6,4.8,5.05,mat='roof')
def openings(s):
    west=((-54.7,16.6),(-54.7,-15.4))                           # five-bay facade
    for v in (-12.2,-5.8,0.6,7.0,13.4):
        t=(16.6-v)/32.0
        for h0,h1 in ((4.9,8.1),(9.1,12.1)): s.win(west,t,4.7,h0,h1)   # triple industrial sash per bay
    for v in (-12.2,13.4): s.win(west,(16.6-v)/32.0,1.8,0.4,3.6,"door")  # glass entries, end bays
    for v in (-5.8,0.6,7.0): s.win(west,(16.6-v)/32.0,4.6,0.3,3.9,"door") # central loading-dock bays
    for side,v in (("N",16.6),("S",-15.4)):                     # ten-bay sides
        seg=((-54.7,v),(7.4,v)) if side=="N" else ((7.4,v),(-54.7,v))
        for i in range(10):
            u=-51.6+i*6.2; t=(u+54.7)/62.1 if side=="N" else (7.4-u)/62.1
            for h0,h1 in ((0.9,3.9),(4.9,8.1),(9.1,12.1)): s.win(seg,t,4.4,h0,h1)
    east=((7.4,-15.4),(7.4,16.6))                              # four-story rear (basement exposed)
    for v in (-12.2,-5.8,0.6,7.0,13.4):
        for h0,h1 in ((0.5,2.6),(4.9,8.1),(9.1,12.1)): s.win(east,(v+15.4)/32.0,4.4,h0,h1)
    for u in (16.5,20.5,24.0): s.win(((u,15.5),(13.8,15.5)),0.5,2.6,1.2,3.6)  # storage addition, north
def refine(s):
    s.band(-54.7,7.4,-15.4,16.6,12.15,12.65,mat='trim',off=0.22)  # projecting roof cornice
    for h in (4.35,8.45): s.band(-54.7,7.4,-15.4,16.6,h,h+0.35,mat='trim',off=0.1)  # floor bands / brick spandrels
    for v in (-15.4,-9.0,-2.6,3.8,10.2,16.6):                   # facade pilasters + diamond ornaments
        s.box(-55.05,-54.55,v-0.45,v+0.45,0,12.6,mat='trim')
        s.box(-55.15,-54.95,v-0.32,v+0.32,11.15,11.8,mat='accent')
    for i in range(11):                                          # side pilasters
        u=-54.7+i*6.21
        s.box(u-0.4,u+0.4,16.45,16.85,0,12.6,mat='trim'); s.box(u-0.4,u+0.4,-15.65,-15.25,0,12.6,mat='trim')
    s.box(-57.6,-54.6,-9.2,10.4,4.05,4.3,mat='roof')            # loading-dock awning roof, central bays
    for v in (-8.6,9.8): s.column(-57.3,v,0,4.05,0.12)
    s.box(-30,-24,-3,3,12.95,15.0,mat='wall'); s.box(0,5.5,-3,3,12.95,15.0,mat='wall')  # two elevator shafts
    for u in (-42,-12): s.column(u,0.6,12.95,15.5,0.05,mat='accent')   # two roof flagpoles
    for v in (-12.2,13.4): s.steps(((-54.7,v+1.6),(-54.7,v-1.6)),0.5,w=2.6,top=0.55,n=3)  # entry steps

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Three stories (four at exposed-basement east rear): parapet 12.6 m, elevator shafts 15.0 m, flagpoles 15.5 m from Photos pp.3,5 and 100x200 ft plan; no Overture height.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
