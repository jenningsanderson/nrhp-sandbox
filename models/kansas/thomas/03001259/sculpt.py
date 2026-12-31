#!/usr/bin/env python3
"""Colby City Hall (03001259), 585 N. Franklin Ave., Colby. Evidence: NPS Section 7 + Photos viewed. c.1936 one-story+basement Art Deco limestone, original 94x52ft, SE ell 25.5x42.5ft, west front, stepped chevron parapet, pointed-arch centre window over double doors, three-light wing windows, basement windows, water table, deck roof (tile, now white). MATCH: rejected nearest 3163cd0b (298m2, NE fire addition); chose 4e96440a score30.6 dist9.4m area530m2 - main block 15.8x28.5m = documented 52x94ft, ell east. Identity confident by size/address convergence, score<34 flagged. Anchor=footprint vertex-mean. u=east v=north, front west. No generator."""
import math, sys
from pathlib import Path
REF="03001259"; NAME="Colby City Hall"; GERS="4e96440a-c652-4230-8cbe-3d60e522fdcd"
ANG=0.0; EAVE=5.2; TOTAL=7.0; W=23.7; D=28.5
WALL=[0.78, 0.7, 0.55, 1]; ROOF=[0.85, 0.85, 0.82, 1]; ACCENT=[0.18, 0.2, 0.22, 1]; TEXTURE="stone"
ANCHOR=(-101.04552757,39.39882377)
FOOTPRINTS=[{'gersId': '4e96440a-c652-4230-8cbe-3d60e522fdcd', 'version': 3, 'outline': [[-101.0456362, 39.3987659], [-101.0456352, 39.3987125], [-101.0454528, 39.3987145], [-101.0454531, 39.3987278], [-101.0453628, 39.3987288], [-101.045365, 39.3988493], [-101.0454533, 39.3988489], [-101.0454543, 39.3989705], [-101.0456375, 39.3989686], [-101.0456366, 39.3989192], [-101.0456234, 39.3989131], [-101.0456206, 39.3987661], [-101.0456362, 39.3987659]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d000000e1a018b4eb4259c048a1d1c20ab34340f9e2e6afeb4259c0d200de0209b34340bf60dcb2e84259c072f8a41309b343401e801eb4e84259c0c680368309b343401f9d5f39e74259c096fc998b09b3434084d89942e74259c029c46d7e0db34340b33ff5b4e84259c0d5c5127b0db343409bfd26b9e84259c0cdc8207711b34340287e8cb9eb4259c0c290306711b343400a20c6b5eb4259c08ddfcac80fb34340abbb687eeb4259c016399f950fb343408841aa72eb4259c072207fc40ab34340e1a018b4eb4259c048a1d1c20ab34340",-101.04552757,39.39882377)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing. u=east, v=north; front (west) at u=-9.4.
    s.walls(-9.4,6.4,-12.2,16.1,0,5.2)          # original 94x52 ft block
    s.walls(6.4,14.1,-10.5,2.8,0,5.6)           # SE ell (2nd story added 1960s)
    s.box(-9.7,6.7,-12.5,16.4,5.2,5.55,mat='roof')   # deck roof slab/parapet
    s.box(6.4,14.4,-10.8,3.1,5.6,5.9,mat='roof')
    s.box(-10.3,-9.4,-1.2,5.0,0,6.4,mat='wall')      # center chevron projection
    s.box(-10.3,-9.4,0.2,3.6,6.4,7.0,mat='wall')     # stepped chevron parapet
    # Stage 2: openings. West front segment (south->north), north, south, ell east.
    F=((-9.4,-12.2),(-9.4,16.1)); N=((-9.4,16.1),(6.4,16.1)); S=((6.4,-12.2),(-9.4,-12.2))
    E=((14.1,-10.5),(14.1,2.8))
    for v in (-10.5,-7.0,-4.0,8.0,11.0,14.5):
        s.win(F,(v+12.2)/28.3,1.5,2.0,4.4)
        s.win(F,(v+12.2)/28.3,1.2,0.35,1.25)   # basement windows
    s.win(((-10.3,-1.2),(-10.3,5.0)),0.5,2.2,3.1,5.9,'arch')  # pointed-arch centre window (arch approx.)
    s.win(((-10.3,-1.2),(-10.3,5.0)),0.5,1.9,0.15,2.7,'door')
    for u in (-6.0,-3.0,1.0,4.0):
        s.win(N,(u+9.4)/15.8,1.2,2.0,4.3); s.win(N,(u+9.4)/15.8,1.0,0.4,1.2)
    for u in (-6.0,-3.0,3.5):
        s.win(S,(6.4-u)/15.8,1.2,2.0,4.3); s.win(S,(6.4-u)/15.8,1.0,0.4,1.2)
    for v in (-7.5,-3.5,0.5):
        s.win(E,(v+10.5)/13.3,1.2,1.8,3.4); s.win(E,(v+10.5)/13.3,1.2,3.9,5.3)
    s.win(((6.4,-10.5),(14.1,-10.5)),0.5,1.1,0.15,2.5,'door')
    # Stage 3: materials/refinement - water table, lintel band, pilasters, steps.
    s.band(-9.4,6.4,-12.2,16.1,1.45,1.7,mat='trim',off=0.08)   # smooth water table
    s.band(-9.4,6.4,-12.2,16.1,4.55,4.8,mat='trim',off=0.08)   # band below lintel level
    s.band(6.4,14.1,-10.5,2.8,1.45,1.7,mat='trim',off=0.08)
    for v in (-12.0,-2.0,6.0,15.9):
        s.box(-9.75,-9.35,v-0.45,v+0.45,0,5.2,mat='trim')      # shallow corner/segment pilasters
    s.box(-10.45,-10.25,-0.6,4.4,6.05,6.35,mat='trim')         # chevron stone band (lettering not modelled)
    s.steps(((-10.3,-1.2),(-10.3,5.0)),0.5,w=2.6,top=0.35,n=2)
    s.chimney(2.0,10.0,5.4,6.6,0.8)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.2m/total 7.0m chevron from photo proportion, one story+basement; no Overture height (4.82m) used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
