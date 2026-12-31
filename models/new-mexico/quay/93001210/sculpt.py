#!/usr/bin/env python3
"""Blue Swallow Motel (93001210), 815 E. Tucumcari Blvd., Tucumcari.
Evidence read/viewed: NPS nomination Section 7 and photos. Blue Swallow Motel: two one-story buildings, L-plan fourteen-unit motel with metal shed roof, pink stucco over hollow tile, shell designs, stepped parapet, garages between sleeping units, casement windows/doors with metal awnings; office/manager residence with flat overhanging roof, large fixed front windows and large vertical neon sign arching over parking.
Nomination availability: Text and Photos PDFs obtained from NPS and read/viewed.
MATCH: Primary candidate 0 is office/residence, score 39.2, 0.8 m. Candidate 1 L-shaped footprint is included as motel wing; rejected larger duplicate/merged candidate 2.
Anchor = primary footprint ring vertex-mean, never NRHP point.
Frame: u at 0 degrees from east; explicit masses/openings below.
No procedural generator; individual hand specification from evidence above."""
import math, sys
from pathlib import Path
REF='93001210'; NAME='Blue Swallow Motel'; GERS='3e969a9e-8a70-4b77-aa0c-6684ef7ef723'
ANG=0; EAVE=3.8; TOTAL=6.9
WALL=[0.86, 0.7, 0.64, 1]; ROOF=[0.5, 0.48, 0.46, 1]; ACCENT=[0.1, 0.35, 0.7, 1]; TEXTURE='stucco'
ANCHOR=(-103.71641905,35.17201768333333)
FOOTPRINTS=[{'gersId': '3e969a9e-8a70-4b77-aa0c-6684ef7ef723', 'version': 1, 'outline': [[-103.7164402, 35.1720482], [-103.7165039, 35.1720487], [-103.7165046, 35.1719845], [-103.716474, 35.1719843], [-103.7164746, 35.1719356], [-103.716378, 35.1719348], [-103.7163775, 35.1719825], [-103.7163151, 35.171982], [-103.7163138, 35.1720922], [-103.7164033, 35.1720929], [-103.7164036, 35.1720631], [-103.71644, 35.1720634], [-103.7164402, 35.1720482]]}, {'gersId': 'cf7c505b-786f-456c-9a36-5f382aa5f23c', 'version': 2, 'outline': [[-103.7167457, 35.1722442], [-103.7167453, 35.171972], [-103.7166782, 35.171972], [-103.7166786, 35.1722047], [-103.7166496, 35.1722047], [-103.7166495, 35.1721839], [-103.7161095, 35.1721846], [-103.7161096, 35.1722449], [-103.7167457, 35.1722442]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000d0000008a22ff27daed59c0f72ae8ac05964140377d2c33dbed59c0dfe819b105964140bf1b1c36dbed59c09f758d9603964140cc9bc3b5daed59c075f6df94039641408ada47b8daed59c0528259fc01964140bb641c23d9ed59c0ac85a3f501964140c6850321d9ed59c0fe7dc6850396414062084a1bd8ed59c016c09481039641401a2bd615d8ed59c0c772011e07964140c60f3a8dd9ed59c0d9afe02307964140262f7c8ed9ed59c098ace52906964140f6622827daed59c056eb692c069641408a22ff27daed59c0f72ae8ac05964140',ANCHOR[0],ANCHOR[1])
T,_th=uv_transform(ANG)
def massing(s):
    s.walls(-7.8,9.6,-9.2,8.3,0,3.8)
    s.box(-7.68,9.48,-9.08,8.180000000000001,3.5799999999999996,3.8,mat='roof')
    s.band(-7.8,9.6,-9.2,8.3,3.42,3.8,mat='trim',off=0.05)
    s.walls(-29.6,28.3,18.4,25.1,0,3.6)
    s.roof_shed_v(-29.6,28.3,18.4,25.1,3.6,4.1,over=0.28)
    s.walls(-29.6,-23.5,-5,25.1,0,3.6)
    s.box(-29.48,-23.62,-4.88,24.98,3.38,3.6,mat='roof')
    s.band(-29.6,-23.5,-5,25.1,3.22,3.6,mat='trim',off=0.05)
def openings(s):
    for t in (0.42,): s.win(((-7.8, -9.2), (9.6, -9.2)),t,1.3,0,2.7,'door')
    for t in (0.16, 0.5, 0.84): s.win(((-7.8, -9.2), (9.6, -9.2)),t,2.2,0.7,3.0,'rect')
    for t in (0.08, 0.1564, 0.2327, 0.3091, 0.3855, 0.4618, 0.5382, 0.6145, 0.6909, 0.7673, 0.8436, 0.92): s.win(((-23.5, 18.4), (28.3, 18.4)),t,1.15,0.75,2.75,'rect')
    for t in (0.08, 0.248, 0.416, 0.584, 0.752, 0.92): s.win(((-23.5, -5), (-23.5, 18.4)),t,1.15,0.75,2.75,'rect')
    for t in (0.12, 0.272, 0.424, 0.576, 0.728, 0.88): s.win(((-23.5, 18.4), (28.3, 18.4)),t,2.3,0,2.55,'rect')
def refinement(s):
    s.box(-29.6,28.3,18.15,18.45,3.6,4.25,mat='wall')  # stepped parapet
    s.column(-2,-11.5,0,6.0,0.12,mat='accent')  # neon sign posts
    s.column(5,-11.5,0,6.0,0.12,mat='accent')
    s.box(-3.2,6.2,-11.85,-11.25,4.9,6.9,mat='accent')  # sign slab, lettering not modelled
    [s.box(u-.85,u+.85,17.75,18.42,2.85,3.05,mat='accent') for u in range(-21,27,4)]  # awnings
    # stage-5: office parapet/overhang, shell designs, garage rhythm, large neon sign
    s.box(-8.5,10.3,-9.9,9.0,3.8,4.08,mat='roof')  # flat overhanging office roof
    s.band(-7.8,9.6,-9.2,8.3,3.8,4.35,mat='wall',off=0.05)  # stepped office parapet base
    s.box(-3,6,-9.45,-9.20,4.35,4.85,mat='wall')
    for u in (-5.5,0.9,6.8): s.box(u-1.5,u+1.5,-9.38,-9.22,0.55,3.15,mat='accent')  # large fixed windows
    for u in range(-19,27,8):  # shell designs between units
        s.win(((-23.5,18.4),(28.3,18.4)),(u+23.5)/51.8,1.15,3.55,4.7,'disc')
    for u in range(-17,27,8):  # garages between sleeping units
        s.box(u-1.25,u+1.25,18.24,18.40,0,2.6,mat='accent')
        for h in (0.65,1.3,1.95): s.box(u-1.25,u+1.25,18.16,18.24,h,h+0.08,mat='trim')
    for u in [x*1.05-2.2 for x in range(8)]: s.box(u-0.17,u+0.17,-12.0,-11.85,5.35,6.45,mat='trim')  # MOTEL letter bars
    s.box(-3.6,-2.2,-11.72,-11.42,6.9,7.35,mat='trim')  # swallow silhouette, left
    s.box(5.2,6.6,-11.72,-11.42,6.9,7.35,mat='trim')  # swallow silhouette, right
    s.column(-2,-11.5,0,4.9,0.16,mat='accent'); s.column(5,-11.5,0,4.9,0.16,mat='accent')
    # stage-6: dominant neon sign + swallows; unit/garage rhythm explicit
    s.box(-4.6,7.6,-12.15,-11.35,4.55,7.65,mat='accent')  # enlarged neon sign panel
    for u in [x*1.32-3.6 for x in range(9)]:
        s.box(u-0.3,u+0.3,-12.42,-12.15,5.55,7.15,mat='trim')
        s.box(u-0.3,u+0.3,-11.35,-11.08,5.55,7.15,mat='trim')
    for u in [x*1.15-2.8 for x in range(8)]:
        s.box(u-0.24,u+0.24,-12.42,-12.15,4.8,5.4,mat='trim')
    for u0 in (-4.4,5.4):  # swallow silhouettes, large
        s.box(u0,u0+2.6,-11.95,-11.55,7.65,8.25,mat='trim')
        s.box(u0+0.7,u0+1.9,-11.95,-11.55,8.25,8.7,mat='trim')
        s.box(u0+2.2,u0+3.1,-11.95,-11.55,7.85,8.15,mat='trim')
    for u in (-2,5): s.column(u,-11.75,0,4.55,0.22,mat='accent')
    for u in range(-21,28,4):  # unit doors/windows alternating with garages
        s.box(u-0.75,u+0.75,18.05,18.42,0,2.75,mat='accent')
        s.box(u+1.1,u+2.5,18.05,18.42,0.75,2.75,mat='accent')
        s.box(u-1.05,u+2.8,17.8,18.45,2.85,3.18,mat='accent')  # awning
    for u in range(-19,28,8):
        s.win(((-23.5,18.4),(28.3,18.4)),(u+23.5)/51.8,1.7,3.45,5.15,'disc')  # shell discs
    for u in range(-17,28,8):
        s.box(u-1.45,u+1.45,18.0,18.42,0,2.85,mat='trim')
        for h in (0.7,1.4,2.1): s.box(u-1.45,u+1.45,17.88,18.0,h,h+0.1,mat='accent')
def build():
    s=UVSculptor(PTS,T,_th)
    massing(s); openings(s); refinement(s)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Eave 3.8m/total 6.4m from nomination form, documented dimensions where given, and photo proportion; Overture height not relied on.",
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
