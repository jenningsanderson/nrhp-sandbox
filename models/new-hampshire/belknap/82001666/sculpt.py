#!/usr/bin/env python3
"""Kimball Castle (82001666), Locke's Hill Rd., Gilford.
Evidence read/viewed: NPS nomination Section 7 text + Photos PDF (cache-belknap-1).
2.5-story random-rubble stone Medieval Revival main house north, 1-story connector, 2-story kitchen wing south; cut-stone stepped parapets hiding shallow hips, large corner chimneys with metal caps; buttressed 2-story west entrance porch, open arched first story, copper-walled upper sitting room with battlements and west oriel; 3-bay north/east facades, large arches below double windows above; kitchen wing segmental-arch first-floor and double arched second windows, south doors under shingled overhang. Photo 2 (west/south) viewed; aerial Photo 1 viewed. Service buildings/gazebo not modelled (matched castle only).
MATCH: CONFIDENT exact-name candidate 53cd1295 score55, polygon-overlap 1.00, name-sim 1.00, area233m2 (dist80.1m is to NRHP complex point, not building); other candidates are service buildings, rejected by name/size.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 0deg from east.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="82001666"; NAME="Kimball Castle"; GERS="53cd1295-edc4-4eec-99da-33385907da36"
ANG=0; EAVE=9.0; TOTAL=11.5
WALL=[0.55, 0.52, 0.48, 1]; ROOF=[0.35, 0.33, 0.3, 1]; ACCENT=[0.32, 0.55, 0.45, 1]; TEXTURE="stone"  # verdigris copper; glass uses roof mat
ANCHOR=(-71.37934491666667, 43.5835908)
FOOTPRINTS=[{'gersId': '53cd1295-edc4-4eec-99da-33385907da36', 'version': 2, 'outline': [[-71.3792003, 43.5836426], [-71.3793561, 43.5837019], [-71.379428, 43.5836029], [-71.3793679, 43.5835801], [-71.3794065, 43.5835269], [-71.3793107, 43.5834904], [-71.3792003, 43.5836426]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000700000089c855d144d851c0b5c6fbccb4ca454070c2ce5e47d851c0798e6dbeb6ca4540f3cb608c48d851c0e6acf47fb3ca4540bee94c9047d851c0570cb2c0b2ca4540f358333248d851c00beb6b02b1ca454077e162a046d851c0d6c33cd0afca454089c855d144d851c0b5c6fbccb4ca4540",-71.37934491666667,43.5835908)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-6,10,0,11,0,9); s.roof_hip(-6,10,0,11,9.0,11.05,4.5,over=0.15)  # stage6: hip ridge clears parapet tiers
    s.walls(-3,5,-3,0,0,4.2); s.roof_hip(-3,5,-3,0,4.2,5.2,2.5,over=0.2)
    s.walls(-4,7,-11,-3,0,7.6); s.roof_hip(-4,7,-11,-3,7.6,9.35,3.5,over=0.15)  # stage6: hip visible above parapet
    s.walls(-8.6,-6,-1,6,0,4.6)
    s.walls(-8.4,-6,-0.6,5.6,4.6,8.2,mat='accent')  # copper-walled upper sitting room
    for t in (0.2,0.5,0.8):  # regular 3-bay arched openings, dark glass
        s.win(((-6,11),(10,11)),t,1.7,1.0,4.2,'arch',mat='roof'); s.win(((-6,11),(10,11)),t,1.3,5.2,7.8,'arch',mat='roof')
        s.win(((10,0),(10,11)),t,1.5,1.0,4.0,'arch',mat='roof'); s.win(((10,0),(10,11)),t,1.2,5.2,7.8,'arch',mat='roof')
    for v in (8.5,2.0):
        s.win(((-6,0),(-6,11)),v/11,1.6,1.0,4.0,'arch',mat='roof'); s.win(((-6,0),(-6,11)),v/11,1.2,5.4,7.9,'arch',mat='roof')
    s.win(((-8.6,-1),(-8.6,6)),0.5,2.2,0.6,4.0,'arch',mat='roof')  # open arched porch story
    s.win(((-8.4,-0.6),(-8.4,5.6)),0.5,2.4,5.2,7.8,'arch',mat='roof')
    for t in (0.3,0.7):  # kitchen: south doors, segmental 1st / double arched 2nd
        # stage6 REGRESSION FIX: 'door' kind is hard-wired to accent (=verdigris
        # copper here), which made kitchen doors copper-green. Model doors
        # explicitly in dark roof material with a stone lintel + centre stile.
        s.win(((7,-11),(-4,-11)),1-t,1.25,0.15,3.35,mat='roof')  # dark timber door
        s.seg((7,-11),(-4,-11),3.35,3.6,mat='trim',off=0.1)  # stone lintel band
        for seg in [((-4,-11),(-4,-3)),((7,-11),(7,-3))]:
            # segmental: WIDE, LOW arch with horizontal transom bar (stage6)
            s.win(seg,t,1.9,1.5,3.35,'arch',mat='roof')
            s.win(seg,t,1.9,2.55,2.68,mat='trim')
            # double: paired NARROW TALL arches, stone mullion between (stage6)
            for dt in (-0.1,0.1): s.win(seg,t+dt,0.58,4.55,7.0,'arch',mat='roof')
            s.win(seg,t,0.22,4.55,7.0,mat='trim')  # centre stone mullion
    # stage5: cut-stone STEPPED parapets -- three stone tiers per edge,
    # lengths shrinking as they rise (not a flat band)
    for (u0,u1,v0,v1,h) in [(-6,10,0,11,9.0),(-4,7,-11,-3,7.6)]:
        for frac,hh in [(1.0,0.45),(0.62,0.9),(0.34,1.35)]:
            lu=(u1-u0)*frac; lv=(v1-v0)*frac; cu=(u0+u1)/2; cv=(v0+v1)/2
            s.box(cu-lu/2,cu+lu/2,v1-0.28,v1+0.05,h,h+hh,mat='wall')
            s.box(cu-lu/2,cu+lu/2,v0-0.05,v0+0.28,h,h+hh,mat='wall')
            s.box(u1-0.28,u1+0.05,cv-lv/2,cv+lv/2,h,h+hh,mat='wall')
            s.box(u0-0.05,u0+0.28,cv-lv/2,cv+lv/2,h,h+hh,mat='wall')
    # large corner chimneys only (3, not eight), stone with metal caps
    s.chimney(9.0,10.0,8.4,11.4,w=1.45,mat='wall')
    s.chimney(-5.0,10.0,8.4,11.4,w=1.45,mat='wall')
    s.chimney(6.0,-10.0,7.0,9.8,w=1.3,mat='wall')
    # copper oriel + battlements (merlons) on porch, stone buttresses
    s.box(-9.0,-8.2,0.8,4.2,4.9,7.9,mat='accent')  # copper oriel
    s.win(((-9.0,0.8),(-9.0,4.2)),0.5,1.8,5.4,7.5,'arch',mat='roof')
    for v in (-0.4,0.9,2.2,3.5,4.8):
        s.box(-8.55,-8.15,v,v+0.65,8.2,8.95,mat='accent')  # battlement merlons
    s.band(-8.6,-6,-1,6,8.2,8.55,mat='accent',off=0.08)
    for v in (-1.0,6.0):  # stepped buttresses at porch corners
        s.box(-9.3,-8.6,v-0.45,v+0.45,0,2.2,mat='wall')
        s.box(-9.05,-8.6,v-0.38,v+0.38,2.2,4.6,mat='wall')
    s.box(-4.4,7.4,-11.9,-10.9,3.6,3.85,mat='roof')  # shingled overhang, south doors
    s.steps(((-8.6,-1),(-8.6,6)),0.5,w=3.2,top=0.6,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 9.0/total 11.5m from 2.5-story form, parapet/chimney proportion in Photo 2; Overture height 13.36 not used directly.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
