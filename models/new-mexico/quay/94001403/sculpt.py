#!/usr/bin/env python3
"""Hurley, Arch, Conservancy District Office Building (94001403), 101 E. High St., Tucumcari.
Evidence read/viewed: NPS nomination Section 7 and photos. Arch Hurley Conservancy District office, Spanish-Pueblo Revival, main rectangle 100 ft 4 in by 37 ft 1 in, 50 ft 9 in by 7 ft portal on peeled-log posts, tan cement stucco over concrete block, flat roof/simple parapet, grouped wood casement windows with hand-hewn lintels and concrete lug sills, later furnace room on north face.
Nomination availability: Text and Photos PDFs obtained from NPS and read/viewed.
MATCH: Dimension reassignment: candidate 1 is 30.6 m long, matching 100 ft 4 in main block plus portal; rejected nearer candidate 0, whose 24.0 m length cannot fit documented plan.
Anchor = primary footprint ring vertex-mean, never NRHP point.
Frame: u at 0 degrees from east; explicit masses/openings below.
No procedural generator; individual hand specification from evidence above."""
import math, sys
from pathlib import Path
REF='94001403'; NAME='Hurley, Arch, Conservancy District Office Building'; GERS='529a6074-ff2a-458b-b6d8-6b4931bd61f5'
ANG=0; EAVE=4.4; TOTAL=5.1
WALL=[0.8, 0.7, 0.56, 1]; ROOF=[0.42, 0.4, 0.38, 1]; ACCENT=[0.36, 0.26, 0.18, 1]; TEXTURE='stucco'
ANCHOR=(-103.72581342999999,35.17617481)
FOOTPRINTS=[{'gersId': '529a6074-ff2a-458b-b6d8-6b4931bd61f5', 'version': 2, 'outline': [[-103.7259735, 35.1762414], [-103.7259751, 35.1761372], [-103.7258931, 35.1761363], [-103.7258934, 35.1761178], [-103.7257137, 35.1761159], [-103.7257134, 35.1761367], [-103.7256383, 35.1761359], [-103.7256367, 35.1762423], [-103.7258485, 35.1762445], [-103.7258486, 35.1762401], [-103.7259735, 35.1762414]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000b000000cf108e5976ee59c0c39904148f964140760d446076ee59c0f4cdeca98b9641401739550875ee59c0b91160a28b9641407758970975ee59c02a9f2f078b96414096f0df1772ee59c01e673ff78a96414037d19d1672ee59c00c10bba58b96414067ce9fdb70ee59c06513059f8b964140c0d1e9d470ee59c0fe55911b8f9641407156444d74ee59c0c9cc052e8f9641403cb6af4d74ee59c034df1c098f964140cf108e5976ee59c0c39904148f964140',ANCHOR[0],ANCHOR[1])
T,_th=uv_transform(ANG)
def massing(s):
    s.walls(-15,15.6,-3.6,7.7,0,4.4)
    s.box(-14.88,15.48,-3.48,7.58,4.180000000000001,4.4,mat='roof')
    s.band(-15,15.6,-3.6,7.7,4.0200000000000005,4.4,mat='trim',off=0.05)
    s.walls(-3,3,7.7,9.2,0,3.0)
    s.box(-2.88,2.88,7.82,9.08,2.78,3.0,mat='roof')
    s.band(-3,3,7.7,9.2,2.62,3.0,mat='trim',off=0.05)
def openings(s):
    for t in (0.5,): s.win(((-15, -3.6), (15.6, -3.6)),t,1.5,0,2.8,'door')
    for t in (0.08,0.13,0.18,0.27,0.32,0.37,0.63,0.68,0.73,0.82,0.87,0.92): s.win(((-15, -3.6), (15.6, -3.6)),t,0.92,1.05,3.25,'rect')
    for t in (0.12, 0.272, 0.424, 0.576, 0.728, 0.88): s.win(((-15, 7.7), (15.6, 7.7)),t,1.4,1.2,3.1,'rect')
    for t in (0.08, 0.5, 0.92): s.win(((15.6, -3.6), (15.6, 7.7)),t,1.3,1.05,3.1,'rect')
    for t in (0.08, 0.5, 0.92): s.win(((-15, -3.6), (-15, 7.7)),t,1.3,1.05,3.1,'rect')
def refinement(s):
    s.box(-7.7,7.7,-6.5,-3.6,3.25,3.52,mat='roof')  # portal roof
    [s.column(u,-6.15,0,3.25,0.13,mat='accent') for u in (-7.2,-4.8,-2.4,0,2.4,4.8,7.2)]
    s.band(-15,15.6,-3.6,7.7,4.05,4.45,mat='trim',off=0.07)
    [s.box(u-.14,u+.14,7.7,8.35,3.75,4.0,mat='accent') for u in (-12,-6,0,6,12)]  # canales
    # stage-5: grouped casements with hand-hewn lintels/lug sills, flat cap, portal, furnace room
    for u in (-11.0,-5.2,5.8,11.6):
        s.box(u-2.05,u+2.05,-3.82,-3.62,3.25,3.62,mat='accent')  # hand-hewn lintel
        s.box(u-2.05,u+2.05,-3.80,-3.62,0.82,1.05,mat='trim')  # concrete lug sill
    for i in range(5): s.box(-15+i*6.12,-9.0+i*6.12,-3.6,7.7,4.4,4.56,mat='roof')  # segmented flat cap
    s.band(-15,15.6,-3.6,7.7,4.4,4.85,mat='wall',off=0.04)  # simple parapet
    s.box(-7.7,7.7,-6.35,-5.95,2.92,3.28,mat='accent')  # portal beam on peeled-log posts
    for u in (-7.2,-4.8,-2.4,0,2.4,4.8,7.2): s.column(u,-6.15,0,3.25,0.17,mat='accent')
    s.box(-0.65,0.65,9.20,9.36,0,2.5,mat='accent')  # furnace-room door, north face
    s.box(1.6,2.6,9.20,9.36,1.1,2.4,mat='accent')
    s.chimney(2.2,8.4,3.0,4.6,0.65)
    for u in range(-13,14,3): s.box(u-0.12,u+0.12,-4.25,-3.6,3.72,3.96,mat='accent')  # viga ends
    # stage-6: portal/lintels/furnace-room subdivision at scale
    s.box(-8.1,8.1,-6.6,-5.85,2.85,3.4,mat='accent')  # portal beam, enlarged
    s.box(-8.1,8.1,-6.75,-3.55,3.4,3.72,mat='roof')  # portal roof, projected
    for u in (-7.2,-4.8,-2.4,0,2.4,4.8,7.2): s.column(u,-6.2,0,2.85,0.24,mat='accent')
    for u in (-11.0,-5.2,5.8,11.6):
        s.box(u-2.3,u+2.3,-4.05,-3.6,3.22,3.78,mat='accent')  # hand-hewn lintel
        s.box(u-2.3,u+2.3,-4.02,-3.6,0.72,1.08,mat='trim')  # lug sill
        for du in (-1.55,-0.52,0.52,1.55):
            s.box(u+du-0.07,u+du+0.07,-3.86,-3.72,1.05,3.25,mat='trim')
        s.box(u-2.05,u+2.05,-3.86,-3.72,2.08,2.22,mat='trim')
    s.band(-3.4,3.4,7.4,9.55,3.0,3.55,mat='trim',off=0.08)  # furnace-room parapet break
    s.box(-0.85,0.85,9.2,9.55,0,2.75,mat='accent')
    s.box(1.7,2.9,9.2,9.55,1.0,2.65,mat='accent')
    s.chimney(2.3,8.4,3.2,5.1,0.85)
    for u in (-12,-6,0,6,12): s.box(u-0.2,u+0.2,7.65,8.65,3.68,4.02,mat='accent')  # canales
    s.box(-1.0,1.0,-3.95,-3.6,0,3.1,mat='accent')  # main door under portal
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
