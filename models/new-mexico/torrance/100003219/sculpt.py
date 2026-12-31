#!/usr/bin/env python3
"""Willard Mercantile Company (100003219), 101 E Broadway, Mountainair.
Evidence read/viewed: NPS nomination Section 7 and photos. c.1916 one-story structural-clay-tile mercantile, stucco, centered entrance, three large display windows with transoms, wood storefront, pressed-metal cornice, rear two-story pyramidal-roof elevator tower; later building to east is not the historic mercantile.
Nomination availability: Photos PDF not digitized; photos embedded in Text PDF and viewed there.
MATCH: Point-in-footprint, score 90. Footprint merges rear ranges; historic main block and elevator tower modelled, later east building excluded.
Anchor = primary footprint ring vertex-mean, never NRHP point.
Frame: u at 0 degrees from east; explicit masses/openings below.
No procedural generator; individual hand specification from evidence above."""
import math, sys
from pathlib import Path
REF='100003219'; NAME='Willard Mercantile Company'; GERS='a17845cc-0501-4808-87fe-37c302bef093'
ANG=0; EAVE=4.6; TOTAL=8.6
WALL=[0.82, 0.75, 0.63, 1]; ROOF=[0.45, 0.43, 0.4, 1]; ACCENT=[0.13, 0.42, 0.44, 1]; TEXTURE='stucco'
ANCHOR=(-106.24026725,34.5206748875)
FOOTPRINTS=[{'gersId': 'a17845cc-0501-4808-87fe-37c302bef093', 'version': 2, 'outline': [[-106.2402674, 34.5207448], [-106.2404605, 34.5207456], [-106.2404617, 34.520542], [-106.2402669, 34.5205412], [-106.240139, 34.5205407], [-106.240138, 34.5206951], [-106.2401374, 34.5207946], [-106.2402671, 34.5207951], [-106.2402674, 34.5207448]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000009000000e052848a608f5ac0f2c7fec3a7424140b5de6fb4638f5ac098c4b4caa7424140325c78b9638f5ac0e318c91ea1424140ec736b88608f5ac03c1c1318a1424140a0dff76f5e8f5ac0545ee113a1424140b821c66b5e8f5ac0fed71423a6424140f9e241695e8f5ac07a77bf65a942414081334289608f5ac06235f169a9424140e052848a608f5ac0f2c7fec3a7424140',ANCHOR[0],ANCHOR[1])
T,_th=uv_transform(ANG)
def massing(s):
    s.walls(-17.8,11.9,-14.8,2.2,0,4.6)
    s.box(-17.68,11.780000000000001,-14.680000000000001,2.08,4.38,4.6,mat='roof')
    s.band(-17.8,11.9,-14.8,2.2,4.22,4.6,mat='trim',off=0.05)
    s.walls(-17.8,0,2.2,7.8,0,4.2)
    s.box(-17.68,-0.12,2.3200000000000003,7.68,3.98,4.2,mat='roof')
    s.band(-17.8,0,2.2,7.8,3.8200000000000003,4.2,mat='trim',off=0.05)
    s.walls(0,11.9,2.2,10,0,4.2)
    s.box(0.12,11.780000000000001,2.3200000000000003,9.88,3.98,4.2,mat='roof')
    s.band(0,11.9,2.2,10,3.8200000000000003,4.2,mat='trim',off=0.05)
    s.walls(1,8,7.5,13.8,0,7.2)
    s.pyramid(4.5,10.65,3.7,3.35,7.2,8.6)
def openings(s):
    for t in (0.59,): s.win(((-17.8, -14.8), (11.9, -14.8)),t,1.9,0,3.2,'door')
    for t in (0.17, 0.36, 0.82): s.win(((-17.8, -14.8), (11.9, -14.8)),t,3.6,0.55,3.35,'rect')
    for t in (0.17, 0.36, 0.82): s.win(((-17.8, -14.8), (11.9, -14.8)),t,3.6,3.45,4.05,'rect')
    for t in (0.08, 0.36, 0.64, 0.92): s.win(((-17.8, -14.8), (-17.8, 7.8)),t,1.2,2.6,4.0,'rect')
def refinement(s):
    s.band(-17.8,11.9,-14.8,2.2,4.25,4.65,mat='trim',off=0.09)  # pressed-metal cornice
    s.box(-8,5,-14.95,-14.82,3.95,4.45,mat='accent')  # sign band
    # stage-5: flat parapet mercantile (segmented flat cap + parapet), bigger rear elevator tower
    for i in range(6):
        u0=-17.8+i*4.95; s.box(u0,u0+4.9,-14.8,2.2,4.6,4.74,mat='roof')
    s.box(-17.8,11.9,-15.05,-14.72,4.6,5.2,mat='wall')  # south parapet
    s.box(-18.05,-17.72,-14.8,2.2,4.6,5.2,mat='wall'); s.box(11.72,12.05,-14.8,2.2,4.6,5.2,mat='wall')
    for u in (-15.5,-9.5,-3.5,2.5,8.5): s.box(u-0.14,u+0.14,-14.98,-14.82,0.5,4.1,mat='trim')  # wood storefront posts
    for u in [x*1.1 for x in range(-6,5)]: s.box(u-0.15,u+0.15,-15.02,-14.94,4.02,4.38,mat='trim')
    for h in (2.2,4.6): s.box(3.7,5.3,7.36,7.5,h,h+1.5,mat='accent')  # tower windows, rear face
    for u in range(-14,10,4): s.box(u-0.7,u+0.7,9.86,10.0,3.2,4.0,mat='accent')  # rear clerestory
    # stage-6: elevator tower + pyramidal cap at scale; sign band below parapet
    s.walls(0.2,8.8,7.2,14.2,0,7.9)
    s.pyramid(4.5,10.7,4.6,3.8,7.9,9.6)
    s.band(0.2,8.8,7.2,14.2,7.45,7.95,mat='trim',off=0.1)
    for h in (2.0,4.4):
        s.box(3.4,5.6,14.2,14.42,h,h+1.8,mat='accent')
        s.box(8.8,9.02,9.6,11.8,h,h+1.8,mat='accent')
    s.box(-13,7,-15.28,-15.02,3.55,4.35,mat='accent')  # projecting sign band
    for u in [x*1.35-11 for x in range(14)]:
        s.box(u-0.24,u+0.24,-15.44,-15.28,3.72,4.2,mat='trim')  # letter bars
    for u in (-12.8,-7.6,6.4):  # teal display windows, bold frames
        s.box(u-1.85,u+1.85,-15.06,-14.84,0.45,3.45,mat='accent')
        s.box(u-0.09,u+0.09,-15.16,-15.06,0.45,3.45,mat='trim')
        s.box(u-1.85,u+1.85,-15.16,-15.06,3.15,3.45,mat='trim')
    s.box(-3.2,-0.6,-15.1,-14.86,0,3.45,mat='accent')  # entry doors
def build():
    s=UVSculptor(PTS,T,_th)
    massing(s); openings(s); refinement(s)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Eave 4.6m/total 7.4m from nomination form, documented dimensions where given, and photo proportion; Overture height not relied on.",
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
