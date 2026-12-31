#!/usr/bin/env python3
"""Bowlin's Old Crater Trading Post (06000150), 7650 Frontage Rd., Bluewater.
Evidence read/viewed: NPS nomination Section 7 and photos. 1954 one-story concrete-block/adobe trading post, stucco, sloping rolled-asphalt roof, long road facade with multiple entrances/windows, painted signs/murals, exposed rafters, rear wings and chimney.
Nomination availability: Text and Photos PDFs obtained from NPS and read/viewed.
MATCH: Assumptive nearest/road match: 18.4 m from NRHP point on Frontage Rd.; no competing named candidate. Footprint is the long main block only.
Anchor = primary footprint ring vertex-mean, never NRHP point.
Frame: u at 19 degrees from east; explicit masses/openings below.
No procedural generator; individual hand specification from evidence above."""
import math, sys
from pathlib import Path
REF='06000150'; NAME="Bowlin's Old Crater Trading Post"; GERS='e0918364-d3f6-4fed-a7b1-1ee273c7d755'
ANG=19; EAVE=3.6; TOTAL=4.1
WALL=[0.82, 0.74, 0.6, 1]; ROOF=[0.38, 0.35, 0.32, 1]; ACCENT=[0.12, 0.38, 0.4, 1]; TEXTURE='stucco'
ANCHOR=(-107.987255,35.284068)
FOOTPRINTS=[{'gersId': 'e0918364-d3f6-4fed-a7b1-1ee273c7d755', 'version': 4, 'outline': [[-107.987123, 35.284079], [-107.987143, 35.284126], [-107.987387, 35.284057], [-107.987367, 35.28401], [-107.987123, 35.284079]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('010300000001000000050000004888f2052dff5ac07d3d5fb35ca441406c5ed5592dff5ac0bef8a23d5ea44140b75f3e5931ff5ac09599d2fa5ba4414094895b0531ff5ac055de8e705aa441404888f2052dff5ac07d3d5fb35ca44140',ANCHOR[0],ANCHOR[1])
T,_th=uv_transform(ANG)
def massing(s):
    s.walls(-11.7,11.7,-2.8,2.8,0,3.6)
    s.roof_shed_v(-11.7,11.7,-2.8,2.8,3.6,4.1,over=0.28)
def openings(s):
    for t in (0.05, 0.24, 0.42, 0.62, 0.88): s.win(((-11.7, 2.8), (11.7, 2.8)),t,1.4,0.8,2.7,'rect')
    for t in (0.16, 0.33, 0.76): s.win(((-11.7, 2.8), (11.7, 2.8)),t,1.5,0,2.6,'door')
    for t in (0.08, 0.29, 0.5, 0.71, 0.92): s.win(((-11.7, -2.8), (11.7, -2.8)),t,1.1,1.1,2.6,'rect')
def refinement(s):
    s.brackets(((-11,2.9),(11,2.9)),3.35,n=12)  # exposed rafter ends
    s.chimney(8.5,-1.5,3.4,5.0,0.8)
    # stage-5: seven facade mural panels with diamond motifs (geometry, not a sign slab)
    for i,u in enumerate(range(-9,10,3)):
        s.box(u-1.15,u+1.15,2.80,2.92,2.72,3.52,mat='trim' if i%2 else 'accent')
        s.box(u-0.32,u+0.32,2.92,3.00,2.92,3.32,mat='accent' if i%2 else 'trim')
        s.box(u-0.14,u+0.14,3.00,3.06,3.02,3.22,mat='trim' if i%2 else 'accent')
    s.band(-11.7,11.7,-2.8,2.8,0,0.45,mat='trim',off=0.05)  # stucco base course
    for t in (0.16,0.33,0.76): s.steps(((-11.7,2.8),(11.7,2.8)),t,w=1.9,top=0.18,n=1)
    # stage-6: seven full-height facade murals; openings re-asserted in front
    for i,u in enumerate((-9,-6,-3,0,3,6,9)):
        s.box(u-1.42,u+1.42,2.8,2.98,0.3,3.5,mat='accent' if i%2==0 else 'trim')
        m='trim' if i%2==0 else 'accent'
        s.box(u-0.28,u+0.28,2.98,3.12,2.55,3.25,mat=m)  # stepped diamond motif
        s.box(u-0.72,u+0.72,2.98,3.12,1.95,2.55,mat=m)
        s.box(u-0.28,u+0.28,2.98,3.12,1.25,1.95,mat=m)
    for u in (-10.5,-6.1,-1.9,2.8,8.9):  # windows in front of murals
        s.box(u-0.75,u+0.75,3.12,3.28,0.8,2.7,mat='accent')
        s.box(u-0.08,u+0.08,3.28,3.36,0.8,2.7,mat='trim')
    for u in (-8.0,-4.0,6.1):  # entrances in front of murals
        s.box(u-0.8,u+0.8,3.12,3.3,0,2.65,mat='accent')
        s.box(u-0.95,u+0.95,3.12,3.34,2.65,2.9,mat='trim')
    for u in (-11.7,11.7): s.box(u-0.35,u+0.35,2.75,3.15,0,3.6,mat='wall')  # end piers
def build():
    s=UVSculptor(PTS,T,_th)
    massing(s); openings(s); refinement(s)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Eave 3.6m/total 4.1m from nomination form, documented dimensions where given, and photo proportion; Overture height not relied on.",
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
