#!/usr/bin/env python3
"""Clayton Public Library (02001550), 116 Walnut St., Clayton.
Evidence read/viewed: NPS nomination Section 7 and photos. 1938-39 WPA Pueblo Revival library, two stories over raised basement, 69x32 ft, flat roof/parapet, light-brown stucco, blue wood, principal facade on NW short end, lower projecting entry section with recessed double doors, three windows above, vigas over entry lintel, 12/12 windows.
Nomination availability: Text and Photos PDFs obtained from NPS and read/viewed.
MATCH: Exact name, score 61.9, 3.1 m; nomination dimensions match 21.1x9.5 m footprint.
Anchor = primary footprint ring vertex-mean, never NRHP point.
Frame: u at 116 degrees from east; explicit masses/openings below.
No procedural generator; individual hand specification from evidence above."""
import math, sys
from pathlib import Path
REF='02001550'; NAME='Clayton Public Library'; GERS='e08d235b-befc-4a29-beb4-b1d4e12f7725'
ANG=116; EAVE=7.6; TOTAL=8.4
WALL=[0.78, 0.68, 0.54, 1]; ROOF=[0.4, 0.38, 0.35, 1]; ACCENT=[0.12, 0.3, 0.55, 1]; TEXTURE='stucco'
ANCHOR=(-103.18296405000001,36.45092975)
FOOTPRINTS=[{'gersId': 'e08d235b-befc-4a29-beb4-b1d4e12f7725', 'version': 2, 'outline': [[-103.1829603, 36.4508255], [-103.1828646, 36.4508628], [-103.1829678, 36.451034], [-103.1830635, 36.4509967], [-103.1829603, 36.4508255]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000005000000d93d1e9fb5cb59c0f75965a6b43942402726b90db4cb59c0d37d4adfb5394240264e93beb5cb59c029b16b7bbb394240d865f84fb7cb59c04d8d8642ba394240d93d1e9fb5cb59c0f75965a6b4394240',ANCHOR[0],ANCHOR[1])
T,_th=uv_transform(ANG)
def massing(s):
    s.walls(-10.6,10.6,-4.8,4.8,0,7.6)
    s.box(-10.48,10.48,-4.68,4.68,7.38,7.6,mat='roof')
    s.band(-10.6,10.6,-4.8,4.8,7.22,7.6,mat='trim',off=0.05)
    s.walls(10.6,12.1,-3,3,0,5.2)
    s.box(10.719999999999999,11.98,-2.88,2.88,4.98,5.2,mat='roof')
    s.band(10.6,12.1,-3,3,4.82,5.2,mat='trim',off=0.05)
def openings(s):
    for t in (0.5,): s.win(((12.1, -3), (12.1, 3)),t,1.8,0.25,3.0,'door')
    for t in (0.08, 0.5, 0.92): s.win(((10.6, -4.8), (10.6, 4.8)),t,1.15,5.0,7.0,'rect')
    for t in (0.08, 0.22, 0.36, 0.5, 0.64, 0.78, 0.92): s.win(((-10.6, 4.8), (10.6, 4.8)),t,1.1,1.2,3.4,'rect')
    for t in (0.08, 0.22, 0.36, 0.5, 0.64, 0.78, 0.92): s.win(((-10.6, 4.8), (10.6, 4.8)),t,1.1,4.8,7.0,'rect')
    for t in (0.08, 0.22, 0.36, 0.5, 0.64, 0.78, 0.92): s.win(((-10.6, -4.8), (10.6, -4.8)),t,1.1,1.2,3.4,'rect')
    for t in (0.08, 0.22, 0.36, 0.5, 0.64, 0.78, 0.92): s.win(((-10.6, -4.8), (10.6, -4.8)),t,1.1,4.8,7.0,'rect')
def refinement(s):
    s.brackets(((10.8,-3),(10.8,3)),3.35,n=6)  # vigas over entry
    s.chimney(-9.5,-3.5,7.4,9.0,0.75)
    s.band(-10.6,10.6,-4.8,4.8,7.25,7.65,mat='trim',off=0.08)
    # stage-5: principal short-end facade legible: vigas, recessed doors, three upper windows
    for v in (-2.5,-1.5,-0.5,0.5,1.5,2.5): s.box(11.9,12.62,v-0.13,v+0.13,3.28,3.54,mat='accent')  # viga ends
    s.box(12.10,12.24,-1.35,1.35,0.2,3.15,mat='accent')  # recessed double doors
    s.box(12.24,12.32,-0.07,0.07,0.2,3.15,mat='trim')
    s.steps(((12.1,-3),(12.1,3)),0.5,w=3.4,top=0.3,n=2)
    for v in (-3.2,0,3.2):  # three upper windows with blue lintels on principal facade
        s.box(10.60,10.76,v-0.68,v+0.68,4.95,7.05,mat='accent')
        s.box(10.60,10.84,v-0.85,v+0.85,7.05,7.32,mat='trim')
    s.box(10.6,12.1,-3.25,-2.95,5.2,5.75,mat='wall'); s.box(10.6,12.1,2.95,3.25,5.2,5.75,mat='wall')
    for t in (0.14,0.38,0.62,0.86): s.win(((-10.6,-4.8),(10.6,-4.8)),t,1.0,0.25,1.0,'rect')  # basement
    for i in range(4):  # segmented flat cap + parapet
        u0=-10.6+i*5.3; s.box(u0,u0+5.2,-4.8,4.8,7.6,7.74,mat='roof')
    s.band(-10.6,10.6,-4.8,4.8,7.6,8.05,mat='wall',off=0.04)
    # stage-6: entry hierarchy + vigas at scale; sash grids over solid blue panels
    s.box(12.05,12.62,-2.75,2.75,3.62,4.12,mat='accent')  # deep blue entry lintel beam
    for v in (-2.5,-1.5,-0.5,0.5,1.5,2.5):
        s.box(11.8,13.05,v-0.19,v+0.19,3.18,3.62,mat='accent')  # large viga ends
    for v in (-2.15,2.15): s.box(12.05,12.5,v-0.45,v+0.45,0,3.62,mat='wall')  # entry piers
    s.box(12.24,12.4,-1.55,-0.12,0.15,3.05,mat='accent'); s.box(12.24,12.4,0.12,1.55,0.15,3.05,mat='accent')
    s.box(12.24,12.42,-1.55,1.55,3.05,3.5,mat='trim')  # transom
    s.steps(((12.1,-3),(12.1,3)),0.5,w=4.6,top=0.32,n=2)
    for v in (-3.2,0,3.2):  # 12/12 grids on principal upper windows
        for dv in (-0.34,0,0.34): s.box(10.76,10.9,v+dv-0.045,v+dv+0.045,4.95,7.05,mat='trim')
        for h in (5.5,6.0,6.5): s.box(10.76,10.9,v-0.68,v+0.68,h,h+0.09,mat='trim')
    for u in range(-9,10,3):  # viga ends under both long parapets
        s.box(u-0.17,u+0.17,4.8,5.45,7.0,7.38,mat='accent')
        s.box(u-0.17,u+0.17,-5.45,-4.8,7.0,7.38,mat='accent')
def build():
    s=UVSculptor(PTS,T,_th)
    massing(s); openings(s); refinement(s)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Eave 7.6m/total 8.4m from nomination form, documented dimensions where given, and photo proportion; Overture height not relied on.",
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
