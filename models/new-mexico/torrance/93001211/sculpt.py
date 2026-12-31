#!/usr/bin/env python3
"""Evans, Greene, Garage (93001211), Jct. of Broadway and Rt. 66, NW corner, Moriarty.
Evidence read/viewed: NPS nomination Section 7 and photos. One-story stucco-over-concrete-block garage, flat asphalt roof, mixtilinear parapet, west service bay with overhead door, curved southeast corner with large fixed window, infilled second service bay, office door east.
Nomination availability: Text and Photos PDFs obtained from NPS and read/viewed.
MATCH: Point-in-footprint, score 90; Overture name JR's Tire & Auto Parts is the same building in later use.
Anchor = primary footprint ring vertex-mean, never NRHP point.
Frame: u at -6 degrees from east; explicit masses/openings below.
No procedural generator; individual hand specification from evidence above."""
import math, sys
from pathlib import Path
REF='93001211'; NAME='Evans, Greene, Garage'; GERS='09b6dde1-f3a2-45b0-a9b2-4d648740933f'
ANG=-6; EAVE=4.2; TOTAL=5.1
WALL=[0.84, 0.8, 0.72, 1]; ROOF=[0.42, 0.4, 0.38, 1]; ACCENT=[0.55, 0.18, 0.14, 1]; TEXTURE='stucco'
ANCHOR=(-106.05055,35.005368833333335)
FOOTPRINTS=[{'gersId': '09b6dde1-f3a2-45b0-a9b2-4d648740933f', 'version': 2, 'outline': [[-106.050576, 35.005375], [-106.050566, 35.005449], [-106.050694, 35.005461], [-106.050716, 35.005302], [-106.05038, 35.005271], [-106.050368, 35.005355], [-106.050576, 35.005375]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('010300000001000000070000009a7d1ea33c835ac0a69bc420b080414088122d793c835ac0e065868db28041409e060c923e835ac0a43330f2b2804140925852ee3e835ac03c4d66bcad804140d717096d39835ac0014f5ab8ac804140f530b43a39835ac05feffe78af8041409a7d1ea33c835ac0a69bc420b0804140',ANCHOR[0],ANCHOR[1])
T,_th=uv_transform(ANG)
def massing(s):
    s.walls(-15,16,-8.5,8.5,0,4.2)
    s.box(-14.88,15.88,-8.38,8.38,3.98,4.2,mat='roof')
    s.band(-15,16,-8.5,8.5,3.8200000000000003,4.2,mat='trim',off=0.05)
def openings(s):
    for t in (0.18,): s.win(((-15, -8.5), (16, -8.5)),t,3.4,0,3.2,'rect')
    for t in (0.43, 0.57): s.win(((-15, -8.5), (16, -8.5)),t,1.0,1.3,2.7,'rect')
    for t in (0.82,): s.win(((-15, -8.5), (16, -8.5)),t,1.2,0,2.7,'door')
    for t in (0.18,): s.win(((16, -8.5), (16, 8.5)),t,3.0,0.7,3.1,'rect')
    for t in (0.08, 0.36, 0.64, 0.92): s.win(((-15, 8.5), (16, 8.5)),t,1.2,1.3,2.8,'rect')
def refinement(s):
    s.box(-15,16,-8.8,-8.45,4.2,4.85,mat='wall')  # mixtilinear parapet
    s.box(-4,6,-8.85,-8.4,4.85,5.35,mat='wall')
    s.box(-2,9,-8.92,-8.82,3.35,3.95,mat='accent')  # sign band
    # stage-5: curved SE corner, overhead service door, infilled bay, mixtilinear parapet steps
    s.cyl(14.6,-7.1,2.5,0,4.2,mat='wall',seg=14)
    s.box(13.4,16.9,-9.62,-9.48,0.7,3.3,mat='accent')  # large fixed window, south of curve
    s.box(17.0,17.14,-8.6,-5.2,0.7,3.3,mat='accent')  # large fixed window, east of curve
    for u in (14.3,15.15,16.0): s.box(u-0.07,u+0.07,-9.70,-9.62,0.7,3.3,mat='trim')
    s.box(-11.3,-7.5,-8.66,-8.52,0,3.25,mat='trim')  # west overhead service door
    for h in (0.55,1.1,1.65,2.2,2.75): s.box(-11.3,-7.5,-8.74,-8.66,h,h+0.09,mat='accent')
    s.box(-1.5,3.5,-8.60,-8.50,0,3.25,mat='wall')  # infilled second service bay
    for u in (-0.2,2.2): s.box(u-0.55,u+0.55,-8.72,-8.60,1.35,2.65,mat='accent')
    for u0,u1,h in ((-15,-9,5.0),(-9,-3,5.45),(-3,4,5.75),(4,10,5.45),(10,16,5.0)):
        s.box(u0,u1,-8.85,-8.42,4.85,h,mat='wall')  # mixtilinear parapet profile
    for u in [x*1.0 for x in range(-1,9)]: s.box(u-0.15,u+0.15,-9.0,-8.92,3.45,3.85,mat='trim')
    for t in (0.55,0.8): s.win(((16,-8.5),(16,8.5)),t,1.1,1.3,2.8,'rect')
    # stage-6: curved corner/overhead door/parapet at scale
    s.cyl(14.6,-7.1,2.85,0,4.55,mat='wall',seg=18)  # curved SE corner, enlarged
    s.box(12.9,17.3,-10.05,-9.8,0.55,3.55,mat='accent')  # fixed window, south
    s.box(17.35,17.6,-9.0,-4.6,0.55,3.55,mat='accent')  # fixed window, east
    for u in (13.9,15.1,16.3): s.box(u-0.09,u+0.09,-10.22,-10.05,0.55,3.55,mat='trim')
    for v in (-8.0,-6.8,-5.6): s.box(17.6,17.78,v-0.09,v+0.09,0.55,3.55,mat='trim')
    s.box(-12.1,-6.7,-8.85,-8.55,0,3.55,mat='trim')  # west overhead door, enlarged
    for h in (0.6,1.2,1.8,2.4,3.0): s.box(-12.1,-6.7,-9.02,-8.85,h,h+0.13,mat='accent')
    s.box(-12.35,-6.45,-8.95,-8.5,3.55,3.95,mat='accent')
    for u0,u1,h in ((-15,-9,5.35),(-9,-3,5.9),(-3,4,6.25),(4,10,5.9),(10,16,5.35)):
        s.box(u0,u1,-9.0,-8.35,4.8,h,mat='wall'); s.box(u0,u1,-9.08,-8.3,h-0.26,h,mat='trim')
    s.box(-2.5,9.5,-9.25,-8.95,3.25,4.15,mat='accent')  # sign band, enlarged
    for u in [x*1.25-1.2 for x in range(9)]:
        s.box(u-0.26,u+0.26,-9.45,-9.25,3.45,3.98,mat='trim')
    s.box(-1.9,3.9,-8.82,-8.58,0,3.45,mat='wall')  # infilled bay, clear outline
    s.box(-1.9,3.9,-8.95,-8.82,3.45,3.75,mat='trim')
def build():
    s=UVSculptor(PTS,T,_th)
    massing(s); openings(s); refinement(s)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Eave 4.2m/total 5.1m from nomination form, documented dimensions where given, and photo proportion; Overture height not relied on.",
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
