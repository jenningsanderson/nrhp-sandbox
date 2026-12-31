#!/usr/bin/env python3
"""Roosevelt School (96000266), Calle Malinche, Bernalillo.
Evidence read/viewed: NPS nomination Section 7 and photos. One-story plus basement flat-roof Spanish-Pueblo Revival school, cream stucco over adobe, vigas, south symmetrical facade, grouped 6/6 windows flanking double doors/transom, large concrete porch with parallel steps and stepped walls, four classrooms along south side, rear additions.
Nomination availability: Text and Photos PDFs obtained from NPS and read/viewed.
MATCH: Top candidate score 36.9, 3.1 m; 20.1x9.6 m rectangle can fit four-classroom block. Rejected huge 1811.6 m2 school-complex candidate. Identity/orientation provisional.
Anchor = primary footprint ring vertex-mean, never NRHP point.
Frame: u at 71 degrees from east; explicit masses/openings below.
No procedural generator; individual hand specification from evidence above."""
import math, sys
from pathlib import Path
REF='96000266'; NAME='Roosevelt School'; GERS='6203d9f5-44c1-4884-9992-143b8c710474'
ANG=71; EAVE=4.4; TOTAL=5.1
WALL=[0.86, 0.8, 0.68, 1]; ROOF=[0.42, 0.4, 0.38, 1]; ACCENT=[0.2, 0.35, 0.45, 1]; TEXTURE='stucco'
ANCHOR=(-106.5517285,35.304401)
FOOTPRINTS=[{'gersId': '6203d9f5-44c1-4884-9992-143b8c710474', 'version': 2, 'outline': [[-106.551814, 35.304329], [-106.551714, 35.304301], [-106.551643, 35.304473], [-106.551743, 35.304501], [-106.551814, 35.304329]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000500000065deaaeb50a35ac0b91caf40f4a64140b4af3c484fa35ac0ef91cd55f3a641404f04711e4ea35ac0ecc1a4f8f8a641400133dfc14fa35ac0b64c86e3f9a6414065deaaeb50a35ac0b91caf40f4a64140',ANCHOR[0],ANCHOR[1])
T,_th=uv_transform(ANG)
def massing(s):
    s.walls(-10,10,-4.8,4.8,0,4.4)
    s.box(-9.88,9.88,-4.68,4.68,4.180000000000001,4.4,mat='roof')
    s.band(-10,10,-4.8,4.8,4.0200000000000005,4.4,mat='trim',off=0.05)
def openings(s):
    for t in (0.5,): s.win(((-10, -4.8), (10, -4.8)),t,1.9,0.35,3.0,'door')
    for t in (0.13,0.19,0.25,0.35,0.41,0.47,0.59,0.65,0.71,0.81,0.87,0.93): s.win(((-10, -4.8), (10, -4.8)),t,0.95,1.25,3.35,'rect')
    for t in (0.08, 0.29, 0.5, 0.71, 0.92): s.win(((-10, 4.8), (10, 4.8)),t,1.3,1.25,3.35,'rect')
    for t in (0.08, 0.92): s.win(((10, -4.8), (10, 4.8)),t,1.1,1.25,3.1,'rect')
def refinement(s):
    s.box(-3.4,3.4,-7.2,-4.8,0,.45,mat='trim')  # concrete porch
    s.box(-3.8,-3.35,-7.2,-4.8,0,1.15,mat='wall')  # stepped porch walls
    s.box(3.35,3.8,-7.2,-4.8,0,1.15,mat='wall')
    s.steps(((-10,-7.2),(10,-7.2)),.5,w=3.2,top=.45,n=3)
    s.brackets(((-9,-4.95),(9,-4.95)),4.05,n=10)  # vigas
    # stage-5: grouped 6/6 classroom windows with lintels, viga row, large stepped porch
    for u in (-6.2,-1.8,3.0,7.4): s.box(u-1.85,u+1.85,-4.96,-4.82,3.35,3.62,mat='trim')
    for u in [x*1.15 for x in range(-8,9)]: s.box(u-0.13,u+0.13,-5.55,-4.8,3.86,4.12,mat='accent')  # vigas
    s.box(-4.6,4.6,-8.0,-4.8,0,0.5,mat='trim')  # large concrete porch deck
    for i,h in enumerate((1.7,1.25,0.8)):
        s.box(-4.9,-4.45,-8.0+i*0.55,-4.8,0,h,mat='wall')
        s.box(4.45,4.9,-8.0+i*0.55,-4.8,0,h,mat='wall')  # stepped porch walls
    s.box(-1.15,1.15,-4.96,-4.82,3.05,3.6,mat='accent')  # door transom
    for i in range(4): s.box(-10+i*5,-5.1+i*5,-4.8,4.8,4.4,4.54,mat='roof')  # segmented flat cap
    s.band(-10,10,-4.8,4.8,4.4,4.85,mat='wall',off=0.04)  # parapet
    for t in (0.2,0.5,0.8): s.win(((-10,-4.8),(-10,4.8)),t,1.1,1.25,3.1,'rect')
    # stage-6: rectangular grouped 6/6 sash (triangular fragments covered)
    for u in (-7.4,-6.2,-5.0,-3.0,-1.8,-0.6,1.8,3.0,4.2,6.2,7.4,8.6):
        s.box(u-0.52,u+0.52,-5.08,-4.88,1.2,3.42,mat='accent')
        s.box(u-0.06,u+0.06,-5.2,-5.08,1.2,3.42,mat='trim')
        for h in (1.95,2.68): s.box(u-0.52,u+0.52,-5.2,-5.08,h,h+0.1,mat='trim')
        s.box(u-0.66,u+0.66,-5.14,-4.86,3.42,3.72,mat='trim')  # lintel
    s.box(-1.3,1.3,-5.12,-4.88,0.25,3.15,mat='accent')  # double doors
    s.box(-0.08,0.08,-5.24,-5.12,0.25,3.15,mat='trim')
    s.box(-1.45,1.45,-5.18,-4.86,3.15,3.85,mat='accent')  # transom
    for u in [x*1.3 for x in range(-7,8)]:
        s.box(u-0.17,u+0.17,-5.85,-4.8,3.82,4.18,mat='accent')  # vigas, enlarged
    s.box(-5.0,5.0,-8.35,-4.8,0,0.55,mat='trim')  # porch deck, projected
    for i,h in enumerate((1.95,1.45,0.95)):
        s.box(-5.35,-4.85,-8.35+i*0.6,-4.8,0,h,mat='wall')
        s.box(4.85,5.35,-8.35+i*0.6,-4.8,0,h,mat='wall')
    s.steps(((-10,-8.35),(10,-8.35)),0.5,w=5.4,top=0.55,n=3)
def build():
    s=UVSculptor(PTS,T,_th)
    massing(s); openings(s); refinement(s)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Eave 4.4m/total 5.1m from nomination form, documented dimensions where given, and photo proportion; Overture height not relied on.",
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
