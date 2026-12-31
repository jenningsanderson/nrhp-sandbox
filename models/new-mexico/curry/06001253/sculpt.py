#!/usr/bin/env python3
"""Lyceum Theater (06001253), 409 Main St., Clovis.
Evidence read/viewed: NPS nomination Section 7 and photos. 1919-20 two-story poured-concrete/stucco theater, vaulted roof masked by stepped parapet, rear fly tower, recessed entry flanked by commercial spaces, ticket booth, rectangular marquee, vertical neon sign, second facade with four 15/15 stained-glass windows flanked by casements, pilasters and rounded stepping.
Nomination availability: Text and Photos PDFs obtained from NPS and read/viewed.
MATCH: Exact name, score 115, point-in-footprint; long footprint fits auditorium depth from Main St. facade.
Anchor = primary footprint ring vertex-mean, never NRHP point.
Frame: u at 0 degrees from east; explicit masses/openings below.
No procedural generator; individual hand specification from evidence above."""
import math, sys
from pathlib import Path
REF='06001253'; NAME='Lyceum Theater'; GERS='ce018255-3b68-4623-a4ee-1dd40f19fced'
ANG=0; EAVE=10.0; TOTAL=13.2
WALL=[0.84, 0.78, 0.7, 1]; ROOF=[0.38, 0.36, 0.34, 1]; ACCENT=[0.62, 0.16, 0.14, 1]; TEXTURE='stucco'
ANCHOR=(-103.204965425,34.40226185)
FOOTPRINTS=[{'gersId': 'ce018255-3b68-4623-a4ee-1dd40f19fced', 'version': 1, 'outline': [[-103.2047316, 34.4022007], [-103.2047271, 34.4023256], [-103.2052041, 34.4023244], [-103.2051989, 34.4021967], [-103.2047316, 34.4022007]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('010300000001000000050000004c9d91521acd59c0d37602507b334140b7c6b13f1acd59c0fa2bbf677f33414054a0601022cd59c00031ae5d7f334140362b91fa21cd59c09187742e7b3341404c9d91521acd59c0d37602507b334140',ANCHOR[0],ANCHOR[1])
T,_th=uv_transform(ANG)
def massing(s):
    s.walls(-22,-14,-7,7,0,10.0)
    s.box(-21.88,-14.12,-6.88,6.88,9.78,10.0,mat='roof')
    s.band(-22,-14,-7,7,9.62,10.0,mat='trim',off=0.05)
    s.walls(-14,22,-7,7,0,9.0)
    s.box(-14,22,-7.00,-5.00,8.85,9.53,mat='roof')  # barrel-vault step
    s.box(-14,22,-5.00,-3.00,8.85,10.35,mat='roof')  # barrel-vault step
    s.box(-14,22,-3.00,-1.00,8.85,10.84,mat='roof')  # barrel-vault step
    s.box(-14,22,-1.00,1.00,8.85,11.00,mat='roof')  # barrel-vault step
    s.box(-14,22,1.00,3.00,8.85,10.84,mat='roof')  # barrel-vault step
    s.box(-14,22,3.00,5.00,8.85,10.35,mat='roof')  # barrel-vault step
    s.box(-14,22,5.00,7.00,8.85,9.53,mat='roof')  # barrel-vault step
    s.walls(16,22,-5,5,0,13.2)
    s.box(16.12,21.88,-4.88,4.88,12.979999999999999,13.2,mat='roof')
    s.band(16,22,-5,5,12.819999999999999,13.2,mat='trim',off=0.05)
def openings(s):
    for t in (0.5,): s.win(((-22, -7), (-22, 7)),t,2.2,0,3.5,'door')
    for t in (0.16, 0.84): s.win(((-22, -7), (-22, 7)),t,2.4,0.6,3.3,'rect')
    for t in (0.24, 0.4133, 0.5867, 0.76): s.win(((-22, -7), (-22, 7)),t,1.25,5.0,8.6,'rect')
    for t in (0.07, 0.93): s.win(((-22, -7), (-22, 7)),t,0.9,5.0,8.2,'rect')
    for t in (0.08, 0.29, 0.5, 0.71, 0.92): s.win(((-14, 7), (16, 7)),t,1.0,5.5,8.0,'rect')
def refinement(s):
    s.box(-25.2,-22,-4.2,4.2,3.7,4.7,mat='accent')  # marquee
    s.box(-22.55,-22.05,-.55,.55,4.7,12.9,mat='accent')  # vertical sign
    s.box(-22.7,-22,-1.3,1.3,0,2.6,mat='trim')  # ticket booth
    [s.box(-22.25,-21.95,v-.3,v+.3,0,10.2,mat='wall') for v in (-6,-3,3,6)]  # pilasters
    # stage-5: stepped parapet, stained-glass grid, pilasters, poster cases, LYCEUM letter panels
    for v0,v1,h in ((-7,-4.5,10.7),(-4.5,-2,11.35),(-2,2,11.9),(2,4.5,11.35),(4.5,7,10.7)):
        s.box(-22.35,-21.95,v0,v1,10.0,h,mat='wall')
    for v in (-4.15,-1.38,1.38,4.15):  # four stained-glass windows with mullion grid
        s.box(-22.22,-22.08,v-0.72,v+0.72,4.95,8.7,mat='accent')
        for dv in (-0.36,0,0.36): s.box(-22.30,-22.22,v+dv-0.05,v+dv+0.05,4.95,8.7,mat='trim')
        for h in (5.9,6.85,7.8): s.box(-22.30,-22.22,v-0.72,v+0.72,h,h+0.1,mat='trim')
    for v in (-6.2,-2.8,2.8,6.2): s.box(-22.42,-22.02,v-0.42,v+0.42,0,10.35,mat='trim')  # pilasters
    for v in (-3.4,3.4):  # poster cases flanking entry
        s.box(-22.30,-22.10,v-0.85,v+0.85,0.7,2.9,mat='trim')
        s.box(-22.38,-22.30,v-0.62,v+0.62,0.95,2.65,mat='accent')
    for h in [5.3+i*1.08 for i in range(7)]: s.box(-22.68,-22.55,-0.34,0.34,h,h+0.78,mat='trim')  # LYCEUM panels
    s.box(-25.2,-22,-4.2,4.2,4.7,4.92,mat='trim')  # marquee cap/border
    for t in (0.14,0.32,0.5,0.68,0.86): s.win(((-14,-7),(16,-7)),t,1.0,5.5,8.0,'rect')
    # stage-6: stained glass + pilasters at scale; sides fenestrated; vault ribs
    for v in (-4.15,-1.38,1.38,4.15):
        s.box(-22.62,-22.3,v-0.88,v+0.88,4.75,8.9,mat='accent')
        for dv in (-0.44,0,0.44): s.box(-22.78,-22.62,v+dv-0.07,v+dv+0.07,4.75,8.9,mat='trim')
        for h in (5.8,6.85,7.9): s.box(-22.78,-22.62,v-0.88,v+0.88,h,h+0.14,mat='trim')
        s.box(-22.7,-22.3,v-1.02,v+1.02,8.9,9.2,mat='trim')
    for v in (-6.2,-2.8,2.8,6.2): s.box(-22.75,-22.15,v-0.52,v+0.52,0,10.5,mat='trim')
    s.box(-23.0,-22.1,-0.95,0.95,4.65,13.05,mat='accent')  # enlarged vertical sign
    for h in [5.05+i*1.12 for i in range(7)]: s.box(-23.22,-23.0,-0.58,0.58,h,h+0.85,mat='trim')
    for t in (0.1,0.26,0.42,0.58,0.74,0.9):
        s.win(((-14,7),(16,7)),t,1.25,2.0,6.8,'rect')
        s.win(((-14,-7),(16,-7)),t,1.25,2.0,6.8,'rect')
    for u in range(-12,17,4):
        s.box(u-0.42,u+0.42,6.95,7.35,0,9.0,mat='trim'); s.box(u-0.42,u+0.42,-7.35,-6.95,0,9.0,mat='trim')
    for v,h in ((-6,9.6),(-4,10.42),(-2,10.91),(0,11.07),(2,10.91),(4,10.42),(6,9.6)):
        s.box(-14,16,v-0.16,v+0.16,h,h+0.18,mat='trim')  # vault ribs
def build():
    s=UVSculptor(PTS,T,_th)
    massing(s); openings(s); refinement(s)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Eave 10.0m/total 13.2m from nomination form, documented dimensions where given, and photo proportion; Overture height not relied on.",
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
