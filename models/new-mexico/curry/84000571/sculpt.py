#!/usr/bin/env python3
"""Hotel Clovis (84000571), 210 Main St., Clovis.
Evidence read/viewed: NPS nomination Section 7 and photos. 1931 nine-story guest-room tower, buff brick street facades and red-brick rear, grey terrazzo/cast-stone first floor, casement/fixed windows and transommed doors, entry hoods, 3/2 double-hung windows above, Art Deco relief panels, fire escapes, vertical HOTEL CLOVIS sign and lower service masses.
Nomination availability: Text and Photos PDFs obtained from NPS and read/viewed.
MATCH: Fragmented-footprint match: candidate 1, the 15.2x14.9 m block, is identified as the nine-story tower; candidates 0 and 2 north are included only as lower fragmented service masses. Nearest fragment was not used as primary.
Anchor = primary footprint ring vertex-mean, never NRHP point.
Frame: u at 0 degrees from east; explicit masses/openings below.
No procedural generator; individual hand specification from evidence above."""
import math, sys
from pathlib import Path
REF='84000571'; NAME='Hotel Clovis'; GERS='ae8582b9-9210-48ff-9c76-4a5fb5fdb796'
ANG=0; EAVE=29.0; TOTAL=31.2
WALL=[0.78, 0.66, 0.5, 1]; ROOF=[0.4, 0.38, 0.36, 1]; ACCENT=[0.35, 0.26, 0.18, 1]; TEXTURE='brick'
ANCHOR=(-103.21520145,34.3998542)
FOOTPRINTS=[{'gersId': 'ae8582b9-9210-48ff-9c76-4a5fb5fdb796', 'version': 2, 'outline': [[-103.2152834, 34.3999222], [-103.2152852, 34.3997877], [-103.2151195, 34.3997862], [-103.2151177, 34.3999207], [-103.2152834, 34.3999222]]}, {'gersId': 'f861a5bf-acf4-40c7-9ae6-bcf312be76ee', 'version': 1, 'outline': [[-103.2152647, 34.400093], [-103.2151275, 34.4000918], [-103.2151265, 34.4001683], [-103.2152637, 34.4001696], [-103.2152647, 34.400093]]}, {'gersId': '2a48cb94-121e-4ea3-81d2-dcda249301ce', 'version': 1, 'outline': [[-103.2152795, 34.4002141], [-103.2151103, 34.4002126], [-103.2151092, 34.4003006], [-103.2152784, 34.4003021], [-103.2152795, 34.4002141]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000005000000ca970634c7cd59c0e1f890a6303341400554933bc7cd59c0e96b4c3e2c334140d74e9484c4cd59c03132b7312c3341409b92077dc4cd59c029bffb9930334140ca970634c7cd59c0e1f890a630334140',ANCHOR[0],ANCHOR[1])
T,_th=uv_transform(ANG)
def massing(s):
    s.walls(-8.2,8.2,-8.1,8.1,0,4.6)
    s.box(-8.08,8.08,-7.9799999999999995,7.9799999999999995,4.38,4.6,mat='roof')
    s.band(-8.2,8.2,-8.1,8.1,4.22,4.6,mat='trim',off=0.05)
    s.walls(-7.6,7.6,-7.5,7.5,0,29.0)
    s.box(-7.4799999999999995,7.4799999999999995,-7.38,7.38,28.78,29.0,mat='roof')
    s.band(-7.6,7.6,-7.5,7.5,28.62,29.0,mat='trim',off=0.05)
    s.walls(-6.3,6.3,26.4,34.9,0,6.0)
    s.box(-6.18,6.18,26.52,34.78,5.78,6.0,mat='roof')
    s.band(-6.3,6.3,26.4,34.9,5.62,6.0,mat='trim',off=0.05)
    s.walls(-7.8,7.8,39.7,49.4,0,5.0)
    s.box(-7.68,7.68,39.82,49.28,4.78,5.0,mat='roof')
    s.band(-7.8,7.8,39.7,49.4,4.62,5.0,mat='trim',off=0.05)
def openings(s):
    for t in (0.5,): s.win(((-7.6, -7.5), (7.6, -7.5)),t,2.0,0,3.4,'door')
    for t in (0.14, 0.38, 0.62, 0.86): s.win(((-7.6, -7.5), (7.6, -7.5)),t,1.5,0.7,3.5,'rect')
    for t in (0.08, 0.29, 0.5, 0.71, 0.92): s.win(((-7.6, -7.5), (7.6, -7.5)),t,1.05,5.4,7.3,'rect')
    for t in (0.08, 0.29, 0.5, 0.71, 0.92): s.win(((-7.6, -7.5), (7.6, -7.5)),t,1.05,8.15,10.05,'rect')
    for t in (0.08, 0.29, 0.5, 0.71, 0.92): s.win(((-7.6, -7.5), (7.6, -7.5)),t,1.05,10.9,12.8,'rect')
    for t in (0.08, 0.29, 0.5, 0.71, 0.92): s.win(((-7.6, -7.5), (7.6, -7.5)),t,1.05,13.65,15.55,'rect')
    for t in (0.08, 0.29, 0.5, 0.71, 0.92): s.win(((-7.6, -7.5), (7.6, -7.5)),t,1.05,16.4,18.3,'rect')
    for t in (0.08, 0.29, 0.5, 0.71, 0.92): s.win(((-7.6, -7.5), (7.6, -7.5)),t,1.05,19.15,21.05,'rect')
    for t in (0.08, 0.29, 0.5, 0.71, 0.92): s.win(((-7.6, -7.5), (7.6, -7.5)),t,1.05,21.9,23.8,'rect')
    for t in (0.08, 0.29, 0.5, 0.71, 0.92): s.win(((-7.6, -7.5), (7.6, -7.5)),t,1.05,24.65,26.55,'rect')
    for t in (0.08, 0.29, 0.5, 0.71, 0.92): s.win(((-7.6, -7.5), (-7.6, 7.5)),t,1.05,5.4,7.3,'rect')
    for t in (0.08, 0.29, 0.5, 0.71, 0.92): s.win(((-7.6, -7.5), (-7.6, 7.5)),t,1.05,8.15,10.05,'rect')
    for t in (0.08, 0.29, 0.5, 0.71, 0.92): s.win(((-7.6, -7.5), (-7.6, 7.5)),t,1.05,10.9,12.8,'rect')
    for t in (0.08, 0.29, 0.5, 0.71, 0.92): s.win(((-7.6, -7.5), (-7.6, 7.5)),t,1.05,13.65,15.55,'rect')
    for t in (0.08, 0.29, 0.5, 0.71, 0.92): s.win(((-7.6, -7.5), (-7.6, 7.5)),t,1.05,16.4,18.3,'rect')
    for t in (0.08, 0.29, 0.5, 0.71, 0.92): s.win(((-7.6, -7.5), (-7.6, 7.5)),t,1.05,19.15,21.05,'rect')
    for t in (0.08, 0.29, 0.5, 0.71, 0.92): s.win(((-7.6, -7.5), (-7.6, 7.5)),t,1.05,21.9,23.8,'rect')
    for t in (0.08, 0.29, 0.5, 0.71, 0.92): s.win(((-7.6, -7.5), (-7.6, 7.5)),t,1.05,24.65,26.55,'rect')
    for t in (0.08, 0.36, 0.64, 0.92): s.win(((7.6, -7.5), (7.6, 7.5)),t,1.0,8.1,10.0,'rect')
    for t in (0.08, 0.36, 0.64, 0.92): s.win(((7.6, -7.5), (7.6, 7.5)),t,1.0,13.6,15.5,'rect')
    for t in (0.08, 0.36, 0.64, 0.92): s.win(((7.6, -7.5), (7.6, 7.5)),t,1.0,19.1,21.0,'rect')
    for t in (0.08, 0.36, 0.64, 0.92): s.win(((7.6, -7.5), (7.6, 7.5)),t,1.0,24.6,26.5,'rect')
def refinement(s):
    s.box(-8.85,-8.25,-.65,.65,4.6,26.5,mat='accent')  # vertical sign slab
    s.box(-2.6,2.6,-9.2,-8.1,3.65,4.05,mat='trim')  # south entry hood
    s.box(-9.2,-8.2,-2.6,2.6,3.65,4.05,mat='trim')  # west entry hood
    s.band(-7.6,7.6,-7.5,7.5,28.35,29.05,mat='trim',off=0.10)  # Deco cap
    [s.rail(((-8.15,-6),(-8.15,6)),5.2+i*5.5,6.2+i*5.5,n=7) for i in range(4)]  # fire-escape rails
    # stage-5: denser tower fenestration, Deco relief, fire escapes, sign panels, annex openings
    for h0 in (5.4,8.15,10.9,13.65,16.4,19.15,21.9,24.65):
        for t in (0.08,0.29,0.5,0.71,0.92):
            s.win(((7.6,-7.5),(7.6,7.5)),t,1.05,h0,h0+1.9,'rect')
            s.win(((-7.6,7.5),(7.6,7.5)),t,1.05,h0,h0+1.9,'rect')
    for u in (-6.1,-3.05,0,3.05,6.1):  # Deco relief piers, street faces
        s.box(u-0.34,u+0.34,-7.72,-7.52,4.6,28.4,mat='trim')
        s.box(-7.82,-7.62,u-0.34,u+0.34,4.6,28.4,mat='trim')
    for h in (7.6,13.1,18.6,24.1):  # fire-escape platforms + rails, west face
        s.box(-8.75,-7.6,-6,6,h,h+0.16,mat='accent')
        s.rail(((-8.7,-6),(-8.7,6)),h+0.16,h+1.05,n=9)
    for h in [6.2+i*1.85 for i in range(11)]: s.box(-8.98,-8.85,-0.4,0.4,h,h+1.25,mat='trim')  # HOTEL CLOVIS panels
    s.band(-8.2,8.2,-8.1,8.1,0,4.6,mat='trim',off=0.06)  # terrazzo/cast-stone first floor
    for (u0,u1,v0,v1,h) in ((-6.3,6.3,26.4,34.9,6.0),(-7.8,7.8,39.7,49.4,5.0)):  # service annexes
        for u in range(int(u0)+2,int(u1)-1,3):
            s.box(u-0.6,u+0.6,v0-0.14,v0,1.0,3.4,mat='accent')
            s.box(u-0.6,u+0.6,v1,v1+0.14,1.0,3.4,mat='accent')
        s.box(-0.8,0.8,v0-0.14,v0,0,3.2,mat='accent')
        s.band(u0,u1,v0,v1,h,h+0.45,mat='wall',off=0.03)
    # stage-6: sign/Deco relief/fire escapes at scale; annexes linked
    s.box(-9.25,-8.35,-0.95,0.95,4.4,27.2,mat='accent')  # enlarged vertical sign
    for h in [5.3+i*1.95 for i in range(11)]:
        s.box(-9.52,-9.25,-0.62,0.62,h,h+1.45,mat='trim')  # letter panels
    for u in (-6.1,-3.05,0,3.05,6.1):
        s.box(u-0.5,u+0.5,-7.95,-7.5,4.6,28.6,mat='trim')
        s.box(-8.05,-7.6,u-0.5,u+0.5,4.6,28.6,mat='trim')
    for h in (10.2,15.7,21.2,26.7):  # Deco spandrel bands
        s.box(-7.6,7.6,-7.88,-7.52,h,h+0.55,mat='accent')
        s.box(-7.98,-7.62,-7.5,7.5,h,h+0.55,mat='accent')
    for h in (7.6,13.1,18.6):  # fire-escape diagonal stairs
        for i in range(6):
            s.box(-8.7,-7.7,-5.5+i*1.7,-4.2+i*1.7,h+0.2+i*0.85,h+0.38+i*0.85,mat='accent')
    s.walls(-4,4,8.1,26.4,0,4.2); s.box(-4.1,4.1,8.0,26.5,4.2,4.42,mat='roof')  # annex link
    s.walls(-4,4,34.9,39.7,0,4.2); s.box(-4.1,4.1,34.8,39.8,4.2,4.42,mat='roof')
    for v in (12,18,24,37):
        s.box(4.0,4.2,v-0.7,v+0.7,1.0,3.3,mat='accent'); s.box(-4.2,-4.0,v-0.7,v+0.7,1.0,3.3,mat='accent')
def build():
    s=UVSculptor(PTS,T,_th)
    massing(s); openings(s); refinement(s)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Eave 29.0m/total 31.2m from nomination form, documented dimensions where given, and photo proportion; Overture height not relied on.",
 photo_credit="NRHP nomination Text/Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
    # stage-6: every material carries explicit evidence baseColorFactor, no texture
    import json; p=HERE/"candidate.gltf"; d=json.loads(p.read_text())
    _trim=[min(1.0,c+0.20) for c in WALL[:3]]+[1]  # pale stone/stucco trim from wall colour
    _cols={"wall":WALL,"roof":ROOF,"accent":ACCENT,"trim":_trim}
    for m in d["materials"]:
        m["pbrMetallicRoughness"]["baseColorFactor"]=_cols.get(m["name"],WALL)
        m["pbrMetallicRoughness"].pop("baseColorTexture",None)
    p.write_text(json.dumps(d,separators=(",",":")))
if __name__=="__main__":
    main()
