#!/usr/bin/env python3
"""Charley's Automotive Service (100001715), 1310 W. Santa Fe Ave., Grants.
Evidence read/viewed: NPS nomination Section 7 and photos. Pumice-block automotive complex: service building with stepped parapet and two red corrugated sliding doors facing W. Santa Fe Ave., Star Cafe to the east with centered door flanked by windows and stepped parapet; Diaz House and sheds behind.
Nomination availability: Photos PDF not digitized; photos embedded in Text PDF and viewed there.
MATCH: Complex match: primary candidate 0 is the service building; candidate 2, 18 m east, is modelled as the Star Cafe. Diaz House/sheds are flagged, not modelled.
Anchor = primary footprint ring vertex-mean, never NRHP point.
Frame: u at 0 degrees from east; explicit masses/openings below.
No procedural generator; individual hand specification from evidence above."""
import math, sys
from pathlib import Path
REF='100001715'; NAME="Charley's Automotive Service"; GERS='3cb0da4e-49e6-49aa-8239-86ee1871e2fe'
ANG=0; EAVE=3.8; TOTAL=4.6
WALL=[0.8, 0.72, 0.6, 1]; ROOF=[0.42, 0.4, 0.38, 1]; ACCENT=[0.58, 0.16, 0.12, 1]; TEXTURE='stucco'
ANCHOR=(-107.8639024625,35.1554132375)
FOOTPRINTS=[{'gersId': '3cb0da4e-49e6-49aa-8239-86ee1871e2fe', 'version': 4, 'outline': [[-107.8639252, 35.1553547], [-107.8638653, 35.1553414], [-107.8638158, 35.1554905], [-107.8638708, 35.1555027], [-107.8638965, 35.1554251], [-107.863954, 35.1554378], [-107.8639723, 35.1553827], [-107.8639198, 35.155371], [-107.8639252, 35.1553547]]}, {'gersId': 'fe53bcd2-9645-4d9e-8661-80c5eb54f843', 'version': 4, 'outline': [[-107.8637386, 35.1553314], [-107.863676, 35.1553287], [-107.8636704, 35.1554176], [-107.8637329, 35.1554203], [-107.8637386, 35.1553314]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('010300000001000000090000002d0cec8c4af75ac0d3e3ada9e29341408de9ae9149f75ac0805b1c3ae293414028b110c248f75ac05a2bda1ce79341400a7ec0a849f75ac048783183e79341403fa88b144af75ac020bd3cf8e4934140e6cfb7054bf75ac0f6c7c562e5934140984979524bf75ac09d6e8f94e39341407bd745764af75ac098df6932e39341402d0cec8c4af75ac0d3e3ada9e2934140',ANCHOR[0],ANCHOR[1])
T,_th=uv_transform(ANG)
def massing(s):
    s.walls(-5.3,5.3,-8,6,0,3.8)
    s.box(-5.18,5.18,-7.88,5.88,3.5799999999999996,3.8,mat='roof')
    s.band(-5.3,5.3,-8,6,3.42,3.8,mat='trim',off=0.05)
    s.walls(-4,4,6,9,0,3.2)
    s.box(-3.88,3.88,6.12,8.88,2.98,3.2,mat='roof')
    s.band(-4,4,6,9,2.8200000000000003,3.2,mat='trim',off=0.05)
    s.walls(15.15,20.85,-9.1,0.7,0,3.6)
    s.box(15.27,20.73,-8.98,0.58,3.38,3.6,mat='roof')
    s.band(15.15,20.85,-9.1,0.7,3.22,3.6,mat='trim',off=0.05)
def openings(s):
    for t in (0.27, 0.73): s.win(((-5.3, -8), (5.3, -8)),t,2.7,0,2.9,'rect')
    for t in (0.5,): s.win(((-5.3, -8), (5.3, -8)),t,1.1,0.9,2.5,'rect')
    for t in (0.5,): s.win(((15.15, -9.1), (20.85, -9.1)),t,1.2,0,2.6,'door')
    for t in (0.18, 0.82): s.win(((15.15, -9.1), (20.85, -9.1)),t,1.3,0.8,2.5,'rect')
    for t in (0.08, 0.5, 0.92): s.win(((5.3, -8), (5.3, 6)),t,1.1,1.2,2.7,'rect')
    for t in (0.08, 0.5, 0.92): s.win(((-5.3, -8), (-5.3, 6)),t,1.1,1.2,2.7,'rect')
def refinement(s):
    s.box(-5.3,5.3,-8.25,-7.95,3.8,4.55,mat='wall')  # stepped parapet
    s.box(-2.5,2.5,-8.3,-7.92,4.55,4.95,mat='wall')
    s.box(15.15,20.85,-9.35,-9.05,3.6,4.3,mat='wall')
    s.box(-4.8,4.8,-8.32,-8.24,3.05,3.65,mat='accent')  # business sign band
    s.chimney(4.6,3.5,3.6,5.2,0.7)
    # stage-5: Diaz House (L-plan) and both sheds behind the commercial pair
    s.walls(8,18,14,20,0,3.4); s.box(7.9,18.1,13.9,20.1,3.4,3.58,mat='roof')
    s.walls(8,13,20,25,0,3.4); s.box(7.9,13.1,19.9,25.1,3.4,3.58,mat='roof')
    for u in (10,12,16): s.box(u-0.55,u+0.55,13.86,14.0,1.0,2.5,mat='accent')
    s.box(13.4,14.6,13.86,14.0,0,2.6,mat='accent')
    s.walls(-2,6,16,22,0,3.0); s.roof_shed_v(-2,6,16,22,3.0,3.5,over=0.25)  # large shed
    s.box(1.2,2.8,15.86,16.0,0,2.5,mat='accent')
    s.walls(-9,-4,10,14,0,2.6); s.box(-9.1,-3.9,9.9,14.1,2.6,2.78,mat='roof')  # small shed
    # red corrugated sliding doors with slats; stepped parapets on both fronts
    for u in (-2.45,2.45):
        s.box(u-1.35,u+1.35,-8.16,-8.02,0,2.95,mat='accent')
        for h in (0.6,1.2,1.8,2.4): s.box(u-1.35,u+1.35,-8.22,-8.16,h,h+0.09,mat='trim')
    s.box(-5.3,-3.4,-8.28,-7.92,4.55,4.85,mat='wall'); s.box(3.4,5.3,-8.28,-7.92,4.55,4.85,mat='wall')
    s.box(15.15,16.6,-9.38,-9.02,4.3,4.6,mat='wall'); s.box(19.4,20.85,-9.38,-9.02,4.3,4.6,mat='wall')
    s.box(16.0,19.9,-9.24,-9.12,2.85,3.45,mat='accent')  # Star Cafe sign panel
    for u in [16.6,17.4,18.2,19.0]: s.box(u-0.14,u+0.14,-9.32,-9.24,2.97,3.33,mat='trim')
    # stage-6: Diaz House/sheds differentiated; cafe/service signage at scale
    s.roof_gable(8,18,14,20,3.4,4.9,axis='u',over=0.35)  # Diaz House pitched roof
    s.box(9,17,12.9,14.05,2.55,2.78,mat='roof')  # house porch roof
    for u in (9.4,12,14.6,16.6): s.column(u,13.1,0,2.55,0.1,mat='trim')
    s.chimney(16.5,18.5,4.2,5.8,0.7)
    for u in (10,16): s.box(u-0.7,u+0.7,13.8,13.98,0.9,2.6,mat='accent')
    s.box(-2.3,6.3,15.7,22.3,3.35,3.62,mat='roof')  # large-shed roof overhang
    s.box(-0.6,3.4,15.78,15.98,0,2.75,mat='accent')  # shed sliding door
    for h in (0.7,1.4,2.1): s.box(-0.6,3.4,15.68,15.78,h,h+0.1,mat='trim')
    s.box(-6.9,-5.6,9.82,10.0,0,2.2,mat='accent'); s.box(-9.25,-3.75,9.8,14.2,2.72,2.95,mat='roof')
    for u in (-2.45,2.45):  # red sliding doors, bolder slats/frames
        s.box(u-1.5,u+1.5,-8.34,-8.16,0,3.1,mat='accent')
        for h in (0.55,1.15,1.75,2.35): s.box(u-1.5,u+1.5,-8.44,-8.34,h,h+0.13,mat='trim')
    s.box(-5.0,5.0,-8.52,-8.34,3.1,3.85,mat='accent')  # service sign
    for u in [x*1.05 for x in range(-4,5)]: s.box(u-0.2,u+0.2,-8.64,-8.52,3.28,3.68,mat='trim')
    s.box(15.7,20.2,-9.52,-9.34,2.7,3.6,mat='accent')  # Star Cafe sign, enlarged
    for u in (16.3,17.2,18.1,19.0,19.7): s.box(u-0.2,u+0.2,-9.64,-9.52,2.92,3.4,mat='trim')
def build():
    s=UVSculptor(PTS,T,_th)
    massing(s); openings(s); refinement(s)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Eave 3.8m/total 4.6m from nomination form, documented dimensions where given, and photo proportion; Overture height not relied on.",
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
