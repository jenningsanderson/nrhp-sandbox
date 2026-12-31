#!/usr/bin/env python3
"""1908 Clovis City Hall and Fire Station (87001110), 308 Pile St., Clovis.
Evidence read/viewed: NPS nomination Section 7 and photos. 1908 two-story rectangular flat-roof Brick Commercial city hall/fire station, east main facade, red brick with blonde-brick parapet cap and segmental-arch openings, four second-floor bays divided by five pilasters, corbelling, asymmetrical ground-floor doors/windows and former vehicle doors.
Nomination availability: Text and Photos PDFs obtained from NPS and read/viewed.
MATCH: Point-in-footprint, score 90; narrow rectangle fits mid-block building.
Anchor = primary footprint ring vertex-mean, never NRHP point.
Frame: u at 0 degrees from east; explicit masses/openings below.
No procedural generator; individual hand specification from evidence above."""
import math, sys
from pathlib import Path
REF='87001110'; NAME='1908 Clovis City Hall and Fire Station'; GERS='4562d73a-f29e-4ce6-b31f-f87f62099eeb'
ANG=0; EAVE=7.6; TOTAL=8.2
WALL=[0.58, 0.32, 0.26, 1]; ROOF=[0.4, 0.38, 0.36, 1]; ACCENT=[0.3, 0.24, 0.2, 1]; TEXTURE='brick'
ANCHOR=(-103.20102717500001,34.401008974999996)
FOOTPRINTS=[{'gersId': '4562d73a-f29e-4ce6-b31f-f87f62099eeb', 'version': 1, 'outline': [[-103.2009833, 34.4010803], [-103.2010733, 34.4010789], [-103.201071, 34.4009376], [-103.2009811, 34.4009391], [-103.2009833, 34.4010803]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000005000000b3220fe9dccc59c0f1c869995633414053e68b62decc59c0ce4eab8d56334140234be658decc59c04dde5bec513341404ee7d4dfdccc59c00618f1f851334140b3220fe9dccc59c0f1c8699956334140',ANCHOR[0],ANCHOR[1])
T,_th=uv_transform(ANG)
def massing(s):
    s.walls(-4.1,4.1,-7.8,7.8,0,7.6)
    s.box(-3.9799999999999995,3.9799999999999995,-7.68,7.68,7.38,7.6,mat='roof')
    s.band(-4.1,4.1,-7.8,7.8,7.22,7.6,mat='trim',off=0.05)
def openings(s):
    for t in (0.14, 0.38, 0.62, 0.86): s.win(((4.1, -7.8), (4.1, 7.8)),t,1.3,4.45,6.95,'arch')
    for t in (0.2, 0.5, 0.8): s.win(((4.1, -7.8), (4.1, 7.8)),t,1.9,0.5,3.2,'rect')
    for t in (0.5,): s.win(((4.1, -7.8), (4.1, 7.8)),t,1.3,0,3.0,'door')
    for t in (0.08, 0.36, 0.64, 0.92): s.win(((-4.1, -7.8), (-4.1, 7.8)),t,1.05,4.6,6.8,'rect')
def refinement(s):
    [s.box(3.90,4.42,v-.34,v+.34,0,7.95,mat='trim') for v in (-7.4,-3.7,0,3.7,7.4)]  # pilasters
    s.band(-4.1,4.1,-7.8,7.8,7.25,7.75,mat='trim',off=0.11)  # blonde parapet cap
    # stage-5: corbelling, segmental-arch ground openings, former vehicle doors, side windows
    for i,off in enumerate((0.16,0.26,0.36)):
        s.band(-4.1,4.1,-7.8,7.8,6.72+i*0.2,6.92+i*0.2,mat='trim',off=off)  # corbelled courses
    for v in (-5.55,5.55):  # former vehicle doors with arch heads
        s.box(4.10,4.26,v-1.45,v+1.45,0,3.45,mat='accent')
        s.box(4.10,4.30,v-1.6,v+1.6,3.45,3.85,mat='trim')
        for h in (0.8,1.6,2.4): s.box(4.26,4.34,v-1.45,v+1.45,h,h+0.09,mat='trim')
    s.box(4.10,4.28,-1.5,1.5,6.95,7.55,mat='trim')  # date/name panel
    for t in (0.14,0.38,0.62,0.86):
        s.win(((-4.1,-7.8),(-4.1,7.8)),t,1.1,0.6,3.2,'arch')
        s.win(((-4.1,7.8),(4.1,7.8)),t,1.0,4.6,6.8,'rect')
        s.win(((-4.1,-7.8),(4.1,-7.8)),t,1.0,4.6,6.8,'rect')
    for i in range(2): s.box(-4.1,4.1,-7.8+i*7.8,0.0+i*7.8,7.6,7.76,mat='roof')
    # stage-6: regular four-bay arched facade; sides fenestrated
    for v in (-5.55,-1.85,1.85,5.55):
        s.win(((4.1,-7.8),(4.1,7.8)),(v+7.8)/15.6,1.85,4.35,7.05,'arch')
        s.box(4.1,4.48,v-1.12,v+1.12,6.7,7.12,mat='trim')  # segmental arch head
        s.box(4.42,4.56,v-0.07,v+0.07,4.35,7.05,mat='trim')
        s.box(4.42,4.56,v-0.85,v+0.85,5.62,5.76,mat='trim')
    for v in (-7.4,-3.7,0,3.7,7.4): s.box(3.85,4.62,v-0.52,v+0.52,0,8.05,mat='trim')
    for v in (-5.55,5.55):
        s.box(4.1,4.44,v-1.65,v+1.65,0,3.6,mat='accent')
        s.box(4.1,4.52,v-1.85,v+1.85,3.6,4.05,mat='trim')
    s.box(4.1,4.42,-1.05,1.05,0,3.5,mat='accent'); s.box(4.1,4.5,-1.25,1.25,3.5,3.9,mat='trim')
    for t in (0.18,0.5,0.82):
        s.win(((-4.1,-7.8),(-4.1,7.8)),t,1.5,4.35,7.0,'arch')
        s.win(((-4.1,-7.8),(-4.1,7.8)),t,1.5,0.5,3.4,'arch')
    for v in (-7.8,7.8):
        for t in (0.25,0.75):
            s.win(((-4.1,v),(4.1,v)),t,1.4,4.35,7.0,'arch')
            s.win(((-4.1,v),(4.1,v)),t,1.4,0.5,3.4,'arch')
def build():
    s=UVSculptor(PTS,T,_th)
    massing(s); openings(s); refinement(s)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Eave 7.6m/total 8.2m from nomination form, documented dimensions where given, and photo proportion; Overture height not relied on.",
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
