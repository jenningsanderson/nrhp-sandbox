#!/usr/bin/env python3
"""Acoma Curio Shop (09000817), 1090 NM 124, San Fidel.
Evidence read/viewed: NPS nomination Section 7 and photos. c.1916 one-story adobe curio shop, white stucco, stepped false front hiding corrugated-metal gable roof, shed porch on square posts, two large north windows and double-door entry with transom, rear storage room.
Nomination availability: Text and Photos PDFs obtained from NPS and read/viewed.
MATCH: Provisional reassignment: candidate 1 is the northern building nearest NM 124, its centroid sits at the NRHP point and its irregular plan can include porch/rear room; rejected candidate 0, the clean rectangle farther south from the highway, despite its higher score.
Anchor = primary footprint ring vertex-mean, never NRHP point.
Frame: u at -8 degrees from east; explicit masses/openings below.
No procedural generator; individual hand specification from evidence above."""
import math, sys
from pathlib import Path
REF='09000817'; NAME='Acoma Curio Shop'; GERS='e1b0d008-3e32-4bf7-bf01-cf12713a1910'
ANG=-8; EAVE=3.4; TOTAL=5.9
WALL=[0.9, 0.87, 0.8, 1]; ROOF=[0.52, 0.54, 0.55, 1]; ACCENT=[0.1, 0.25, 0.45, 1]; TEXTURE='stucco'
ANCHOR=(-107.59771968333332,35.0840503)
FOOTPRINTS=[{'gersId': 'e1b0d008-3e32-4bf7-bf01-cf12713a1910', 'version': 4, 'outline': [[-107.5977511, 35.0840514], [-107.5977583, 35.0840105], [-107.5976365, 35.0839962], [-107.5976207, 35.0840856], [-107.5977715, 35.0841033], [-107.59778, 35.0840548], [-107.5977511, 35.0840514]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('010300000001000000070000007969d48d41e65ac06d173f32c28a4140675a07ac41e65ac0a30227dbc08a4140569929ad3fe65ac080fe3163c08a4140687ae46a3fe65ac043082351c38a4140c6be64e341e65ac02b7e9de5c38a4140fc8c0b0742e65ac03189c44ec28a41407969d48d41e65ac06d173f32c28a4140',ANCHOR[0],ANCHOR[1])
T,_th=uv_transform(ANG)
def massing(s):
    s.walls(-6.8,6.2,-4.6,4.6,0,3.4)
    s.roof_gable(-6.8,6.2,-4.6,4.6,3.4,4.55,axis='u',over=0.32)
def openings(s):
    for t in (0.25,): s.win(((-6.8, 4.78), (6.2, 4.78)),t,1.7,0,2.7,'door')
    for t in (0.68, 0.32): s.win(((-6.8, 4.78), (6.2, 4.78)),t,1.7,0.8,2.8,'rect')
    for t in (0.08, 0.92): s.win(((6.2, -4.6), (6.2, 4.6)),t,1.0,1.1,2.6,'rect')
    for t in (0.08, 0.92): s.win(((-6.8, -4.6), (-6.8, 4.6)),t,1.0,1.1,2.6,'rect')
def refinement(s):
    s.box(-6.8,6.2,4.35,4.78,0,4.55,mat='wall')  # stepped false front
    s.box(-2.2,2.2,4.35,4.82,4.55,5.05,mat='wall')
    s.box(-6.5,6.0,4.78,6.25,2.95,3.15,mat='roof')  # shed porch
    [s.column(u,6.05,0,2.95,0.09) for u in (-6,-3,0,3,5.7)]
    s.box(-5.5,5.5,4.80,4.90,3.70,4.35,mat='accent')  # sign band
    # stage-5: stepped false-front shoulders, painted lettering as raised bars, rear storage
    s.box(-6.8,-4.6,4.35,4.80,4.55,4.85,mat='wall'); s.box(4.0,6.2,4.35,4.80,4.55,4.85,mat='wall')
    for u in [x*0.9 for x in range(-5,6)]: s.box(u-0.16,u+0.16,4.90,4.98,3.82,4.23,mat='trim')
    s.box(6.20,6.34,-3.2,3.2,2.15,3.15,mat='accent')  # east-wall painted lettering panel
    for v in [x*0.8 for x in range(-3,4)]: s.box(6.34,6.42,v-0.14,v+0.14,2.32,2.98,mat='trim')
    s.walls(-4,2,-6.4,-4.6,0,2.8); s.box(-4.1,2.1,-6.5,-4.5,2.8,2.95,mat='roof')  # rear storage room
    for t in (0.5,): s.win(((6.2,-4.6),(6.2,4.6)),t,1.0,1.1,2.6,'rect')
    for t in (0.5,): s.win(((-6.8,-4.6),(-6.8,4.6)),t,1.0,1.1,2.6,'rect')
    # stage-6: identity unresolved (flagged, not forced); sign subdued, false front dominant
    s.box(-5.7,5.7,4.88,5.04,3.6,4.45,mat='trim')  # pale painted panel over blue band
    for u in [x*0.95 for x in range(-5,6)]:
        s.box(u-0.2,u+0.2,5.04,5.14,3.82,4.24,mat='accent')  # painted lettering
    s.box(-6.9,6.3,4.3,4.92,4.5,4.95,mat='wall'); s.box(-2.6,2.6,4.3,4.95,4.95,5.35,mat='wall')
    for u in (-6,-3,0,3,5.7): s.column(u,6.05,0,2.95,0.16,mat='wall')  # square porch posts
    s.box(-6.6,6.1,4.75,6.4,2.9,3.22,mat='roof')  # shed porch, projected
    for u in (-3.4,2.6):  # two large front windows, bold frames
        s.box(u-1.0,u+1.0,4.78,4.96,0.7,2.9,mat='accent')
        s.box(u-0.08,u+0.08,4.96,5.05,0.7,2.9,mat='trim')
    s.box(-5.6,-3.9,4.78,4.98,0,2.85,mat='accent'); s.box(-5.6,-3.9,4.98,5.06,2.45,2.85,mat='trim')
def build():
    s=UVSculptor(PTS,T,_th)
    massing(s); openings(s); refinement(s)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Eave 3.4m/total 5.9m from nomination form, documented dimensions where given, and photo proportion; Overture height not relied on.",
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
