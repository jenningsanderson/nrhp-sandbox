#!/usr/bin/env python3
"""Mountainair Municipal Auditorium (87000651), SW corner of Roosevelt Ave. and Beal St., Mountainair.
Evidence read/viewed: NPS nomination Section 7 and photos. 1934-36 two-story rough ashlar sandstone auditorium, 72x120 ft, flat/parapet roof, engaged pilasters along sides, front entrance defined by stepping pilasters, recessed entry/ticket booth, small square windows at two levels, rear smokestack.
Nomination availability: Text and Photos PDFs obtained from NPS and read/viewed.
MATCH: Point-in-footprint, score 90; Overture name Dr. Robert J. Saul Recreation Center is the renamed auditorium. Nomination dimensions match footprint.
Anchor = primary footprint ring vertex-mean, never NRHP point.
Frame: u at 0 degrees from east; explicit masses/openings below.
No procedural generator; individual hand specification from evidence above."""
import math, sys
from pathlib import Path
REF='87000651'; NAME='Mountainair Municipal Auditorium'; GERS='ce23ef1e-03f4-4bd6-910a-4d37edb7eca8'
ANG=0; EAVE=8.5; TOTAL=9.6
WALL=[0.62, 0.52, 0.4, 1]; ROOF=[0.38, 0.36, 0.34, 1]; ACCENT=[0.22, 0.2, 0.18, 1]; TEXTURE='ashlar'
ANCHOR=(-106.2435503,34.52129815714286)
FOOTPRINTS=[{'gersId': 'ce23ef1e-03f4-4bd6-910a-4d37edb7eca8', 'version': 1, 'outline': [[-106.2437617, 34.5214011], [-106.2437619, 34.5213771], [-106.2437629, 34.5212017], [-106.2434856, 34.5212006], [-106.2433606, 34.5212001], [-106.24336, 34.521307], [-106.2433594, 34.5213995], [-106.2437617, 34.5214011]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('010300000001000000080000001c61acca998f5ac0994c7045bd424140b12083cb998f5ac011b11c7cbc42414099deb4cf998f5ac04f0fc0bcb64241400143a044958f5ac0ead385b3b6424140a3885638938f5ac0021654afb6424140e449d235938f5ac083161230ba424140260b4e33938f5ac04c530438bd4241401c61acca998f5ac0994c7045bd424140',ANCHOR[0],ANCHOR[1])
T,_th=uv_transform(ANG)
def massing(s):
    s.walls(-19.4,17.5,-10.8,11.3,0,8.5)
    s.box(-19.279999999999998,17.38,-10.680000000000001,11.180000000000001,8.28,8.5,mat='roof')
    s.band(-19.4,17.5,-10.8,11.3,8.12,8.5,mat='trim',off=0.05)
    s.walls(-3,3,-12.2,-10.8,0,7.0)
    s.box(-2.88,2.88,-12.08,-10.92,6.78,7.0,mat='roof')
    s.band(-3,3,-12.2,-10.8,6.62,7.0,mat='trim',off=0.05)
def openings(s):
    for t in (0.08, 0.185, 0.29, 0.395, 0.5, 0.605, 0.71, 0.815, 0.92): s.win(((-19.4, -10.8), (17.5, -10.8)),t,0.9,1.8,3.0,'rect')
    for t in (0.08, 0.185, 0.29, 0.395, 0.5, 0.605, 0.71, 0.815, 0.92): s.win(((-19.4, -10.8), (17.5, -10.8)),t,0.9,5.6,6.8,'rect')
    for t in (0.08, 0.185, 0.29, 0.395, 0.5, 0.605, 0.71, 0.815, 0.92): s.win(((-19.4, 11.3), (17.5, 11.3)),t,0.95,1.4,3.2,'rect')
    for t in (0.08, 0.185, 0.29, 0.395, 0.5, 0.605, 0.71, 0.815, 0.92): s.win(((-19.4, 11.3), (17.5, 11.3)),t,0.95,5.2,7.0,'rect')
    for t in (0.5,): s.win(((-3, -12.2), (3, -12.2)),t,1.9,0,3.0,'door')
def refinement(s):
    [s.box(u-.28,u+.28,-11.15,-10.75,0,8.7,mat='wall') for u in range(-18,18,4)]  # engaged pilasters
    [s.box(u-.28,u+.28,10.95,11.35,0,8.7,mat='wall') for u in range(-18,18,4)]
    s.chimney(14,9.5,8.5,11.2,1.0)  # rear smokestack
    s.band(-19.4,17.5,-10.8,11.3,8.15,8.55,mat='trim',off=0.08)
    # stage-5: legible ashlar pilasters, stepping entry pilasters, recessed entry/ticket booth
    for u in range(-18,18,4):
        s.box(u-0.48,u+0.48,-11.38,-10.72,0,9.0,mat='trim')
        s.box(u-0.48,u+0.48,10.72,11.38,0,9.0,mat='trim')
    for u,h in ((-3.6,7.6),(-1.8,8.6),(1.8,8.6),(3.6,7.6)):  # pilasters stepping up to entry
        s.box(u-0.5,u+0.5,-12.55,-11.95,0,h,mat='trim')
    s.box(-1.7,1.7,-12.34,-12.20,0,3.4,mat='accent')  # recessed entry shadow panel
    s.box(-0.85,0.85,-13.15,-12.2,0,2.55,mat='trim')  # ticket booth
    s.box(-0.6,0.6,-13.28,-13.15,1.15,2.15,mat='accent')
    s.steps(((-3,-12.2),(3,-12.2)),0.5,w=4.2,top=0.35,n=2)
    for t in (0.2,0.5,0.8):
        s.win(((-19.4,-10.8),(-19.4,11.3)),t,0.9,1.8,3.0,'rect')
        s.win(((17.5,-10.8),(17.5,11.3)),t,0.9,5.6,6.8,'rect')
    for i in range(6):  # segmented flat cap + parapet
        u0=-19.4+i*6.15; s.box(u0,u0+6.05,-10.8,11.3,8.5,8.66,mat='roof')
    s.box(-19.4,17.5,-11.05,-10.72,8.5,9.05,mat='wall'); s.box(-19.4,17.5,10.72,11.05,8.5,9.05,mat='wall')
    # stage-6: recessed entry + ticket booth at facade scale
    s.box(-2.5,2.5,-12.55,-12.18,0,4.3,mat='accent')  # deep entry recess
    s.box(-1.9,-0.12,-12.72,-12.55,0,3.5,mat='trim'); s.box(0.12,1.9,-12.72,-12.55,0,3.5,mat='trim')
    s.box(-1.9,1.9,-12.72,-12.55,3.5,4.15,mat='accent')  # transom
    s.box(-1.25,1.25,-13.85,-12.55,0,2.9,mat='trim')  # projecting ticket booth
    s.box(-0.95,0.95,-14.05,-13.85,1.0,2.55,mat='accent')  # booth glazing
    s.box(-1.5,1.5,-14.1,-12.4,2.9,3.25,mat='accent')  # booth cap
    for u,h in ((-3.6,7.6),(-1.8,8.6),(1.8,8.6),(3.6,7.6)):
        s.box(u-0.68,u+0.68,-12.85,-12.05,0,h,mat='trim')
        s.box(u-0.85,u+0.85,-12.95,-11.95,h,h+0.42,mat='accent')  # pilaster caps
    s.box(-3.4,3.4,-12.9,-12.6,4.45,5.25,mat='accent')  # entry sign band
    for u in [x*0.95 for x in range(-3,4)]: s.box(u-0.22,u+0.22,-13.05,-12.9,4.62,5.1,mat='trim')
    s.steps(((-3,-13.85),(3,-13.85)),0.5,w=5.6,top=0.38,n=3)
def build():
    s=UVSculptor(PTS,T,_th)
    massing(s); openings(s); refinement(s)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Eave 8.5m/total 9.6m from nomination form, documented dimensions where given, and photo proportion; Overture height not relied on.",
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
