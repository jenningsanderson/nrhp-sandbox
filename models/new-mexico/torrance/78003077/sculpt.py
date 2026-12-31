#!/usr/bin/env python3
"""Shaffer Hotel (78003077), Broadway St., Mountainair.
Evidence read/viewed: NPS nomination Section 7 and photos. 1923 two-story flat-roof masonry hotel with 1928 east addition, stucco, ground-floor dining/lobby/storefront openings, regular second-floor windows, Indian-design ornament and roof sign.
Nomination availability: Text and Photos PDFs obtained from NPS and read/viewed.
MATCH: Exact-name reassignment: rejected United Methodist Church and B-Street Market candidates; chosen footprint is named Shaffer Hotel. NRHP point is offset 134 m.
Anchor = primary footprint ring vertex-mean, never NRHP point.
Frame: u at 0 degrees from east; explicit masses/openings below.
No procedural generator; individual hand specification from evidence above."""
import math, sys
from pathlib import Path
REF='78003077'; NAME='Shaffer Hotel'; GERS='17046e72-a4d6-4d88-bbd6-e5e3cbc93c0f'
ANG=0; EAVE=7.4; TOTAL=9.8
WALL=[0.84, 0.78, 0.68, 1]; ROOF=[0.4, 0.38, 0.36, 1]; ACCENT=[0.42, 0.24, 0.18, 1]; TEXTURE='stucco'
ANCHOR=(-106.241083325,34.519096075)
FOOTPRINTS=[{'gersId': '17046e72-a4d6-4d88-bbd6-e5e3cbc93c0f', 'version': 2, 'outline': [[-106.2411472, 34.5192278], [-106.2412304, 34.5192287], [-106.2412356, 34.5189266], [-106.2410357, 34.5189243], [-106.2410343, 34.5190048], [-106.2409787, 34.5190042], [-106.2409749, 34.5192258], [-106.2410298, 34.5192264], [-106.2411472, 34.5192278]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('010300000001000000090000006861aaf46e8f5ac047167a0e7642414044b3a151708f5ac082d206167642414061287167708f5ac02203d42f6c424140c82a00216d8f5ac0c3cc881c6c424140b6ed201b6d8f5ac0c73bd1bf6e42414016e2ec316c8f5ac04abec8ba6e4241400aaafc216c8f5ac0a61eb3fd75424140221741086d8f5ac0239cbb02764241406861aaf46e8f5ac047167a0e76424140',ANCHOR[0],ANCHOR[1])
T,_th=uv_transform(ANG)
def massing(s):
    s.walls(-14,5,-18.8,14.6,0,7.4)
    s.box(-13.88,4.88,-18.68,14.48,7.180000000000001,7.4,mat='roof')
    s.band(-14,5,-18.8,14.6,7.0200000000000005,7.4,mat='trim',off=0.05)
    s.walls(5,9.8,-10.2,14.4,0,7.0)
    s.box(5.12,9.680000000000001,-10.08,14.280000000000001,6.78,7.0,mat='roof')
    s.band(5,9.8,-10.2,14.4,6.62,7.0,mat='trim',off=0.05)
def openings(s):
    for t in (0.08, 0.248, 0.416, 0.584, 0.752, 0.92): s.win(((9.8, -10.2), (9.8, 14.4)),t,1.3,0.7,3.1,'rect')
    for t in (0.08, 0.248, 0.416, 0.584, 0.752, 0.92): s.win(((9.8, -10.2), (9.8, 14.4)),t,1.1,4.3,6.5,'rect')
    for t in (0.5,): s.win(((9.8, -10.2), (9.8, 14.4)),t,1.8,0,3.0,'door')
    for t in (0.08, 0.36, 0.64, 0.92): s.win(((-14, -18.8), (5, -18.8)),t,1.1,4.3,6.5,'rect')
    for t in (0.08, 0.36, 0.64, 0.92): s.win(((-14, 14.6), (5, 14.6)),t,1.1,4.3,6.5,'rect')
def refinement(s):
    s.box(8.9,9.35,-5,9,8.0,9.8,mat='accent')  # roof sign slab, lettering not modelled
    s.band(-14,9.8,-18.8,14.6,6.95,7.4,mat='trim',off=0.08)
    # stage-5: regular fenestration on every face, storefronts, Indian-design ornament, roof sign
    for t in (0.10,0.26,0.42,0.58,0.74,0.90):
        s.win(((-14,-18.8),(-14,14.6)),t,1.1,4.3,6.5,'rect')
        s.win(((-14,-18.8),(-14,14.6)),t,1.2,0.7,3.1,'rect')
    for t in (0.14,0.38,0.62,0.86):
        s.win(((-14,-18.8),(5,-18.8)),t,1.2,0.7,3.1,'rect')
        s.win(((5,14.4),(9.8,14.4)),t,1.0,4.3,6.5,'rect')
        s.win(((5,-10.2),(9.8,-10.2)),t,1.0,4.3,6.5,'rect')
    for v in range(-8,13,4):  # east storefront panels between ground openings
        s.box(9.80,9.94,v-1.3,v+1.3,0.45,3.35,mat='accent')
        s.box(9.94,10.02,v-0.35,v+0.35,1.55,2.25,mat='trim')
    for v in range(-6,13,3):  # stepped Indian-design ornament diamonds over storefronts
        s.box(9.82,9.96,v-0.55,v+0.55,3.55,4.05,mat='accent')
        s.box(9.96,10.04,v-0.26,v+0.26,3.68,3.92,mat='trim')
    for i in range(5):  # segmented flat roof cap, no warped plane
        v0=-18.8+i*6.7; s.box(-14,5,v0,v0+6.6,7.4,7.54,mat='roof')
    s.box(5,9.8,-10.2,14.4,7.0,7.14,mat='roof')
    s.box(9.55,9.85,-10.2,14.4,7.0,7.55,mat='wall')  # east parapet
    for v in [x*1.05 for x in range(-4,9)]: s.box(9.35,9.47,v-0.17,v+0.17,8.35,9.45,mat='trim')  # HOTEL SHAFFER letter bars
    s.column(9.1,-4,7.4,8.0,0.09,mat='accent'); s.column(9.1,8,7.4,8.0,0.09,mat='accent')
    # stage-6: Indian-design ornament + roof sign at scale; storefronts bold
    for v in range(-8,14,3):
        s.box(9.8,10.08,v-1.05,v+1.05,3.5,4.45,mat='accent')  # stepped diamond panel
        s.box(10.08,10.24,v-0.68,v+0.68,3.68,4.28,mat='trim')
        s.box(10.24,10.38,v-0.34,v+0.34,3.84,4.12,mat='accent')
    for v in (-8,-4,0,4,8,12):
        s.box(9.8,10.04,v-1.55,v+1.55,0.35,3.45,mat='accent')
        s.box(10.04,10.16,v-0.09,v+0.09,0.35,3.45,mat='trim')
    s.box(8.75,9.6,-6,10,7.9,10.05,mat='accent')  # enlarged roof sign
    for v in [x*1.28-5.1 for x in range(12)]:
        s.box(9.6,9.82,v-0.3,v+0.3,8.35,9.65,mat='trim')
        s.box(8.53,8.75,v-0.3,v+0.3,8.35,9.65,mat='trim')
    for v in (-14,-7,0,7):  # ornament row on long west face too
        s.box(-14.3,-14.02,v-1.05,v+1.05,3.5,4.45,mat='accent')
        s.box(-14.46,-14.3,v-0.6,v+0.6,3.72,4.24,mat='trim')
def build():
    s=UVSculptor(PTS,T,_th)
    massing(s); openings(s); refinement(s)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Eave 7.4m/total 8.8m from nomination form, documented dimensions where given, and photo proportion; Overture height not relied on.",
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
