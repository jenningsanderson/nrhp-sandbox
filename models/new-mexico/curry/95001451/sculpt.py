#!/usr/bin/env python3
"""Santa Fe Passenger Depot--Clovis (95001451), 221 W. First St., Clovis.
Evidence read/viewed: NPS nomination Section 7 and photos. 1907 two-story Spanish Mission Santa Fe passenger depot, taupe stucco over concrete, dark-brown trim, red tile roofs with wide overhangs on arched supports, double arched windows at ends, tall trackside windows/doors, trapezoidal bay, second-story living quarters with symmetrical windows, CLOVIS letters on end walls.
Nomination availability: Text and Photos PDFs obtained from NPS and read/viewed.
MATCH: Point-in-footprint, score 90; long footprint fits depot and platform roof extent.
Anchor = primary footprint ring vertex-mean, never NRHP point.
Frame: u at -4 degrees from east; explicit masses/openings below.
No procedural generator; individual hand specification from evidence above."""
import math, sys
from pathlib import Path
REF='95001451'; NAME='Santa Fe Passenger Depot--Clovis'; GERS='27d97099-e046-4989-b792-22179d108214'
ANG=-4; EAVE=4.6; TOTAL=9.4
WALL=[0.74, 0.64, 0.52, 1]; ROOF=[0.56, 0.3, 0.22, 1]; ACCENT=[0.28, 0.2, 0.16, 1]; TEXTURE='stucco'
ANCHOR=(-103.207657575,34.397821199999996)
FOOTPRINTS=[{'gersId': '27d97099-e046-4989-b792-22179d108214', 'version': 1, 'outline': [[-103.2078982, 34.3977796], [-103.2074266, 34.3977514], [-103.207417, 34.3978628], [-103.2078885, 34.397891], [-103.2078982, 34.3977796]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('010300000001000000050000006d7940344ecd59c00b822271ea32414083d4377a46cd59c017789384e93241409be8f35146cd59c0c225112bed324140ba2d910b4ecd59c0b62fa017ee3241406d7940344ecd59c00b822271ea324140',ANCHOR[0],ANCHOR[1])
T,_th=uv_transform(ANG)
def massing(s):
    s.walls(-21.7,21.7,-6.2,6.2,0,4.6)
    s.roof_hip(-21.7,21.7,-6.2,6.2,4.6,6.2,5.21,over=0.32)
    s.walls(-15,15,-4.5,4.5,4.6,7.8)
    s.roof_hip(-15,15,-4.5,4.5,7.8,9.4,3.78,over=0.32)
def openings(s):
    for t in (0.08, 0.92): s.win(((-21.7, 6.2), (21.7, 6.2)),t,2.4,1.0,3.9,'arch')
    for t in (0.08, 0.22, 0.36, 0.5, 0.64, 0.78, 0.92): s.win(((-15, 6.2), (15, 6.2)),t,1.25,1.0,3.7,'rect')
    for t in (0.08, 0.2, 0.32, 0.44, 0.56, 0.68, 0.8, 0.92): s.win(((-21.7, -6.2), (21.7, -6.2)),t,1.25,1.0,3.7,'rect')
    for t in (0.08, 0.2, 0.32, 0.44, 0.56, 0.68, 0.8, 0.92): s.win(((-15, 4.5), (15, 4.5)),t,1.05,5.3,7.3,'rect')
    for t in (0.08, 0.2, 0.32, 0.44, 0.56, 0.68, 0.8, 0.92): s.win(((-15, -4.5), (15, -4.5)),t,1.05,5.3,7.3,'rect')
    for t in (0.5,): s.win(((-21.7, 6.2), (21.7, 6.2)),t,1.6,0,3.4,'door')
def refinement(s):
    s.brackets(((-20,6.35),(20,6.35)),4.25,n=14)  # arched-support rhythm
    s.brackets(((-20,-6.35),(20,-6.35)),4.25,n=14)
    s.box(-2.2,2.2,6.2,7.5,0,7.6,mat='wall')  # trapezoidal bay approximation
    s.box(21.72,21.86,-3.2,3.2,2.6,3.25,mat='accent')  # CLOVIS sign band
    s.box(-21.86,-21.72,-3.2,3.2,2.6,3.25,mat='accent')
    s.chimney(-19,0,6.0,8.2,0.8)
    # stage-5: arched end windows, breezeway supports, trapezoidal bay, CLOVIS letter bars
    for u in (-21.7,21.7):
        for t in (0.3,0.7): s.win(((u,-6.2),(u,6.2)),t,2.0,0.9,4.0,'arch')
        for v in [x*0.95-2.4 for x in range(6)]:
            s.box(u-0.10 if u<0 else u+0.14,u+0.10 if u>0 else u-0.14,v-0.16,v+0.16,2.72,3.14,mat='trim')
    for u in range(-20,21,4):  # arched breezeway supports under wide eaves, both faces
        s.column(u,6.85,0,4.45,0.13,mat='accent'); s.column(u,-6.85,0,4.45,0.13,mat='accent')
        s.box(u-0.55,u+0.55,6.55,7.05,3.95,4.5,mat='trim')
        s.box(u-0.55,u+0.55,-7.05,-6.55,3.95,4.5,mat='trim')
    s.prism([(-2.6,6.2),(2.6,6.2),(1.7,7.9),(-1.7,7.9)],0,7.6,mat='wall',cap='roof')  # trapezoidal bay
    for t in (0.32,0.5,0.68): s.win(((-1.7,7.9),(1.7,7.9)),t,0.85,1.0,3.7,'rect')
    for t in (0.32,0.68): s.win(((-1.7,7.9),(1.7,7.9)),t,0.85,5.3,7.3,'rect')
    s.box(-15.3,15.3,-0.35,0.35,9.28,9.52,mat='accent')  # ridge cap
    for u in range(-14,15,4): s.box(u-0.5,u+0.5,4.50,4.66,5.2,7.4,mat='trim')  # quarters shutters/piers
    # stage-6: CLOVIS lettering + arched ends at scale; roof caps/eaves clean
    for u,sg in ((-21.7,-1),(21.7,1)):
        s.box(u+sg*0.02,u+sg*0.34,-4.3,4.3,2.45,3.75,mat='accent')  # CLOVIS band
        for v in [x*1.28-3.2 for x in range(6)]:
            s.box(u+sg*0.34,u+sg*0.56,v-0.32,v+0.32,2.68,3.55,mat='trim')
        for t in (0.3,0.7):
            s.win(((u,-6.2),(u,6.2)),t,2.5,0.75,4.25,'arch')
    s.box(-22.1,22.1,6.15,6.62,4.35,4.85,mat='trim'); s.box(-22.1,22.1,-6.62,-6.15,4.35,4.85,mat='trim')
    s.box(-15.6,15.6,4.45,4.92,7.55,8.05,mat='trim'); s.box(-15.6,15.6,-4.92,-4.45,7.55,8.05,mat='trim')
    s.box(-15.8,15.8,-0.45,0.45,9.3,9.68,mat='accent')  # ridge cap
    for u in range(-20,21,4):
        s.column(u,6.95,0,4.45,0.2,mat='accent'); s.column(u,-6.95,0,4.45,0.2,mat='accent')
        s.box(u-0.75,u+0.75,6.5,7.25,3.85,4.55,mat='trim')
        s.box(u-0.75,u+0.75,-7.25,-6.5,3.85,4.55,mat='trim')
    for u in range(-14,15,4):
        s.box(u-0.62,u+0.62,4.5,4.78,5.15,7.45,mat='trim')
        s.box(u-0.62,u+0.62,-4.78,-4.5,5.15,7.45,mat='trim')
def build():
    s=UVSculptor(PTS,T,_th)
    massing(s); openings(s); refinement(s)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Eave 4.6m/total 9.4m from nomination form, documented dimensions where given, and photo proportion; Overture height not relied on.",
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
