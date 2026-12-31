#!/usr/bin/env python3
"""State Theater (06001255), 504 Main St., Clovis.
Evidence read/viewed: NPS nomination Section 7 and photos. 1940 two-story modernistic theater, barrel roof/stepped parapet, square rear fly tower, blond-brick facade with porcelain-enamel cap, circular glass-block tower above marquee with vertical STATE sign disks, porthole/glass-block windows, triangular marquee, rounded first-floor walls and recessed entry.
Nomination availability: Text and Photos PDFs obtained from NPS and read/viewed.
MATCH: Exact-name reassignment: rejected top candidate Curry County Court House (same GERS as 87000881); chosen State Theater footprint 191.5 m from offset NRHP point.
Anchor = primary footprint ring vertex-mean, never NRHP point.
Frame: u at 0 degrees from east; explicit masses/openings below.
No procedural generator; individual hand specification from evidence above."""
import math, sys
from pathlib import Path
REF='06001255'; NAME='State Theater'; GERS='100ae7f7-5f00-4252-ba68-9bdf1d7b8bf7'
ANG=0; EAVE=9.5; TOTAL=13.4
WALL=[0.8, 0.68, 0.5, 1]; ROOF=[0.38, 0.36, 0.34, 1]; ACCENT=[0.15, 0.38, 0.58, 1]; TEXTURE='brick'
ANCHOR=(-103.20577612,34.40318372)
FOOTPRINTS=[{'gersId': '100ae7f7-5f00-4252-ba68-9bdf1d7b8bf7', 'version': 1, 'outline': [[-103.2059749, 34.4032359], [-103.2059747, 34.4031049], [-103.2055097, 34.4031054], [-103.2055099, 34.4032364], [-103.2059114, 34.403236], [-103.2059749, 34.4032359]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000600000000d358b12ecd59c05c89e53b9d3341406b1382b02ecd59c0be2dfdf098334140b020281227cd59c0a6eb2ef59833414045e0fe1227cd59c0444717409d334140e93702a72dcd59c0f148bc3c9d33414000d358b12ecd59c05c89e53b9d334140',ANCHOR[0],ANCHOR[1])
T,_th=uv_transform(ANG)
def massing(s):
    s.walls(-18.3,-10,-8.7,5.8,0,9.5)
    s.box(-18.18,-10.12,-8.58,5.68,9.28,9.5,mat='roof')
    s.band(-18.3,-10,-8.7,5.8,9.12,9.5,mat='trim',off=0.05)
    s.walls(-10,24.5,-8.7,5.8,0,9.0)
    s.box(-10,24.5,-8.70,-6.63,8.85,9.53,mat='roof')  # barrel-vault step
    s.box(-10,24.5,-6.63,-4.56,8.85,10.35,mat='roof')  # barrel-vault step
    s.box(-10,24.5,-4.56,-2.49,8.85,10.84,mat='roof')  # barrel-vault step
    s.box(-10,24.5,-2.49,-0.41,8.85,11.00,mat='roof')  # barrel-vault step
    s.box(-10,24.5,-0.41,1.66,8.85,10.84,mat='roof')  # barrel-vault step
    s.box(-10,24.5,1.66,3.73,8.85,10.35,mat='roof')  # barrel-vault step
    s.box(-10,24.5,3.73,5.80,8.85,9.53,mat='roof')  # barrel-vault step
    s.walls(18,24.5,-5,3,0,12.5)
    s.box(18.12,24.38,-4.88,2.88,12.28,12.5,mat='roof')
    s.band(18,24.5,-5,3,12.12,12.5,mat='trim',off=0.05)
def openings(s):
    for t in (0.5,): s.win(((-18.3, -8.7), (-18.3, 5.8)),t,2.4,0,3.5,'door')
    for t in (0.22, 0.78): s.win(((-18.3, -8.7), (-18.3, 5.8)),t,1.45,5.0,6.45,'disc')
    for t in (0.16, 0.84): s.win(((-18.3, -8.7), (-18.3, 5.8)),t,1.8,0.7,3.2,'rect')
    for t in (0.08, 0.29, 0.5, 0.71, 0.92): s.win(((-10, 5.8), (18, 5.8)),t,1.0,5.4,7.8,'rect')
def refinement(s):
    s.cyl(-17.6,-1.45,2.05,4.55,12.7,mat='trim',seg=16)  # glass-block tower
    s.prism([(-18.3,-5.6),(-18.3,2.7),(-22.2,-1.45)],3.7,4.65,mat='accent',cap='accent')  # triangular marquee
    s.band(-18.3,-10,-8.7,5.8,9.15,9.55,mat='trim',off=0.08)
    # stage-5: circular glass-block tower over marquee, STATE disks, portholes, rounded corners
    for h in [5.6+i*1.35 for i in range(5)]:  # STATE sign disks on tower front
        s.cyl(-19.72,-1.45,0.52,h,h+0.95,mat='accent',seg=14)
        s.box(-20.30,-20.20,-1.62,-1.28,h+0.22,h+0.72,mat='trim')
    for h in (6.2,8.2,10.2): s.cyl(-17.6,-1.45,2.14,h,h+0.16,mat='accent',seg=16)  # glass-block bands
    for v in (-8.7,5.8): s.cyl(-18.3,v,1.15,0,9.5,mat='wall',seg=12)  # rounded facade corners
    s.band(-18.3,-10,-8.7,5.8,8.55,9.62,mat='trim',off=0.10)  # porcelain-enamel cap
    for v0,v1,h in ((-8.7,-5,10.15),(-5,-1.45,10.65),(-1.45,2.5,10.15),(2.5,5.8,9.8)):
        s.box(-18.55,-18.15,v0,v1,9.5,h,mat='wall')  # stepped parapet
    for v in (-6.4,3.6):  # glass-block porthole surrounds
        s.box(-18.48,-18.34,v-0.95,v+0.95,4.75,6.7,mat='trim')
    s.box(-18.48,-18.32,-3.1,0.2,0,3.5,mat='accent')  # recessed entry doors
    for t in (0.14,0.32,0.5,0.68,0.86): s.win(((-10,-8.7),(18,-8.7)),t,1.0,5.4,7.8,'rect')
    # stage-6: STATE disks/portholes/rounded walls at scale; marquee border
    for h in [5.35+i*1.42 for i in range(5)]:
        s.cyl(-19.85,-1.45,0.72,h,h+1.18,mat='accent',seg=16)  # STATE disks
        s.box(-20.68,-20.5,-1.78,-1.12,h+0.24,h+0.94,mat='trim')  # letter bars
    for v in (-6.4,3.6):
        s.box(-18.72,-18.4,v-1.25,v+1.25,4.55,7.0,mat='trim')
        s.win(((-18.72,v-1.25),(-18.72,v+1.25)),0.5,1.85,4.95,6.8,'disc')
    for v in (-8.7,5.8): s.cyl(-18.3,v,1.5,0,9.5,mat='wall',seg=14)  # rounded corners
    s.band(-18.3,-10,-8.7,5.8,8.5,9.75,mat='trim',off=0.22)  # porcelain cap, projected
    s.prism([(-18.3,-6.1),(-18.3,3.2),(-22.7,-1.45)],3.55,3.85,mat='trim',cap='trim')  # marquee border
    s.prism([(-18.3,-5.6),(-18.3,2.7),(-22.2,-1.45)],3.85,4.7,mat='accent',cap='accent')
    for v in (-4.6,1.7): s.column(-20.6,v,4.7,6.2,0.07,mat='accent')  # marquee rods
    for t in (0.12,0.3,0.5,0.7,0.88):
        s.win(((-10,5.8),(18,5.8)),t,1.2,2.2,6.8,'rect')
        s.win(((-10,-8.7),(18,-8.7)),t,1.2,2.2,6.8,'rect')
def build():
    s=UVSculptor(PTS,T,_th)
    massing(s); openings(s); refinement(s)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Eave 9.5m/total 13.4m from nomination form, documented dimensions where given, and photo proportion; Overture height not relied on.",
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
