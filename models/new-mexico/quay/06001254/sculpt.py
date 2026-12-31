#!/usr/bin/env python3
"""Odeon Theater (06001254), 123 South Second St., Tucumcari.
Evidence read/viewed: NPS nomination Section 7 and photos. 1936 two-story stucco-faced clay-tile Odeon Theater, flat roof/stepped parapet, glass block, geometric facade molding, fluted vertical column above parapet, Art Deco Odeon sign, recessed inclined entry with ticket booth, poster cases, four narrow upper windows and rectangular marquee.
Nomination availability: Text and Photos PDFs obtained from NPS and read/viewed.
MATCH: Exact-name reassignment: rejected nearest 146.8 m2 building as too small/wrong; chosen Odeon Theater footprint, NRHP point offset 184.9 m.
Anchor = primary footprint ring vertex-mean, never NRHP point.
Frame: u at 0 degrees from east; explicit masses/openings below.
No procedural generator; individual hand specification from evidence above."""
import math, sys
from pathlib import Path
REF='06001254'; NAME='Odeon Theater'; GERS='6b71a901-8dd7-4c4a-8979-360292110031'
ANG=0; EAVE=8.6; TOTAL=11.0
WALL=[0.84, 0.78, 0.7, 1]; ROOF=[0.4, 0.38, 0.36, 1]; ACCENT=[0.62, 0.16, 0.14, 1]; TEXTURE='stucco'
ANCHOR=(-103.72649038333333,35.178208649999995)
FOOTPRINTS=[{'gersId': '6b71a901-8dd7-4c4a-8979-360292110031', 'version': 2, 'outline': [[-103.7267112, 35.1781518], [-103.7263006, 35.1781509], [-103.7263004, 35.1782015], [-103.7263003, 35.1782487], [-103.7266189, 35.1782494], [-103.7267109, 35.1782496], [-103.7267112, 35.1781518]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000007000000c368b16f82ee59c09d5c9dadcd9641402c0483b57bee59c061a010a6cd9641409744acb47bee59c0904c874ecf964140cde440b47bee59c0fa8678dad0964140f4098fec80ee59c00cc457e0d096414064496f6e82ee59c0364305e2d0964140c368b16f82ee59c09d5c9dadcd964140',ANCHOR[0],ANCHOR[1])
T,_th=uv_transform(ANG)
def massing(s):
    s.walls(-20.1,12,-6.3,4.5,0,8.6)
    s.box(-19.98,11.88,-6.18,4.38,8.379999999999999,8.6,mat='roof')
    s.band(-20.1,12,-6.3,4.5,8.219999999999999,8.6,mat='trim',off=0.05)
    s.walls(12,17.3,-6.3,4.5,0,9.2)
    s.box(12.12,17.18,-6.18,4.38,8.979999999999999,9.2,mat='roof')
    s.band(12,17.3,-6.3,4.5,8.819999999999999,9.2,mat='trim',off=0.05)
def openings(s):
    for t in (0.5,): s.win(((17.3, -6.3), (17.3, 4.5)),t,2.3,0,3.5,'door')
    for t in (0.16, 0.84): s.win(((17.3, -6.3), (17.3, 4.5)),t,1.7,0.8,3.0,'rect')
    for t in (0.16, 0.3867, 0.6133, 0.84): s.win(((17.3, -6.3), (17.3, 4.5)),t,0.75,5.3,7.9,'rect')
    for t in (0.08, 0.36, 0.64, 0.92): s.win(((-20.1, -6.3), (12, -6.3)),t,1.0,5.4,7.6,'rect')
def refinement(s):
    s.box(17.3,20.6,-4.6,2.8,3.65,4.55,mat='accent')  # marquee
    s.box(17.15,17.60,-1.45,-.35,4.55,10.9,mat='accent')  # vertical sign/column
    s.box(16.5,17.3,-1.6,-.2,0,2.5,mat='trim')  # ticket booth
    s.box(-20.1,17.3,-6.55,-6.25,8.6,9.25,mat='wall')  # stepped side parapet
    # stage-5: stepped parapet, fluted column, glass block, poster cases, ODEON panels
    for v0,v1,h in ((-6.3,-4,9.75),(-4,-2,10.3),(-2,0.2,10.85),(0.2,2.4,10.3),(2.4,4.5,9.75)):
        s.box(17.05,17.45,v0,v1,9.2,h,mat='wall')
    s.cyl(17.75,-0.9,0.58,4.55,10.95,mat='trim',seg=14)  # fluted vertical column
    for dv in (-0.42,-0.21,0,0.21,0.42): s.box(18.28,18.38,-0.9+dv-0.05,-0.9+dv+0.05,4.8,10.7,mat='accent')
    for v in (-4.6,2.8):  # glass-block panels with grid
        s.box(17.30,17.46,v-0.95,v+0.95,5.0,8.1,mat='trim')
        for dv in (-0.48,0,0.48): s.box(17.46,17.54,v+dv-0.05,v+dv+0.05,5.0,8.1,mat='accent')
        for h in (5.8,6.55,7.3): s.box(17.46,17.54,v-0.95,v+0.95,h,h+0.09,mat='accent')
    for v in (-3.6,1.8):  # poster cases
        s.box(17.30,17.50,v-0.8,v+0.8,0.65,2.85,mat='trim')
        s.box(17.50,17.58,v-0.58,v+0.58,0.9,2.6,mat='accent')
    for h in [5.15+i*1.12 for i in range(5)]: s.box(17.60,17.72,-1.24,-0.56,h,h+0.8,mat='trim')  # ODEON panels
    s.box(17.3,20.6,-4.6,2.8,4.55,4.78,mat='trim')  # marquee border
    for t in (0.14,0.38,0.62,0.86): s.win(((-20.1,4.5),(12,4.5)),t,1.0,5.4,7.6,'rect')
    # stage-6: fluted column/sign + glass block at scale; sides fenestrated
    s.cyl(18.05,-0.9,0.88,4.4,11.0,mat='trim',seg=16)  # enlarged fluted column
    for dv in (-0.55,-0.28,0,0.28,0.55):
        s.box(18.78,18.98,-0.9+dv-0.08,-0.9+dv+0.08,4.7,10.8,mat='accent')  # thick flutes
    for h in [5.0+i*1.18 for i in range(5)]:
        s.box(18.55,18.95,-1.62,-0.18,h,h+0.88,mat='accent')  # ODEON letter panels
        s.box(18.95,19.08,-1.35,-0.45,h+0.18,h+0.7,mat='trim')
    for v in (-4.6,2.8):
        s.box(17.3,17.62,v-1.15,v+1.15,4.85,8.25,mat='trim')
        for dv in (-0.58,0,0.58): s.box(17.62,17.76,v+dv-0.08,v+dv+0.08,4.85,8.25,mat='accent')
        for h in (5.7,6.55,7.4): s.box(17.62,17.76,v-1.15,v+1.15,h,h+0.14,mat='accent')
    for v in (-3.6,1.8):
        s.box(17.3,17.68,v-1.0,v+1.0,0.5,3.05,mat='trim'); s.box(17.68,17.84,v-0.74,v+0.74,0.8,2.75,mat='accent')
    for t in (0.1,0.26,0.42,0.58,0.74,0.9):
        s.win(((-20.1,-6.3),(12,-6.3)),t,1.2,2.2,6.6,'rect')
        s.win(((-20.1,4.5),(12,4.5)),t,1.2,2.2,6.6,'rect')
    for u in range(-18,13,5):
        s.box(u-0.42,u+0.42,-6.68,-6.28,0,8.6,mat='trim'); s.box(u-0.42,u+0.42,4.48,4.88,0,8.6,mat='trim')
def build():
    s=UVSculptor(PTS,T,_th)
    massing(s); openings(s); refinement(s)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Eave 8.6m/total 10.6m from nomination form, documented dimensions where given, and photo proportion; Overture height not relied on.",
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
