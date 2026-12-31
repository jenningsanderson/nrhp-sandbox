#!/usr/bin/env python3
"""First Methodist Church of Clovis (87001112), 622 Main St., Clovis.
Evidence read/viewed: NPS nomination Section 7 and photos. 1924-30 two-story tan-brick Neoclassical church over raised basement, two adjoining flat-roof masses, pedimented portico with four Tuscan columns, dentilated tympanum/entablature, three entry bays with paired doors/transoms, tall nave windows and rear church-school mass with chimneys.
Nomination availability: Text and Photos PDFs obtained from NPS and read/viewed.
MATCH: Point-in-footprint, score 90; footprint contains nave and school masses.
Anchor = primary footprint ring vertex-mean, never NRHP point.
Frame: u at 0 degrees from east; explicit masses/openings below.
No procedural generator; individual hand specification from evidence above."""
import math, sys
from pathlib import Path
REF='87001112'; NAME='First Methodist Church of Clovis'; GERS='65a5c5c0-b001-43c3-a78d-289d32ef1ea6'
ANG=0; EAVE=9.5; TOTAL=11.6
WALL=[0.76, 0.64, 0.48, 1]; ROOF=[0.42, 0.4, 0.38, 1]; ACCENT=[0.32, 0.28, 0.24, 1]; TEXTURE='brick'
ANCHOR=(-103.20577895,34.40441197)
FOOTPRINTS=[{'gersId': '65a5c5c0-b001-43c3-a78d-289d32ef1ea6', 'version': 2, 'outline': [[-103.20579, 34.4045039], [-103.2057897, 34.4045247], [-103.2059813, 34.4045265], [-103.2059838, 34.4043433], [-103.2058517, 34.4043421], [-103.205852, 34.4043235], [-103.2056586, 34.4043217], [-103.205658, 34.4043661], [-103.2056131, 34.4043656], [-103.2056113, 34.4045023], [-103.20579, 34.4045039]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000b00000001f6d1a92bcd59c05fcda6c8c6334140a2d68fa82bcd59c04d762277c73341409bc530cc2ecd59c0c4ee3b86c73341405f20add62ecd59c0a9ed7085c1334140ddd49bac2ccd59c0aff25f7bc13341403cf4ddad2ccd59c08bc058dfc03341400949b08229cd59c014483fd0c03341404a0a2c8029cd59c0378eb344c23341404408d9c328cd59c04fd08140c2334140094c4cbc28cd59c011d43abbc633414001f6d1a92bcd59c05fcda6c8c6334140',ANCHOR[0],ANCHOR[1])
T,_th=uv_transform(ANG)
def massing(s):
    s.walls(-18.8,11.1,-7.7,12.7,0,9.5)
    s.box(-18.68,10.98,-7.58,12.58,9.28,9.5,mat='roof')
    s.band(-18.8,11.1,-7.7,12.7,9.12,9.5,mat='trim',off=0.05)
    s.walls(11.1,15.4,-5.1,10,0,9.5)
    s.box(10.9,15.6,-5.3,10.2,9.3,9.85,mat='trim')  # portico entablature slab
def openings(s):
    for t in (0.22, 0.5, 0.78): s.win(((11.1, -5.1), (11.1, 10)),t,1.8,0.5,3.6,'rect')
    for t in (0.08, 0.22, 0.36, 0.5, 0.64, 0.78, 0.92): s.win(((-18.8, 12.7), (11.1, 12.7)),t,1.25,2.2,7.8,'rect')
    for t in (0.08, 0.22, 0.36, 0.5, 0.64, 0.78, 0.92): s.win(((-18.8, -7.7), (11.1, -7.7)),t,1.25,2.2,7.8,'rect')
    for t in (0.08, 0.36, 0.64, 0.92): s.win(((-18.8, -7.7), (-18.8, 12.7)),t,1.15,4.8,7.6,'rect')
def refinement(s):
    [s.column(15.05,v,.45,9.3,0.24) for v in (-3.8,.4,4.6,8.8)]  # Tuscan columns
    s.box(11.1,15.4,-5.1,10,0,.45,mat='trim')  # portico podium
    s.steps(((15.4,-5.1),(15.4,10)),.5,w=5.0,top=.45,n=3)
    s.band(-18.8,11.1,-7.7,12.7,8.95,9.5,mat='trim',off=0.10)  # entablature
    s.chimney(-17,10,9.5,11.4,0.8)
    s.chimney(-17,-5,9.5,11.4,0.8)
    # stage-5: pedimented portico, dentils, three entry bays, flat segmented roofs
    for i,w in enumerate((7.4,5.4,3.3,1.4)):  # pediment steps over portico
        s.box(14.9,15.65,2.45-w,2.45+w,9.85+i*0.45,10.3+i*0.45,mat='trim')
    for v in [x*1.15-4.6 for x in range(13)]: s.box(15.45,15.68,v-0.3,v+0.3,8.82,9.28,mat='trim')  # dentils
    for v in (-2.9,2.45,7.8):  # three entry bays: paired doors + transoms
        s.box(11.10,11.26,v-1.05,v+1.05,0.45,3.7,mat='accent')
        s.box(11.26,11.34,v-0.07,v+0.07,0.45,3.7,mat='trim')
        s.box(11.10,11.28,v-1.05,v+1.05,3.85,4.55,mat='accent')
    for u in (-14,-6,2): s.box(u-0.34,u+0.34,12.70,12.92,2.0,8.0,mat='trim')  # nave piers
    for i in range(4): s.box(-18.8+i*7.5,-11.4+i*7.5,-7.7,12.7,9.5,9.66,mat='roof')
    s.band(-18.8,11.1,-7.7,12.7,9.5,10.0,mat='wall',off=0.04)  # parapet, flat-roof masses
    for t in (0.14,0.38,0.62,0.86): s.win(((-18.8,-7.7),(-18.8,12.7)),t,1.15,1.4,4.2,'rect')
    # stage-6: temple-front portico at scale; masses subdivided
    s.box(10.7,15.9,-5.7,10.6,9.15,9.95,mat='trim')  # deep entablature
    for i,w in enumerate((8.1,6.3,4.4,2.5,1.0)):
        s.box(14.7,15.95,2.45-w,2.45+w,9.95+i*0.52,10.47+i*0.52,mat='trim')  # pediment
    s.box(15.95,16.18,0.6,4.3,10.15,11.15,mat='accent')  # tympanum panel
    for v in [x*1.15-4.6 for x in range(13)]:
        s.box(15.85,16.15,v-0.36,v+0.36,8.65,9.2,mat='trim')  # dentils, enlarged
    for v in (-3.8,0.4,4.6,8.8): s.column(15.25,v,0.45,9.15,0.36,mat='trim')
    s.box(10.9,15.9,-5.5,10.4,0,0.5,mat='trim')  # podium
    s.steps(((15.9,-5.5),(15.9,10.4)),0.5,w=7.0,top=0.5,n=3)
    for v in (-2.9,2.45,7.8):
        s.box(11.1,11.48,v-1.3,v+1.3,0.45,4.15,mat='accent')
        s.box(11.48,11.62,v-0.09,v+0.09,0.45,4.15,mat='trim')
        s.box(11.1,11.5,v-1.3,v+1.3,4.3,5.15,mat='accent')
    for u in (-14,-6,2):
        s.box(u-0.52,u+0.52,12.65,13.15,1.6,8.6,mat='trim')
        s.box(u-0.52,u+0.52,-8.15,-7.65,1.6,8.6,mat='trim')
    s.box(-0.6,0.6,-7.95,13.0,0,9.9,mat='trim')  # mass subdivision pier/cornice break
def build():
    s=UVSculptor(PTS,T,_th)
    massing(s); openings(s); refinement(s)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Eave 9.5m/total 12.2m from nomination form, documented dimensions where given, and photo proportion; Overture height not relied on.",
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
