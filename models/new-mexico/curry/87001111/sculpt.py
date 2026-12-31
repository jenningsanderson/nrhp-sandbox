#!/usr/bin/env python3
"""Clovis Central Fire Station (87001111), 320 Mitchell St., Clovis.
Evidence read/viewed: NPS nomination Section 7 and photos. 1929 two-story blonde-brick central fire station, three adjoining masses: front truncated-hipped administrative block, center apparatus/personnel mass, rear one-story apparatus addition with hose tower; concrete Deco details, recessed arched entry, tandem windows with iron railing, north overhead garage doors and roof siren.
Nomination availability: Text and Photos PDFs obtained from NPS and read/viewed.
MATCH: Point-in-footprint, score 90; footprint contains all three documented masses.
Anchor = primary footprint ring vertex-mean, never NRHP point.
Frame: u at 0 degrees from east; explicit masses/openings below.
No procedural generator; individual hand specification from evidence above."""
import math, sys
from pathlib import Path
REF='87001111'; NAME='Clovis Central Fire Station'; GERS='c5ac15ca-35c9-4a72-ba5c-0a5358574c23'
ANG=0; EAVE=8.0; TOTAL=11.2
WALL=[0.8, 0.7, 0.54, 1]; ROOF=[0.45, 0.43, 0.4, 1]; ACCENT=[0.36, 0.32, 0.28, 1]; TEXTURE='brick'
ANCHOR=(-103.20702217857142,34.401564564285714)
FOOTPRINTS=[{'gersId': 'c5ac15ca-35c9-4a72-ba5c-0a5358574c23', 'version': 1, 'outline': [[-103.2068837, 34.401486], [-103.2068494, 34.4015072], [-103.2068506, 34.4016372], [-103.2068937, 34.401637], [-103.2068941, 34.4016842], [-103.2069835, 34.4016837], [-103.206983, 34.4016307], [-103.2072048, 34.4016292], [-103.2072051, 34.401661], [-103.2072552, 34.4016606], [-103.2072536, 34.4015203], [-103.2070872, 34.4015216], [-103.2070848, 34.4013218], [-103.2068818, 34.4013234], [-103.2068837, 34.401486]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000f000000d56421953dcd59c0a3e6abe4633341409f0c44053dcd59c0e48d8296643341401c8a4c0a3dcd59c0b36d07d968334140e6cf12bf3dcd59c089ee59d768334140104fc0c03dcd59c0f3284b636a334140f2d3b8373fcd59c00b6b195f6a334140fdf49f353fcd59c0e8c880a268334140c0e4ebd742cd59c0308feb95683341401f042ed942cd59c0118aada069334140437b50ab43cd59c0be8b529d693341409c7e9aa443cd59c00e97660465334140e5daabea40cd59c09d514e0f65334140ebdf9ae040cd59c0ff1543835e334140cf48298d3dcd59c04d0faf905e334140d56421953dcd59c0a3e6abe463334140',ANCHOR[0],ANCHOR[1])
T,_th=uv_transform(ANG)
def massing(s):
    s.walls(3.6,15.9,-8.7,13.2,0,8.0)
    s.roof_hip(3.6,15.9,-8.7,13.2,8.0,9.05,6.4,over=0.32)  # truncated hip, low
    s.walls(-16.8,3.6,-4.9,7.3,0,7.0)
    s.box(-16.68,3.48,-4.78,7.18,6.78,7.0,mat='roof')
    s.band(-16.8,3.6,-4.9,7.3,6.62,7.0,mat='trim',off=0.05)
    s.walls(-21.4,-16.8,-4.9,10.7,0,5.5)
    s.box(-21.279999999999998,-16.92,-4.78,10.58,5.28,5.5,mat='roof')
    s.band(-21.4,-16.8,-4.9,10.7,5.12,5.5,mat='trim',off=0.05)
    s.walls(-21.4,-18,7,10.7,0,11.2)
    s.box(-21.279999999999998,-18.12,7.12,10.58,10.979999999999999,11.2,mat='roof')
    s.band(-21.4,-18,7,10.7,10.819999999999999,11.2,mat='trim',off=0.05)
def openings(s):
    for t in (0.5,): s.win(((15.9, -8.7), (15.9, 13.2)),t,2.0,0,3.6,'arch')
    for t in (0.43, 0.57): s.win(((15.9, -8.7), (15.9, 13.2)),t,1.15,4.8,7.2,'rect')
    for t in (0.12, 0.3733, 0.6267, 0.88): s.win(((15.9, -8.7), (15.9, 13.2)),t,1.15,1.1,3.4,'rect')
    for t in (0.08, 0.36, 0.64, 0.92): s.win(((-16.8, 7.3), (3.6, 7.3)),t,3.0,0,3.6,'rect')
    for t in (0.25, 0.75): s.win(((-16.8, -4.9), (3.6, -4.9)),t,1.2,1.2,3.6,'arch')
def refinement(s):
    s.box(15.2,16.25,-8.9,-7.7,7.6,8.7,mat='trim')  # corner cap
    s.box(15.2,16.25,12.0,13.4,7.6,8.7,mat='trim')
    s.cone(-2,6.2,0.8,7.4,9.2,mat='accent',seg=10)  # roof siren approximation
    s.steps(((15.9,-8.7),(15.9,13.2)),.5,w=3.4,top=.4,n=3)
    s.band(3.6,15.9,-8.7,13.2,7.55,8.0,mat='trim',off=0.08)
    # stage-5: north overhead garage doors, recessed arched entry, Deco surround, hose tower
    for u in (-13.2,-8.2,-3.2,1.8):  # overhead apparatus doors, north face
        s.box(u-1.55,u+1.55,7.30,7.46,0,3.65,mat='accent')
        for h in (0.7,1.4,2.1,2.8): s.box(u-1.55,u+1.55,7.46,7.54,h,h+0.09,mat='trim')
        s.box(u-1.72,u+1.72,7.30,7.50,3.65,3.95,mat='trim')
    s.win(((15.9,-8.7),(15.9,13.2)),0.5,2.6,0,4.3,'arch')  # recessed arched entry surround
    s.box(15.90,16.06,1.15,3.35,0,3.6,mat='accent')
    for i,w in enumerate((2.2,1.7,1.2)):  # stepped Deco surround
        s.box(15.82,16.10,2.25-w,2.25+w,4.3+i*0.42,4.72+i*0.42,mat='trim')
    for v in (0.9,3.6): s.box(15.90,16.06,v-0.62,v+0.62,4.75,7.25,mat='accent')  # tandem windows
    s.rail(((16.25,0.1),(16.25,4.4)),4.75,5.65,n=7)  # iron railing
    for t in (0.25,0.5,0.75):
        s.win(((-21.4,7),(-21.4,10.7)),t,0.8,6.2,8.2,'rect')  # hose-tower windows
        s.win(((3.6,-8.7),(15.9,-8.7)),t,1.1,1.1,3.4,'rect')
    s.band(3.6,15.9,-8.7,13.2,8.0,8.5,mat='trim',off=0.05)  # parapet over truncated hip
    s.band(-16.8,3.6,-4.9,7.3,7.0,7.45,mat='wall',off=0.03)
    # stage-6: overhead doors/entry/Deco at scale; all masses fenestrated
    for u in (-13.2,-8.2,-3.2,1.8):
        s.box(u-1.85,u+1.85,7.3,7.62,0,3.95,mat='accent')
        for h in (0.8,1.6,2.4,3.2): s.box(u-1.85,u+1.85,7.62,7.76,h,h+0.13,mat='trim')
        s.box(u-2.05,u+2.05,7.3,7.7,3.95,4.35,mat='trim')
    s.win(((15.9,-8.7),(15.9,13.2)),0.5,3.3,0,4.9,'arch')  # recessed arched entry
    s.box(15.9,16.28,0.85,3.65,0,4.0,mat='accent')
    for i,w in enumerate((2.9,2.3,1.7,1.1)):
        s.box(15.8,16.3,2.25-w,2.25+w,4.9+i*0.5,5.4+i*0.5,mat='trim')  # stepped Deco crown
    for v in (0.7,3.8):
        s.box(15.9,16.24,v-0.78,v+0.78,5.0,7.6,mat='accent')
        s.box(16.24,16.38,v-0.08,v+0.08,5.0,7.6,mat='trim')
    s.rail(((16.55,-0.2),(16.55,4.7)),5.0,6.0,n=9)
    for t in (0.2,0.5,0.8):
        s.win(((-21.4,7),(-21.4,10.7)),t,1.05,5.6,9.6,'rect')
        s.win(((-16.8,-4.9),(3.6,-4.9)),t,1.5,1.0,4.2,'arch')
    s.box(-21.7,-17.7,6.7,11.0,11.2,11.65,mat='trim')  # hose-tower cap
    s.cone(-2,6.2,1.05,7.3,9.6,mat='accent',seg=12)  # roof siren, enlarged
    s.band(3.6,15.9,-8.7,13.2,8.0,8.65,mat='trim',off=0.12)
def build():
    s=UVSculptor(PTS,T,_th)
    massing(s); openings(s); refinement(s)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Eave 8.0m/total 11.2m from nomination form, documented dimensions where given, and photo proportion; Overture height not relied on.",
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
