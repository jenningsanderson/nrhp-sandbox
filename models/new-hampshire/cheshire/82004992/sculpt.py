#!/usr/bin/env python3
"""Jaffrey Mills (82004992), 41 Main St., Jaffrey.
Evidence read/viewed: NPS nomination Text Section 7/inventory description + Photos PDF. Section 7 + Photos viewed (aerial + Main St view): 1868 Original Building 106x50 ft brick, 4 stories incl. concave mansard with gabled 6/6 dormers, 12/12 segmental-arch windows in recessed bays, dentiled brick cornice, 18x18 ft NW stair/elevator tower (cupola removed pre-1940); 1897 four-story brick Addition NE, slightly pitched roof, same segmental-arch 12/12 windows, total length 235 ft. Mill Office, East Building across river, bridges/storage/loading dock are separate complex parts, not in matched footprint, not modelled.
MATCH: Chosen d385e221 v2 score115 dist0 area996.8 name 'Jaffrey Mills' point-in-footprint; outline 71.1x14.2m = 235x50ft Original+1897 Addition exactly. REJECTED 97dbcacd 'Rivermill' 1193.8m2 overlapping/east complex footprint (East Building side), and town offices/pizza/library by name/distance. identity_held: complex - office/east/storage omitted. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 58.0deg, explicit extents in build().
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='82004992'; NAME='Jaffrey Mills'; GERS='d385e221-d198-4023-a051-60600112bb0b'
ANG=58.0; EAVE=10.8; TOTAL=16.2
WALL=[0.52, 0.3, 0.24, 1]; ROOF=[0.23, 0.23, 0.27, 1]; ACCENT=[0.16, 0.19, 0.23, 1]; TEXTURE='brick'
ANCHOR=(-72.02288391249999, 42.81519385)
FOOTPRINTS=[
 {'gersId': 'd385e221-d198-4023-a051-60600112bb0b', 'version': 2, 'outline': [[-72.0232533, 42.8149367], [-72.0231046, 42.8148696], [-72.0229092, 42.8151027], [-72.0228853, 42.8151311], [-72.0227527, 42.8152892], [-72.0227257, 42.8153214], [-72.022646, 42.8154165], [-72.0227945, 42.8154836], [-72.0232533, 42.8149367]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('010300000001000000090000008ac168fb7c0152c0b36785d84f684540c758b78b7a0152c09740a5a54d684540c3312658770152c0ceb0074955684540c9c3e7f3760152c0ec394437566845405399bdc7740152c0196481655b684540d6917e56740152c04e5d9e735c684540a7583508730152c0340f60915f684540d6011077750152c0513640c4616845408ac168fb7c0152c0b36785d84f684540',-72.02288391249999,42.81519385)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Original 1868 block SW u[-40,-7.7]; 1897 Addition NE u[-7.7,31.1]; width v[-3.6,10.7]
    s.walls(-40,-7.7,-3.6,10.7,0,10.8)
    s.roof_hip(-40,-7.7,-3.6,10.7,10.8,13.0,2.4,over=0.25)  # concave mansard, steep lower slope
    s.roof_hip(-37.6,-10.1,-1.2,8.3,13.0,14.0,2.0,over=0.1)  # mansard upper slope/cap
    s.walls(-7.7,31.1,-3.6,10.7,0,12.6)
    s.roof_gable(-7.7,31.1,-3.6,10.7,12.6,13.6,axis="u",over=0.25)  # slightly pitched addition roof
    s.walls(-13.2,-7.7,5.2,10.7,0,15.2)  # 18ft square NW stair/elevator tower
    s.pyramid(-10.45,7.95,2.9,2.9,15.2,16.2)  # mansarded pediment, cupola removed
    # === STAGE2 ===
    for u in (-37,-33.5,-30,-26.5,-23,-19.5,-16,-12.5,-9.5):  # original recessed bays, both long sides
        for h0,h1 in ((1.2,3.5),(4.7,7.0),(8.1,10.3)):
            s.win(((-40,-3.6),(-7.7,-3.6)),(u+40)/32.3,1.15,h0,h1,'arch')
            s.win(((-7.7,10.7),(-40,10.7)),(u+40)/32.3,1.15,h0,h1,'arch')
    for u in (-4,0,4,8,12,16,20,24,28):  # 1897 addition bays, four floors
        for h0,h1 in ((1.0,3.2),(4.1,6.3),(7.2,9.4),(10.2,12.2)):
            s.win(((-7.7,-3.6),(31.1,-3.6)),(u+7.7)/38.8,1.15,h0,h1,'arch')
            s.win(((31.1,10.7),(-7.7,10.7)),(u+7.7)/38.8,1.15,h0,h1,'arch')
    for u in (-36,-31,-26,-21,-16,-11):  # gabled mansard dormers 6/6
        s.dormer(u,-3.4,'S',10.9,w=1.1,h=1.7,depth=1.6)
        s.dormer(u,10.5,'N',10.9,w=1.1,h=1.7,depth=1.6)
    s.win(((-13.2,10.7),(-7.7,10.7)),0.5,0.9,12.6,13.5,'disc')  # tower round window
    s.win(((-13.2,5.2),(-13.2,10.7)),0.5,1.0,8.0,10.2,'arch')
    # === STAGE3 ===
    s.band(-40,-7.7,-3.6,10.7,10.35,10.8,mat='trim',off=0.12)  # dentiled cornice band
    s.band(-7.7,31.1,-3.6,10.7,12.25,12.6,mat='trim',off=0.1)
    s.band(-13.2,-7.7,5.2,10.7,14.7,15.2,mat='trim',off=0.12)  # tower corbel table
    s.band(-40,31.1,-3.6,10.7,0,0.7,mat='accent',off=0.05)  # foundation
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 10.8m/total 16.2m from nomination form + photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
