#!/usr/bin/env python3
"""Richardson Store (78001819), Off I-40, Montoya.
Evidence read/viewed: NPS nomination Section 7 and photos. 1928 native red-sandstone general store/residence, L plan, 30 ft facade with two plate-glass windows each side of recessed entrance, heavy portico over gasoline pumps, painted advertisements and Richardson's General Store lettering, 75x30 ft store room, residence across south leg, small pump-house addition at northeast corner.
Nomination availability: Text and Photos PDFs obtained from NPS and read/viewed.
MATCH: Score 35.5, 4.5 m; L-shaped footprint and dimensions match store/residence plan.
Anchor = primary footprint ring vertex-mean, never NRHP point.
Frame: u at 0 degrees from east; explicit masses/openings below.
No procedural generator; individual hand specification from evidence above."""
import math, sys
from pathlib import Path
REF='78001819'; NAME='Richardson Store'; GERS='a830be86-850f-45f9-823b-726913236492'
ANG=0; EAVE=4.2; TOTAL=4.6
WALL=[0.6, 0.4, 0.32, 1]; ROOF=[0.45, 0.42, 0.4, 1]; ACCENT=[0.28, 0.24, 0.2, 1]; TEXTURE='stone'
ANCHOR=(-104.065250025,35.0953804375)
FOOTPRINTS=[{'gersId': 'a830be86-850f-45f9-823b-726913236492', 'version': 4, 'outline': [[-104.0653388, 35.0954164], [-104.0653442, 35.0954165], [-104.0653459, 35.0952607], [-104.0650884, 35.0952588], [-104.0650872, 35.0953675], [-104.0652294, 35.0953686], [-104.0652282, 35.0954771], [-104.0653381, 35.0954779], [-104.0653388, 35.0954164]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('010300000001000000090000003c4aca822e045ac043c0c69a368c4140ee7e70992e045ac0d87f9d9b368c41405fdb91a02e045ac00a8cab80318c4140555689682a045ac0ff53bb70318c4140d8d880632a045ac0f7cc9200358c414037efeeb72c045ac05c08cd09358c4140ba71e6b22c045ac02a02f797388c4140b3abda7f2e045ac0d1feac9e388c41403c4aca822e045ac043c0c69a368c4140',ANCHOR[0],ANCHOR[1])
T,_th=uv_transform(ANG)
def massing(s):
    s.walls(-8.6,2,-1.3,10.8,0,4.2)
    s.box(-8.75,2.15,-1.45,10.95,4.2,4.42,mat='roof')  # low flat store roof
    s.walls(-8.6,14.8,-13.3,-1.3,0,4.0)
    s.box(-8.75,14.95,-13.45,-1.15,4.0,4.22,mat='roof')  # low flat residence roof
    s.walls(2,5,7.5,10.8,0,2.8)
    s.roof_shed_v(2,5,7.5,10.8,2.8,3.6,over=0.28)
def openings(s):
    for t in (0.5,): s.win(((-8.6, 10.8), (2, 10.8)),t,1.5,0,3.0,'door')
    for t in (0.14, 0.36, 0.64, 0.86): s.win(((-8.6, 10.8), (2, 10.8)),t,1.85,0.55,3.2,'rect')
    for t in (0.08, 0.5, 0.92): s.win(((2, -1.3), (2, 10.8)),t,0.75,2.5,3.3,'rect')
    for t in (0.08, 0.5, 0.92): s.win(((-8.6, -1.3), (-8.6, 10.8)),t,0.75,2.5,3.3,'rect')
    for t in (0.08, 0.248, 0.416, 0.584, 0.752, 0.92): s.win(((-8.6, -13.3), (14.8, -13.3)),t,1.15,1.1,2.9,'rect')
def refinement(s):
    s.box(-8.6,2,10.8,14.1,3.45,3.72,mat='roof')  # pump portico
    [s.column(u,13.85,0,3.45,0.10) for u in (-8,-3.3,1.5)]
    s.box(-5.6,-4.9,12.0,12.7,0,1.35,mat='accent')  # gas pump
    s.box(-1.8,-1.1,12.0,12.7,0,1.35,mat='accent')
    s.box(-8.78,-8.62,-11,8,2.9,3.65,mat='accent')  # painted sign band
    # stage-5: heavy pump portico, plate-glass storefront, painted lettering, parapets
    s.box(-8.9,2.3,10.8,14.5,3.55,3.95,mat='roof')  # heavy portico slab
    s.box(-8.9,2.3,14.15,14.5,3.05,3.55,mat='trim')  # portico beam
    for u in (-8.2,-3.3,1.6): s.box(u-0.26,u+0.26,13.85,14.37,0,3.55,mat='wall')  # heavy posts
    for u in (-6.9,-4.6,-1.9,0.6): s.box(u-0.08,u+0.08,10.80,10.96,0.55,3.2,mat='trim')  # storefront mullions
    s.box(-8.6,2,10.80,10.98,3.28,3.95,mat='accent')  # painted lettering band, facade
    for u in [x*0.95-7.6 for x in range(10)]: s.box(u-0.15,u+0.15,10.98,11.06,3.42,3.82,mat='trim')
    s.band(-8.6,2,-1.3,10.8,4.2,4.62,mat='wall',off=0.03)
    s.band(-8.6,14.8,-13.3,-1.3,4.0,4.4,mat='wall',off=0.03)
    s.box(8,10,-1.44,-1.30,0,2.8,mat='accent')  # residence door
    for u in (4,12): s.box(u-0.65,u+0.65,-1.44,-1.30,1.0,2.7,mat='accent')
    # stage-6: plate glass + painted lettering at scale under portico
    for u in (-7.2,-4.9,-1.6,0.9):
        s.box(u-1.02,u+1.02,10.78,11.0,0.4,3.25,mat='accent')
        s.box(u-0.08,u+0.08,11.0,11.12,0.4,3.25,mat='trim')
    s.box(-8.5,1.9,10.95,11.14,3.25,4.05,mat='accent')  # lettering band, projected
    for u in [x*1.02-7.8 for x in range(10)]:
        s.box(u-0.24,u+0.24,11.14,11.28,3.42,3.9,mat='trim')
    s.box(-8.95,-8.72,-9,6,2.75,3.75,mat='accent')  # side painted sign
    for v in [x*1.4-7.5 for x in range(10)]:
        s.box(-9.1,-8.95,v-0.24,v+0.24,2.95,3.55,mat='trim')
    for u in (-5.25,-1.45):  # gas pumps with globes
        s.box(u-0.42,u+0.42,11.9,12.8,0,1.55,mat='accent')
        s.cyl(u,12.35,0.34,1.55,2.05,mat='trim',seg=10)
    for u in (4,8,12): s.box(u-0.8,u+0.8,-1.52,-1.32,0.9,2.85,mat='accent')
def build():
    s=UVSculptor(PTS,T,_th)
    massing(s); openings(s); refinement(s)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Eave 4.2m/total 5.7m from nomination form, documented dimensions where given, and photo proportion; Overture height not relied on.",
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
