#!/usr/bin/env python3
"""Folsom Hotel (87000726), SW Jct. of Grand Ave. and Wall St., Folsom.
Evidence read/viewed: NPS nomination Section 7 and photos. Two-story rusticated sandstone hotel, 25x50 ft main block, flat roof, north front with three continuous arched storefront openings, center double doors/transom, two small arched second-floor windows, irregular side windows, rear frame and rock additions.
Nomination availability: Text and Photos PDFs obtained from NPS and read/viewed.
MATCH: Exact name Folsom Hotel, score 41.9; footprint is larger than main block because rear additions are included.
Anchor = primary footprint ring vertex-mean, never NRHP point.
Frame: u at 86 degrees from east; explicit masses/openings below.
No procedural generator; individual hand specification from evidence above."""
import math, sys
from pathlib import Path
REF='87000726'; NAME='Folsom Hotel'; GERS='5fbd04e9-8a72-4bd9-937d-adea92a70aa8'
ANG=86; EAVE=7.2; TOTAL=7.8
WALL=[0.6, 0.48, 0.36, 1]; ROOF=[0.38, 0.36, 0.34, 1]; ACCENT=[0.25, 0.2, 0.17, 1]; TEXTURE='ashlar'
ANCHOR=(-103.91926699999999,36.84463905)
FOOTPRINTS=[{'gersId': '5fbd04e9-8a72-4bd9-937d-adea92a70aa8', 'version': 1, 'outline': [[-103.919206, 36.8447237], [-103.9193117, 36.84473], [-103.919328, 36.8445544], [-103.9192223, 36.8445481], [-103.919206, 36.8447237]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('010300000001000000050000005e126745d4fa59c0fcd3fce71f6c42402195bd00d6fa59c09cf9d51c206c424003931b45d6fa59c0b1d8cb5b1a6c42404010c589d4fa59c010b3f2261a6c42405e126745d4fa59c0fcd3fce71f6c4240',ANCHOR[0],ANCHOR[1])
T,_th=uv_transform(ANG)
def massing(s):
    s.walls(-2,9.7,-4.7,4.7,0,7.2)
    s.box(-1.88,9.58,-4.58,4.58,6.98,7.2,mat='roof')
    s.band(-2,9.7,-4.7,4.7,6.82,7.2,mat='trim',off=0.05)
    s.walls(-9.7,-2,-4.2,4.2,0,3.8)
    s.box(-9.7,-2,-4.2,4.2,3.8,3.96,mat='roof')  # flat rear-addition roof
def openings(s):
    for t in (0.08, 0.5, 0.92): s.win(((9.7, -4.7), (9.7, 4.7)),t,2.45,0.25,3.55,'arch')
    for t in (0.5,): s.win(((9.7, -4.7), (9.7, 4.7)),t,1.7,0,3.1,'door')
    for t in (0.3, 0.7): s.win(((9.7, -4.7), (9.7, 4.7)),t,0.85,4.6,6.4,'arch')
    for t in (0.08, 0.5, 0.92): s.win(((-2, 4.7), (9.7, 4.7)),t,0.85,4.4,6.2,'rect')
    for t in (0.08, 0.5, 0.92): s.win(((-2, -4.7), (9.7, -4.7)),t,0.85,1.2,3.0,'rect')
def refinement(s):
    s.band(-2,9.7,-4.7,4.7,6.85,7.25,mat='trim',off=0.08)
    s.box(9.72,9.86,-3.4,3.4,3.65,4.25,mat='accent')  # sign band
    # stage-5: flat roofs, smooth quoins, eyebrow hoods, sign bars, side/rear windows
    s.box(-2,9.7,-4.7,4.7,7.2,7.36,mat='roof')
    s.box(9.45,9.85,-4.7,4.7,7.2,7.85,mat='wall')  # front parapet
    s.band(-2,9.7,-4.7,4.7,7.2,7.7,mat='wall',off=0.03)
    for v in (-4.7,4.7):
        for h in [x*1.2 for x in range(6)]: s.box(9.55,9.92,v-0.38,v+0.38,h,h+0.66,mat='trim')  # quoins
    for v in (-1.41,1.41): s.box(9.70,9.94,v-0.68,v+0.68,6.42,6.72,mat='trim')  # eyebrow hoods
    for v in [x*0.85 for x in range(-3,4)]: s.box(9.86,9.96,v-0.15,v+0.15,3.78,4.12,mat='trim')
    for t in (0.2,0.5,0.8):
        s.win(((-2,-4.7),(9.7,-4.7)),t,0.85,4.4,6.2,'rect')
        s.win(((-9.7,-4.2),(-9.7,4.2)),t,0.9,1.0,2.7,'rect')
    s.win(((-9.7,-4.2),(-2,-4.2)),0.5,1.2,0,2.7,'door')
    # stage-6: three arched storefronts at scale
    for v in (-3.13,0,3.13):
        s.win(((9.7,-4.7),(9.7,4.7)),(v+4.7)/9.4,2.75,0.15,3.85,'arch')
        s.box(9.7,10.02,v-1.55,v+1.55,3.55,3.95,mat='trim')  # arch surround cap
        s.box(9.7,9.98,v-1.5,v-1.22,0,3.6,mat='trim'); s.box(9.7,9.98,v+1.22,v+1.5,0,3.6,mat='trim')
    s.box(9.85,10.05,-1.0,-0.1,0,3.2,mat='accent'); s.box(9.85,10.05,0.1,1.0,0,3.2,mat='accent')
    s.box(9.85,10.07,-1.0,1.0,3.2,3.7,mat='trim')  # transom
    s.box(9.7,10.12,-3.9,3.9,4.05,4.85,mat='accent')  # enlarged sign band
    for v in [x*0.95 for x in range(-3,4)]: s.box(10.12,10.28,v-0.24,v+0.24,4.24,4.68,mat='trim')
    for v in (-1.41,1.41):
        s.win(((9.7,-4.7),(9.7,4.7)),(v+4.7)/9.4,1.15,4.5,6.6,'arch')
        s.box(9.7,10.05,v-0.85,v+0.85,6.55,6.95,mat='trim')  # eyebrow hood
    s.band(-9.7,-2,-4.2,4.2,3.8,4.25,mat='trim',off=0.08)  # rear-addition cornice break
def build():
    s=UVSculptor(PTS,T,_th)
    massing(s); openings(s); refinement(s)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Eave 7.2m/total 7.8m from nomination form, documented dimensions where given, and photo proportion; Overture height not relied on.",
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
