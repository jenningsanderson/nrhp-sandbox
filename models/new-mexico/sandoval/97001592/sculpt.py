#!/usr/bin/env python3
"""Santo Domingo Indian Trading Post (97001592), Rt. 66 crossing of AT&SF RR tracks at Domingo, Domingo.
Evidence read/viewed: NPS nomination Section 7 and photos. 1922 two-story northern trading-post building, stucco over adobe, corrugated-metal roof hipped at rear/pitched at front with broad gable and mixtilinear Mission Revival parapet, sign across facade, second-floor 1/1 windows, louvered gable ventilators, symmetrical first facade, large commercial windows recessed to center door, one-story shed portal on stucco posts, adjoining one-story warehouse/residence to south.
Nomination availability: Text and Photos PDFs obtained from NPS and read/viewed.
MATCH: Exact name, score 59.0, 6.0 m; single footprint contains three adjoining buildings, modelled as northern two-story block plus southern one-story range.
Anchor = primary footprint ring vertex-mean, never NRHP point.
Frame: u at -93 degrees from east; explicit masses/openings below.
No procedural generator; individual hand specification from evidence above."""
import math, sys
from pathlib import Path
REF='97001592'; NAME='Santo Domingo Indian Trading Post'; GERS='80672bc9-2812-4137-b1e5-b8aa992f8902'
ANG=-93; EAVE=7.4; TOTAL=9.4
WALL=[0.82, 0.74, 0.62, 1]; ROOF=[0.55, 0.52, 0.48, 1]; ACCENT=[0.35, 0.22, 0.16, 1]; TEXTURE='stucco'
ANCHOR=(-106.320939025,35.511504725)
FOOTPRINTS=[{'gersId': '80672bc9-2812-4137-b1e5-b8aa992f8902', 'version': 3, 'outline': [[-106.3210117, 35.5116205], [-106.321027, 35.5113962], [-106.3208663, 35.511389], [-106.3208511, 35.5116132], [-106.3210117, 35.5116205]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('010300000001000000050000008948a8748b945ac049bbd1c77cc141408388d4b48b945ac03b26416e75c14140de38ce1289945ac05f44db3175c14140ae580dd388945ac0d819958a7cc141408948a8748b945ac049bbd1c77cc14140',ANCHOR[0],ANCHOR[1])
T,_th=uv_transform(ANG)
def massing(s):
    s.walls(-12.4,-2,-7.3,7.3,0,7.4)
    s.roof_gable(-12.4,-2,-7.3,7.3,7.4,9.3,axis='v',over=0.32)  # broad front gable, hipped rear read
    s.walls(-2,12.4,-7.3,7.3,0,3.8)
    s.box(-1.88,12.280000000000001,-7.18,7.18,3.5799999999999996,3.8,mat='roof')
    s.band(-2,12.4,-7.3,7.3,3.42,3.8,mat='trim',off=0.05)
def openings(s):
    for t in (0.5,): s.win(((-12.4, 7.3), (-2, 7.3)),t,1.8,0,3.1,'door')
    for t in (0.12, 0.3733, 0.6267, 0.88): s.win(((-12.4, 7.3), (-2, 7.3)),t,1.8,0.65,3.2,'rect')
    for t in (0.14, 0.38, 0.62, 0.86): s.win(((-12.4, 7.3), (-2, 7.3)),t,1.05,4.7,6.8,'rect')
    for t in (0.08, 0.29, 0.5, 0.71, 0.92): s.win(((-2, 7.3), (12.4, 7.3)),t,1.2,0.8,2.8,'rect')
    for t in (0.14, 0.38, 0.62, 0.86): s.win(((-12.4, -7.3), (-2, -7.3)),t,1.05,4.7,6.8,'rect')
    for t in (0.14, 0.38, 0.62, 0.86): s.win(((-2, -7.3), (12.4, -7.3)),t,1.1,0.8,2.8,'rect')
def refinement(s):
    s.box(-12.4,-2,7.3,9.25,3.25,3.48,mat='roof')  # shed portal
    [s.column(u,9.0,0,3.25,0.14) for u in (-11.8,-9,-6.2,-3.4,-2.4)]
    s.box(-10.5,-3.9,7.32,7.48,7.35,8.55,mat='wall')  # Mission parapet/gable mass
    s.box(-11.5,-2.9,7.50,7.60,6.85,7.35,mat='accent')  # sign band
    # stage-5: Mission parapet steps, facade sign with letter bars, louvered gable ventilators
    for u0,u1,h in ((-12.4,-10,8.15),(-10,-8.6,8.85),(-8.6,-5.8,9.35),(-5.8,-4.4,8.85),(-4.4,-2,8.15)):
        s.box(u0,u1,7.30,7.62,7.4,h,mat='wall')
    s.box(-11.8,-2.6,7.46,7.62,6.15,6.95,mat='accent')  # sign across facade
    for u in [x*0.95-11 for x in range(10)]: s.box(u-0.15,u+0.15,7.62,7.72,6.32,6.78,mat='trim')
    for u in (-9.6,-4.8):  # louvered ventilators
        s.box(u-0.55,u+0.55,7.34,7.50,7.75,8.75,mat='accent')
        for h in (7.95,8.2,8.45): s.box(u-0.55,u+0.55,7.50,7.58,h,h+0.08,mat='trim')
    for u in (-11.8,-9,-6.2,-3.4): s.column(u,9.0,0,3.25,0.24,mat='wall')  # stucco portal posts
    s.box(3,6,7.30,7.46,0,2.9,mat='accent')  # warehouse door
    # stage-6: Mission parapet/sign at scale; warehouse subdivision legible
    for u0,u1,h in ((-12.4,-10,8.6),(-10,-8.6,9.35),(-8.6,-5.8,9.9),(-5.8,-4.4,9.35),(-4.4,-2,8.6)):
        s.box(u0,u1,7.25,7.85,7.35,h,mat='wall'); s.box(u0,u1,7.25,7.92,h-0.3,h,mat='trim')
    s.box(-12.1,-2.3,7.42,7.82,5.95,7.15,mat='accent')  # facade sign, enlarged
    for u in [x*1.08-11.2 for x in range(9)]:
        s.box(u-0.28,u+0.28,7.82,8.02,6.18,6.95,mat='trim')
    for u in (-9.6,-4.8):
        s.box(u-0.75,u+0.75,7.3,7.68,7.7,8.95,mat='accent')
        for h in (7.95,8.3,8.65): s.box(u-0.75,u+0.75,7.68,7.82,h,h+0.12,mat='trim')
    s.box(-12.4,-2,7.3,9.55,3.2,3.55,mat='roof')  # shed portal, projected
    s.box(-12.4,-2,9.15,9.55,2.75,3.25,mat='accent')  # portal beam
    for u in (-11.8,-9,-6.2,-3.4): s.column(u,9.25,0,3.2,0.32,mat='wall')
    s.band(-2,12.4,-7.3,7.3,3.8,4.35,mat='trim',off=0.08)  # warehouse parapet break
    s.box(2.6,6.4,7.3,7.62,0,3.1,mat='accent')
    for u in (8.2,10.8): s.box(u-0.85,u+0.85,7.3,7.6,0.8,2.9,mat='accent')
    for u in (-10.9,-8.1,-5.3):  # commercial windows, bold
        s.box(u-1.05,u+1.05,7.3,7.58,0.5,3.15,mat='accent')
def build():
    s=UVSculptor(PTS,T,_th)
    massing(s); openings(s); refinement(s)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Eave 7.4m/total 9.4m from nomination form, documented dimensions where given, and photo proportion; Overture height not relied on.",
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
