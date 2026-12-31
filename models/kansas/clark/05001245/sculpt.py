#!/usr/bin/env python3
"""Ashland Grade School (05001245), 210 W. 7th St., Ashland.
Evidence: 1937 PWA two-story red-brick Classical Revival grade school, 218x87 ft, flat roof with brick parapet/stone cap, stone cornice/frieze 2 ft below parapet, stone water table, brick quoining, three sections: recessed west first-grade wing, central main section with formal entry framed by four two-story stone pilasters/entablature inscribed Grade School, carved urn panels + round parapet panels, and larger recessed east auditorium wing forming L plan extending north, twin auditorium entrances flanking six-window center bay, four windows per floor in central end bays, arched stone/brick entry surrounds with keystones, large square chimney center rear, west side five narrow windows per floor, east auditorium side pilaster bays with paired windows. Section 7 read; Photos 1 and 3 viewed (south front, central entry).
MATCH: REASSIGNED, identity_held. Nearest supplied candidate 24c30b1a (score 36.1, 3.9 m, 226.3 m2) explicitly rejected: far smaller than documented 218x87 ft school. Chosen 4bda39e3-7052-4d54-934c-c7801fe75543 v4, score 0.0, dist 172.8 m from NRHP point, area 1372.3 m2, bbox 65.9x31.0 m vs documented 66.4x26.5 m with auditorium L extension north; south front on W 7th St, address point for 210 W 7th Ave falls at this footprint, block between W 6th (north) and W 7th (south) per nomination. NRHP point ~170 m north is erroneous. Identity confidence high by size/address/block convergence.
Frame: u east, v north, ANG=0, coords rel. anchor. Stage-5 fix: sections on true footprint rects (west -27.8..-18/-8.8..3.0, central -19.2..13.9/-11.35..6.3, auditorium 13..38/-8.6..19.5); cornice/water-table/parapet per exposed section edge, inset flat roofs, no floating bbox bands or roof slabs. Anchor = footprint ring vertex-mean, never NRHP point.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="05001245"; NAME="Ashland Grade School"; GERS="4bda39e3-7052-4d54-934c-c7801fe75543"
ANG=0.0; EAVE=8.6; TOTAL=9.4; W=65.9; D=31.0
WALL=[0.52, 0.26, 0.2, 1]; ROOF=[0.32, 0.3, 0.29, 1]; ACCENT=[0.15, 0.17, 0.19, 1]; TEXTURE="brick"
ANCHOR=(-99.76775124166666,37.18987445833333)
FOOTPRINTS=[
 {'gersId': '4bda39e3-7052-4d54-934c-c7801fe75543', 'version': 2, 'outline': [[-99.7679546, 37.1899021], [-99.7680647, 37.1899013], [-99.7680635, 37.1897945], [-99.7679684, 37.1897951], [-99.7679681, 37.1897712], [-99.7675936, 37.1897738], [-99.7675939, 37.1897951], [-99.7673217, 37.1897969], [-99.7673244, 37.1900515], [-99.7676042, 37.1900496], [-99.7676029, 37.1899324], [-99.7679549, 37.18993], [-99.7679546, 37.1899021]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d00000004f40c2b26f158c08a7846b64e98424092edd7f827f158c0e47b90af4e9842401570cff327f158c0f73aa92f4b9842402297ee6426f158c074b8b1344b984240c377ac6326f158c081dc346c4a9842409c27e84020f158c09e5104824a984240fb462a4220f158c074b8b1344b984240b6c079cc1bf158c0eb30cb434b98424010dbccd71bf158c02387889b539842406cd15d6d20f158c0174f988b5398424025f4e96720f158c0b33973b44f98424064134f2c26f158c0bf4351a04f98424004f40c2b26f158c08a7846b64e984240",-99.76775124166666,37.18987445833333)
T,_th=uv_transform(ANG)
WEST=(-27.8,-18.0,-8.8,3.0); CENT=(-19.2,13.9,-11.35,6.3); AUD=(13.0,38.0,-8.6,19.5)
# exposed edges per section (p,q) in footprint coords; junctions omitted
EDGES=[((-27.8,-8.8),(-18.0,-8.8)),((-18.0,3.0),(-27.8,3.0)),((-27.8,3.0),(-27.8,-8.8)),
       ((-19.2,-11.35),(13.9,-11.35)),((13.9,6.3),(-19.2,6.3)),
       ((-19.2,-8.8),(-19.2,-11.35)),((-19.2,6.3),(-19.2,3.0)),((13.9,-11.35),(13.9,-8.6)),
       ((13.0,-8.6),(38.0,-8.6)),((38.0,-8.6),(38.0,19.5)),((38.0,19.5),(13.0,19.5)),((13.0,19.5),(13.0,6.3))]

def segs(s,p,q,h0,h1,mat='wall',off=0.0):  # split long walls (render depth sorting)
    n=max(1,int(math.ceil(math.hypot(q[0]-p[0],q[1]-p[1])/3.0)))
    for i in range(n):
        a=(p[0]+(q[0]-p[0])*i/n,p[1]+(q[1]-p[1])*i/n); b=(p[0]+(q[0]-p[0])*(i+1)/n,p[1]+(q[1]-p[1])*(i+1)/n)
        s.seg(a,b,h0,h1,mat,off=off)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: three-section massing on footprint rects + inset flat roofs
    for (x0,x1,y0,y1) in (WEST,CENT,AUD):
        for p,q in [((x0,y0),(x1,y0)),((x1,y0),(x1,y1)),((x1,y1),(x0,y1)),((x0,y1),(x0,y0))]: segs(s,p,q,0,EAVE)
        s.box(x0+0.45,x1-0.45,y0+0.45,y1-0.45,EAVE+0.02,EAVE+0.2,mat='roof')  # inset flat roof
    # Brick parapet + stone cap, cornice, water table: per exposed edge only
    for p,q in EDGES:
        segs(s,p,q,EAVE,TOTAL,'wall',off=0.03)                 # brick parapet
        segs(s,p,q,TOTAL-0.18,TOTAL,'trim',off=0.1)            # stone cap
        segs(s,p,q,7.9,8.25,'trim',off=0.08)                   # stone cornice/frieze
        segs(s,p,q,0.65,1.0,'trim',off=0.06)                   # stone water table
    # Stage 2: openings
    Cf=((-19.2,-11.35),(13.9,-11.35)); Ww=((-27.8,-8.8),(-18.0,-8.8)); Au=((13.0,-8.6),(38.0,-8.6))
    s.win(Cf,0.5,2.4,0.15,3.4,'arch'); s.win(Cf,0.5,2.0,0.15,3.0,'door'); s.win(Cf,0.5,1.4,4.9,7.3)
    for u in (-17.4,-15.3,-13.2,-11.1,5.8,7.9,10.0,12.1):     # 4 windows/floor, central end bays
        tt=(u+19.2)/33.1; s.win(Cf,tt,1.45,1.0,3.4); s.win(Cf,tt,1.45,4.9,7.3)
    s.win(Ww,0.82,2.0,0.15,3.1,'arch'); s.win(Ww,0.82,1.7,0.15,2.8,'door')
    s.win(Ww,0.25,1.45,1.0,3.4)                                # west wing front: lower only (no undocumented upper)
    for tt in (0.10,0.90):                                     # twin auditorium entrances
        s.win(Au,tt,1.9,0.15,3.2,'arch'); s.win(Au,tt,1.6,0.15,2.8,'door'); s.win(Au,tt,1.25,4.9,7.1)
    for i in range(6):                                         # six-window auditorium centre bay
        tt=0.32+i*0.072; s.win(Au,tt,1.4,1.0,3.4); s.win(Au,tt,1.4,4.9,7.3)
    Nf=((13.9,6.3),(-19.2,6.3))
    for tt in (0.10,0.90):
        s.win(Nf,tt,1.8,0.15,2.9,'door'); s.win(Nf,tt,1.35,4.9,7.1)
    for tt in (0.28,0.38,0.44,0.56,0.62,0.72):
        s.win(Nf,tt,1.35,1.0,3.4); s.win(Nf,tt,1.35,4.9,7.3)
    Ef=((38.0,-8.6),(38.0,19.5))
    for i in range(4):                                         # east auditorium paired windows per bay
        for d in (-0.022,0.022):
            tt=0.16+i*0.2+d; s.win(Ef,tt,0.95,1.0,3.4); s.win(Ef,tt,0.95,4.9,7.3)
    Wsd=((-27.8,3.0),(-27.8,-8.8))
    for i in range(5):                                         # west side five narrow windows/floor
        tt=0.12+i*0.19; s.win(Wsd,tt,0.9,1.0,3.4); s.win(Wsd,tt,0.9,4.9,7.3)
    # Stage 3/5: pilasters/entablature/urn+round panels, quoins, chimney, steps
    for u in (-9.15,-5.85,0.55,3.85):                          # four stone pilasters, central entry
        s.box(u-0.45,u+0.45,-11.63,-11.35,0.4,8.0,mat='trim')
        s.box(u-0.55,u+0.55,-11.65,-11.35,8.55,9.25,mat='trim')  # urn-panel block
    s.box(-9.85,4.55,-11.67,-11.35,7.85,8.55,mat='trim')       # entablature (inscription not modelled)
    for u in (-7.5,2.2):                                       # round parapet panels
        s.win(((-19.2,-11.45),(13.9,-11.45)),(u+19.2)/33.1,0.85,8.62,9.32,'disc')
    for u in (15.5,35.5):
        s.box(u-0.5,u+0.5,-8.9,-8.6,0.4,8.0,mat='wall')
        s.box(u-0.55,u+0.55,-8.95,-8.6,8.55,9.25,mat='trim')
    for (x,y) in ((-19.2,-11.35),(13.9,-11.35),(38.0,-8.6),(-27.8,-8.8)):  # brick quoining strips
        s.box(x-0.28,x+0.28,y-0.06,y+0.22,1.0,7.9,mat='trim')
    s.chimney(-2.65,6.95,7.5,11.0,1.7,mat='wall')              # large square chimney, centre rear (attached)
    s.steps(Cf,0.5,w=3.4,top=0.35,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.6m/total 9.4m parapet from two-story form + photo proportion; Overture height 7.27m.",photo_credit="NRHP nomination Photos PDF / substitute evidence in README")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
