#!/usr/bin/env python3
"""Union County Courthouse (87000891), Court St., Clayton.
Evidence read/viewed: NPS nomination Section 7 and photos. 1909 two-story blond/red brick courthouse, sandstone foundation, mansard standing-seam roof, octagonal dome with columns, lozenge lights, circular vents and iron railing, classical pedimented entrances with four columns, arched windows, dentilated parapet/cornice and blond quoins.
Nomination availability: Text and Photos PDFs obtained from NPS and read/viewed.
MATCH: Named Union County Courthouse Historic Site, score 75.3, 8.8 m; footprint fits courthouse block.
Anchor = primary footprint ring vertex-mean, never NRHP point.
Frame: u at -154 degrees from east; explicit masses/openings below.
No procedural generator; individual hand specification from evidence above."""
import math, sys
from pathlib import Path
REF='87000891'; NAME='Union County Courthouse'; GERS='f22d1a01-075d-4283-a378-64d29465025f'
ANG=-154; EAVE=8.6; TOTAL=17.9
WALL=[0.7, 0.52, 0.36, 1]; ROOF=[0.32, 0.4, 0.44, 1]; ACCENT=[0.25, 0.28, 0.3, 1]; TEXTURE='brick'
ANCHOR=(-103.1876737,36.449390699999995)
FOOTPRINTS=[{'gersId': 'f22d1a01-075d-4283-a378-64d29465025f', 'version': 2, 'outline': [[-103.1877809, 36.4493214], [-103.1877177, 36.4493459], [-103.1876876, 36.4492955], [-103.1875728, 36.4493399], [-103.1876029, 36.4493903], [-103.1875393, 36.4494148], [-103.1876234, 36.4495556], [-103.187865, 36.4494622], [-103.1877809, 36.4493214]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000900000010142e9a04cc59c04c32175d833942405798199103cc59c0bc8b9c2a8439424058f7d91203cc59c0b75ed38382394240a067583101cc59c0daa447f883394240a00898af01cc59c0dfd1109f85394240be0dd6a400cc59c0502b966c86394240b8bd930502cc59c0e8ddb3098b39424009c4ebfa05cc59c0e4e434fa8739424010142e9a04cc59c04c32175d83394240',ANCHOR[0],ANCHOR[1])
T,_th=uv_transform(ANG)
def massing(s):
    s.walls(-11,11,-10,10,0,8.6)
    s.roof_hip(-11,11,-10,10,8.6,10.6,3.2,over=0.35)  # steep lower mansard skirt (stage-6)
    s.box(-3.6,3.6,-2.6,2.6,11.68,11.92,mat='roof')  # truncated mansard deck
def openings(s):
    for t in (0.08, 0.248, 0.416, 0.584, 0.752, 0.92): s.win(((-11, -10), (11, -10)),t,1.15,1.0,3.6,'arch')
    for t in (0.08, 0.248, 0.416, 0.584, 0.752, 0.92): s.win(((-11, -10), (11, -10)),t,1.15,4.8,7.8,'arch')
    for t in (0.08, 0.248, 0.416, 0.584, 0.752, 0.92): s.win(((-11, 10), (11, 10)),t,1.15,4.8,7.8,'arch')
    for t in (0.08, 0.29, 0.5, 0.71, 0.92): s.win(((11, -10), (11, 10)),t,1.15,4.8,7.8,'arch')
    for t in (0.08, 0.29, 0.5, 0.71, 0.92): s.win(((-11, -10), (-11, 10)),t,1.15,1.0,3.6,'arch')
    for t in (0.5,): s.win(((-11, -10), (11, -10)),t,1.8,0,3.4,'door')
    for t in (0.5,): s.win(((-11, 10), (11, 10)),t,1.8,0,3.4,'door')
def refinement(s):
    s.cyl(0,0,3.8,11.5,14.6,mat='trim',seg=8)  # octagonal dome drum
    s.cone(0,0,4.25,14.6,17.9,mat='roof',seg=8)
    [s.column(3.45*__import__('math').cos(a),3.45*__import__('math').sin(a),11.7,14.2,0.09) for a in [i*0.785398 for i in range(8)]]
    # (stage-6: twin porticos removed; single centered entrances below)
    s.band(-11,11,-10,10,8.15,8.6,mat='trim',off=0.09)
    # stage-5: octagonal domed cupola with columns, railing, lozenges; pedimented porticos; quoins
    for i in range(8):
        a=i*0.785398; u=4.08*math.cos(a); v=4.08*math.sin(a)
        s.column(u,v,11.7,14.5,0.13,mat='trim')
        s.box(u-0.34,u+0.34,v-0.34,v+0.34,12.65,13.55,mat='accent')  # lozenge-light panels
    s.cyl(0,0,4.18,11.82,12.02,mat='accent',seg=8)  # iron railing ring
    s.cyl(0,0,4.02,14.42,14.66,mat='trim',seg=8)  # cupola cornice
    for u in (-11,11):
        for v in (-10,10):
            for h in [x*1.45 for x in range(6)]: s.box(u-0.45,u+0.45,v-0.45,v+0.45,h,h+0.8,mat='trim')  # blond quoins
    s.band(-11,11,-10,10,0,1.05,mat='trim',off=0.07)  # sandstone foundation
    for u in range(-10,11,2): s.box(u-0.32,u+0.32,-10.22,-10.08,7.72,8.12,mat='trim')  # dentils
    for t in (0.08,0.29,0.5,0.71,0.92):
        s.win(((-11,10),(11,10)),t,1.15,1.0,3.6,'arch')
        s.win(((11,-10),(11,10)),t,1.15,1.0,3.6,'arch')
    # stage-6: two-tier mansard ribs; single pedimented entrances (twin porticos removed)
    s.roof_hip(-7.6,7.6,-6.6,6.6,10.35,11.95,4.2,over=0.3)  # shallow upper mansard deck
    s.band(-11,11,-10,10,8.55,9.05,mat='trim',off=0.18)  # dentilated cornice, projected
    for u in range(-10,11,2):  # standing-seam ribs, front/rear mansard skirts
        s.box(u-0.09,u+0.09,-10.15,-9.55,8.7,10.35,mat='trim')
        s.box(u-0.09,u+0.09,9.55,10.15,8.7,10.35,mat='trim')
    for sgn in (-1,1):  # single centered portico per principal face
        v0,v1=(sgn*10,sgn*12.6) if sgn>0 else (sgn*12.6,sgn*10)
        s.box(-3.4,3.4,v0,v1,4.35,4.85,mat='trim')
        for w,h in ((3.4,5.45),(2.4,6.0),(1.3,6.55)):
            s.box(-w,w,v0,v1,h-0.6,h,mat='trim')  # pediment steps
        for u in (-2.9,-1.0,1.0,2.9): s.column(u,sgn*12.15,0,4.35,0.24,mat='trim')
        s.box(-1.35,1.35,sgn*10,sgn*10.3,0,3.7,mat='accent')
        s.steps(((-3.4,sgn*12.6),(3.4,sgn*12.6)),0.5,w=4.6,top=0.4,n=3)
def build():
    s=UVSculptor(PTS,T,_th)
    massing(s); openings(s); refinement(s)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Eave 8.6m/total 17.4m from nomination form, documented dimensions where given, and photo proportion; Overture height not relied on.",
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
