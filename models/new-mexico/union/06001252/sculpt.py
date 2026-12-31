#!/usr/bin/env python3
"""Luna Theater (06001252), 2-6 Main St., Clayton.
Evidence read/viewed: NPS nomination Section 7 and photos. Mission Revival pebble-dash stucco theater, two-story auditorium with adjacent one-story store, unified facade/parapets, recessed entry with arched transom and ticket booth, triangular marquee, vertical LUNA sign, commercial windows/doors flanking entry, flat/asphalt roof behind parapet.
Nomination availability: Text and Photos PDFs obtained from NPS and read/viewed.
MATCH: Exact-name reassignment: chosen Luna Theatre footprint; rejected nearer unnamed 826.6 m2 candidate. NRHP point is offset 188.6 m.
Anchor = primary footprint ring vertex-mean, never NRHP point.
Frame: u at -64 degrees from east; explicit masses/openings below.
No procedural generator; individual hand specification from evidence above."""
import math, sys
from pathlib import Path
REF='06001252'; NAME='Luna Theater'; GERS='e3f9b264-1dc9-4c5d-827c-2de23686bde2'
ANG=-64; EAVE=8.8; TOTAL=11.4
WALL=[0.8, 0.72, 0.6, 1]; ROOF=[0.38, 0.36, 0.34, 1]; ACCENT=[0.65, 0.18, 0.14, 1]; TEXTURE='stucco'
ANCHOR=(-103.18497443999999,36.45111548)
FOOTPRINTS=[{'gersId': 'e3f9b264-1dc9-4c5d-827c-2de23686bde2', 'version': 1, 'outline': [[-103.1849851, 36.4513094], [-103.1852002, 36.4512254], [-103.1850325, 36.4509473], [-103.1848173, 36.4510313], [-103.1848371, 36.451064], [-103.1849851, 36.4513094]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000006000000d4afbecbd6cb59c04eb0a481c43942409c8df051dacb59c0f00f00c1c13942409e0c8e92d7cb59c019dc20a4b83942400bcff00bd4cb59c0767cc564bb39424099e5fc5ed4cb59c094331477bc394240d4afbecbd6cb59c04eb0a481c4394240',ANCHOR[0],ANCHOR[1])
T,_th=uv_transform(ANG)
def massing(s):
    s.walls(-18,7,-9,8.3,0,8.8)
    for i in range(5): s.box(-18+i*5,-13.1+i*5,-9,8.3,8.8,8.96,mat='roof')  # flat roof behind parapet
    s.walls(7,14.5,-9,8.3,0,4.6)
    s.box(7.12,14.38,-8.88,8.180000000000001,4.38,4.6,mat='roof')
    s.band(7,14.5,-9,8.3,4.22,4.6,mat='trim',off=0.05)
    s.walls(-18,14.5,8.3,8.8,0,9.2)
    s.box(-18,14.5,8.3,8.8,9.049999999999999,9.2,mat='wall')
def openings(s):
    for t in (0.34,): s.win(((-18, 8.8), (14.5, 8.8)),t,2.2,0,3.4,'door')
    for t in (0.08, 0.36, 0.64, 0.92): s.win(((-18, 8.8), (14.5, 8.8)),t,2.2,0.6,3.2,'rect')
    for t in (0.08, 0.5, 0.92): s.win(((-18, 8.8), (7, 8.8)),t,1.0,5.2,7.4,'rect')
def refinement(s):
    s.prism([(-5.8,8.8),(1.8,8.8),(-2.0,11.7)],3.55,4.3,mat='accent',cap='accent')  # triangular marquee
    s.box(-2.55,-1.45,8.75,9.10,4.3,11.4,mat='accent')  # vertical LUNA sign
    s.box(-3.2,-.8,8.8,9.7,0,2.5,mat='trim')  # ticket booth
    s.box(-18,14.5,8.78,8.92,8.55,9.2,mat='trim')  # parapet cap
    # stage-5: Mission stepped parapets, arched recessed entry, LUNA letter panels, moon disc
    for u0,u1,h in ((-18,-11,9.7),(-11,-5,10.25),(-5,1,10.7),(1,7,10.25),(7,14.5,9.4)):
        s.box(u0,u1,8.55,8.95,9.2,h,mat='wall')
    s.win(((-18,8.8),(14.5,8.8)),0.492,3.4,0,4.6,'arch')  # recessed arched entry surround
    s.box(-3.45,-0.55,8.80,8.94,0,3.5,mat='accent')
    for h in (5.1,6.7,8.3,9.9): s.box(-2.38,-1.62,9.10,9.22,h,h+1.15,mat='trim')  # L U N A panels
    s.win(((-18,8.8),(14.5,8.8)),0.492,1.5,7.6,9.1,'disc')  # lunar face
    for t in (0.14,0.28,0.70,0.84): s.win(((-18,8.8),(14.5,8.8)),t,1.7,0.6,3.2,'rect')
    for t in (0.2,0.5,0.8): s.win(((7,8.8),(14.5,8.8)),t,1.0,5.2,7.4,'rect')
    # stage-6: LUNA sign + Mission parapets at scale; sides fenestrated
    s.box(-3.15,-0.85,8.65,9.5,4.25,11.35,mat='accent')  # enlarged vertical sign
    for h in (4.7,6.35,8.0,9.65): s.box(-2.8,-1.2,9.5,9.72,h,h+1.35,mat='trim')  # L U N A
    for u0,u1,h in ((-18,-11,10.15),(-11,-5,10.8),(-5,1,11.25),(1,7,10.8),(7,14.5,9.9)):
        s.box(u0,u1,8.4,9.15,9.15,h,mat='wall'); s.box(u0,u1,8.4,9.22,h-0.28,h,mat='trim')
    s.win(((-18,8.8),(14.5,8.8)),0.68,2.3,7.0,9.3,'disc')  # moon disc clear of sign
    for u in (-8.5,4.8):  # poster cases flanking entry
        s.box(u-1.0,u+1.0,8.8,9.05,0.6,3.1,mat='trim'); s.box(u-0.75,u+0.75,9.05,9.18,0.9,2.8,mat='accent')
    for t in (0.14,0.32,0.5,0.68,0.86):  # rear + end windows, no blank long sides
        s.win(((-18,-9),(7,-9)),t,1.15,5.2,7.6,'rect')
        s.win(((-18,-9),(7,-9)),t,1.15,1.0,3.4,'rect')
    for t in (0.2,0.5,0.8):
        s.win(((-18,-9),(-18,8.3)),t,1.15,4.8,7.2,'rect')
        s.win(((14.5,-9),(14.5,8.3)),t,1.3,0.7,3.2,'rect')
    for u in range(-16,8,4): s.box(u-0.4,u+0.4,-9.28,-8.95,0,8.8,mat='trim')  # rear pilasters
def build():
    s=UVSculptor(PTS,T,_th)
    massing(s); openings(s); refinement(s)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Eave 8.8m/total 10.8m from nomination form, documented dimensions where given, and photo proportion; Overture height not relied on.",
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
