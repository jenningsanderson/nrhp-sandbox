#!/usr/bin/env python3
"""Clovis Baptist Hospital (82003322), 515 Prince St., Clovis.
Evidence read/viewed: NPS nomination Section 7 and photos. Two-story stuccoed hipped-roof hospital box, hollow clay tile, projecting flat-roof entry portico with square columns, double-leaf transommed door, ribbon windows and wide eaves.
Nomination availability: Text and Photos PDFs obtained from NPS and read/viewed.
MATCH: Score 38.5, 1.5 m; rectangular footprint fits hospital block.
Anchor = primary footprint ring vertex-mean, never NRHP point.
Frame: u at 0 degrees from east; explicit masses/openings below.
No procedural generator; individual hand specification from evidence above."""
import math, sys
from pathlib import Path
REF='82003322'; NAME='Clovis Baptist Hospital'; GERS='e5c322a6-983b-4cb8-b5ef-d9e2b204f47d'
ANG=0; EAVE=7.4; TOTAL=10.0
WALL=[0.88, 0.84, 0.76, 1]; ROOF=[0.45, 0.36, 0.3, 1]; ACCENT=[0.25, 0.3, 0.34, 1]; TEXTURE='stucco'
ANCHOR=(-103.1960089,34.4033832)
FOOTPRINTS=[{'gersId': 'e5c322a6-983b-4cb8-b5ef-d9e2b204f47d', 'version': 2, 'outline': [[-103.1958775, 34.4034475], [-103.1961398, 34.4034486], [-103.1961403, 34.4033189], [-103.195878, 34.4033178], [-103.1958775, 34.4034475]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('010300000001000000050000006c21c84189cc59c09413ed2aa43341406a9cf28d8dcc59c0f94e2734a43341405e7b0b908dcc59c0eaad26f49f3341406000e14389cc59c08572ecea9f3341406c21c84189cc59c09413ed2aa4334140',ANCHOR[0],ANCHOR[1])
T,_th=uv_transform(ANG)
def massing(s):
    s.walls(-12.1,12.1,-7.2,7.2,0,7.4)
    s.roof_hip(-12.1,12.1,-7.2,7.2,7.4,10.0,6.05,over=0.32)
def openings(s):
    for t in (0.5,): s.win(((-12.1, -7.2), (12.1, -7.2)),t,1.9,0,3.1,'door')
    for t in (0.08, 0.248, 0.416, 0.584, 0.752, 0.92): s.win(((-12.1, -7.2), (12.1, -7.2)),t,1.7,1.15,3.2,'rect')
    for t in (0.08, 0.248, 0.416, 0.584, 0.752, 0.92): s.win(((-12.1, -7.2), (12.1, -7.2)),t,1.7,4.6,6.7,'rect')
    for t in (0.08, 0.248, 0.416, 0.584, 0.752, 0.92): s.win(((-12.1, 7.2), (12.1, 7.2)),t,1.5,4.6,6.7,'rect')
    for t in (0.08, 0.5, 0.92): s.win(((12.1, -7.2), (12.1, 7.2)),t,1.4,1.15,3.2,'rect')
def refinement(s):
    s.box(-4.4,4.4,-10.6,-7.2,4.35,4.78,mat='roof')  # entry portico roof
    [s.box(u-.27,u+.27,-10.45,-9.9,0,4.35,mat='trim') for u in (-3.9,-1.3,1.3,3.9)]
    s.steps(((-12.1,-9.6),(12.1,-9.6)),.5,w=3.4,top=.35,n=2)
    s.band(-12.1,12.1,-7.2,7.2,7.05,7.45,mat='trim',off=0.14)  # wide eave line
    # stage-5: projecting flat-roof portico, ribbon windows, wide eaves, end fenestration
    s.box(-4.4,4.4,-10.6,-10.25,3.95,4.35,mat='trim')  # portico entablature
    s.steps(((-12.1,-10.6),(12.1,-10.6)),0.5,w=5.2,top=0.4,n=2)
    # (stage-6: stage-5 continuous window bands removed; see sash below)
    s.band(-12.1,12.1,-7.2,7.2,7.12,7.52,mat='trim',off=0.34)  # wide eave
    for t in (0.14,0.38,0.62,0.86):
        s.win(((12.1,-7.2),(12.1,7.2)),t,1.35,4.6,6.7,'rect')
        s.win(((-12.1,-7.2),(-12.1,7.2)),t,1.35,1.15,3.2,'rect')
        s.win(((-12.1,-7.2),(-12.1,7.2)),t,1.35,4.6,6.7,'rect')
    # stage-6: individual 6/6 sash (band regression removed); portico enlarged
    for v in (-7.2,7.2):
        for u in (-10.15,-6.07,-2.03,2.03,6.07,10.15):
            for h0 in ((1.15,4.6) if v<0 else (4.6,)):
                s.box(u-0.82,u+0.82,v-0.16 if v<0 else v,v if v<0 else v+0.16,h0,h0+2.05,mat='accent')
                s.box(u-0.07,u+0.07,v-0.26 if v<0 else v+0.16,v-0.16 if v<0 else v+0.26,h0,h0+2.05,mat='trim')
                for dh in (0.68,1.37):
                    s.box(u-0.82,u+0.82,v-0.26 if v<0 else v+0.16,v-0.16 if v<0 else v+0.26,h0+dh,h0+dh+0.09,mat='trim')
                s.box(u-0.95,u+0.95,v-0.24 if v<0 else v,v if v<0 else v+0.24,h0+2.05,h0+2.28,mat='trim')
    for u in (-12.1,12.1):
        for v in (-4.8,0,4.8):
            for h0 in (1.15,4.6):
                s.box(u-0.16 if u<0 else u,u if u<0 else u+0.16,v-0.72,v+0.72,h0,h0+2.05,mat='accent')
                s.box(u-0.26 if u<0 else u+0.16,u-0.16 if u<0 else u+0.26,v-0.07,v+0.07,h0,h0+2.05,mat='trim')
    for u in (-3.9,-1.3,1.3,3.9): s.column(u,-10.15,0,4.35,0.24,mat='trim')
    s.box(-4.7,4.7,-10.75,-10.3,3.9,4.5,mat='trim'); s.box(-4.7,4.7,-10.75,-7.2,4.5,4.85,mat='roof')
    s.box(-1.15,1.15,-7.42,-7.2,0,3.35,mat='accent'); s.box(-1.15,1.15,-7.5,-7.42,2.7,3.35,mat='trim')
    s.steps(((-12.1,-10.75),(12.1,-10.75)),0.5,w=6.4,top=0.42,n=3)
def build():
    s=UVSculptor(PTS,T,_th)
    massing(s); openings(s); refinement(s)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Eave 7.4m/total 10.0m from nomination form, documented dimensions where given, and photo proportion; Overture height not relied on.",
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
