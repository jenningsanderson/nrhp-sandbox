#!/usr/bin/env python3
"""Eklund Hotel (01001470), 15 Main St., Clayton.
Evidence read/viewed: NPS nomination Section 7 and photos. Three-story sandstone hotel, rectangular, flat roof, symmetrical second/third-floor 1/1 windows with stone sills/lintels, second-story porch on steel posts with shed canopy, irregular first-floor dining/saloon openings, metal cornice and centered pediment dated 1905, large roof signs.
Nomination availability: Text and Photos PDFs obtained from NPS and read/viewed.
MATCH: Named Eklund Hotel Historic Site, score 44.8, 11.0 m from point; rectangular footprint fits hotel block.
Anchor = primary footprint ring vertex-mean, never NRHP point.
Frame: u at 116 degrees from east; explicit masses/openings below.
No procedural generator; individual hand specification from evidence above."""
import math, sys
from pathlib import Path
REF='01001470'; NAME='Eklund Hotel'; GERS='a14adf3b-f399-42b3-9b9b-cac916d6af89'
ANG=116; EAVE=11.0; TOTAL=12.6
WALL=[0.68, 0.57, 0.45, 1]; ROOF=[0.36, 0.34, 0.32, 1]; ACCENT=[0.18, 0.22, 0.2, 1]; TEXTURE='ashlar'
ANCHOR=(-103.184842175,36.451789325)
FOOTPRINTS=[{'gersId': 'a14adf3b-f399-42b3-9b9b-cac916d6af89', 'version': 1, 'outline': [[-103.1846702, 36.4516794], [-103.184843, 36.451966], [-103.1850142, 36.4518992], [-103.1848413, 36.4516127], [-103.1846702, 36.4516794]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000005000000ee62f5a2d1cb59c072a36da1d039424040f9bb77d4cb59c0b4739a05da394240eb92cc45d7cb59c0568b3ed5d7394240cf9c9a70d4cb59c0a87ae871ce394240ee62f5a2d1cb59c072a36da1d0394240',ANCHOR[0],ANCHOR[1])
T,_th=uv_transform(ANG)
def massing(s):
    s.walls(-17.7,17.7,-8.5,8.5,0,11.0)
    s.box(-17.58,17.58,-8.38,8.38,10.78,11.0,mat='roof')
    s.band(-17.7,17.7,-8.5,8.5,10.62,11.0,mat='trim',off=0.05)
def openings(s):
    for t in (0.08, 0.185, 0.29, 0.395, 0.5, 0.605, 0.71, 0.815, 0.92): s.win(((-17.7, 8.5), (17.7, 8.5)),t,1.05,4.6,7.2,'rect')
    for t in (0.08, 0.185, 0.29, 0.395, 0.5, 0.605, 0.71, 0.815, 0.92): s.win(((-17.7, 8.5), (17.7, 8.5)),t,1.05,8.2,10.6,'rect')
    for t in (0.08, 0.29, 0.5, 0.71, 0.92): s.win(((-17.7, 8.5), (17.7, 8.5)),t,1.7,0.6,3.3,'rect')
    for t in (0.5,): s.win(((-17.7, 8.5), (17.7, 8.5)),t,1.9,0,3.1,'door')
    for t in (0.08, 0.5, 0.92): s.win(((17.7, -8.5), (17.7, 8.5)),t,1.0,4.6,7.2,'rect')
    for t in (0.08, 0.5, 0.92): s.win(((-17.7, -8.5), (-17.7, 8.5)),t,1.0,8.2,10.6,'rect')
def refinement(s):
    s.box(-14,14,8.5,10.4,3.85,4.05,mat='trim')  # second-story porch deck
    s.box(-14,14,8.5,10.6,7.35,7.55,mat='roof')  # porch canopy
    [s.column(u,10.2,4.05,7.35,0.07,mat='accent') for u in range(-13,14,4)]
    s.box(-3,3,8.45,8.75,11.0,12.1,mat='trim')  # centered pediment
    s.box(-11,11,-1,.2,11.4,12.6,mat='accent')  # roof sign slab
    # stage-5: three-storey sandstone fenestration all faces, lintels, quoins, porch, pediment, sign
    for t in (0.08,0.185,0.29,0.395,0.5,0.605,0.71,0.815,0.92):
        s.win(((-17.7,-8.5),(17.7,-8.5)),t,1.05,4.6,7.2,'rect')
        s.win(((-17.7,-8.5),(17.7,-8.5)),t,1.05,8.2,10.6,'rect')
    for t in (0.14,0.38,0.62,0.86):
        s.win(((17.7,-8.5),(17.7,8.5)),t,1.0,8.2,10.6,'rect')
        s.win(((-17.7,-8.5),(-17.7,8.5)),t,1.0,4.6,7.2,'rect')
        s.win(((-17.7,-8.5),(17.7,-8.5)),t,1.5,0.6,3.3,'rect')
    for h in (4.42,8.02,10.68): s.box(-17.7,17.7,8.50,8.66,h,h+0.24,mat='trim')  # stone lintel/cornice bands
    for u in (-17.7,17.7):
        for h in [x*1.35 for x in range(8)]: s.box(u-0.42,u+0.42,8.42,8.68,h,h+0.72,mat='trim')  # quoins
    for u in range(-13,14,4): s.column(u,10.2,0,3.85,0.08,mat='accent')  # porch steel posts to ground
    s.rail(((-14,10.45),(14,10.45)),3.95,4.85,n=15)
    s.box(-2.2,2.2,8.45,8.80,12.1,12.55,mat='trim'); s.box(-1.2,1.2,8.45,8.82,12.55,12.95,mat='trim')  # pediment steps
    s.box(-0.75,0.75,8.80,8.90,11.25,11.85,mat='accent')  # 1905 date panel
    for u in [x*1.35 for x in range(-7,8)]:  # EKLUND roof-sign letter bars, both faces
        s.box(u-0.2,u+0.2,0.20,0.32,11.65,12.35,mat='trim')
        s.box(u-0.2,u+0.2,-1.12,-1.0,11.65,12.35,mat='trim')
    s.column(-9,0,11.0,11.4,0.09,mat='accent'); s.column(9,0,11.0,11.4,0.09,mat='accent')
    # stage-6: sign/pediment at render scale; explicit ground storefront rhythm
    s.box(-12.4,12.4,-1.25,0.45,11.25,12.85,mat='accent')  # enlarged roof-sign panel
    for u in (-10.2,-6.8,-3.4,0,3.4,6.8,10.2):  # thick EKLUND letter bars, both faces
        s.box(u-0.55,u+0.55,0.45,0.68,11.5,12.6,mat='trim')
        s.box(u-0.55,u+0.55,-1.48,-1.25,11.5,12.6,mat='trim')
    s.box(-12.4,12.4,0.45,0.62,12.6,12.85,mat='trim'); s.box(-12.4,12.4,-1.42,-1.25,12.6,12.85,mat='trim')
    s.box(-3.8,3.8,8.4,9.05,10.95,12.35,mat='trim')  # enlarged centered pediment
    s.box(-2.4,2.4,8.4,9.08,12.35,12.8,mat='trim')
    s.box(-1.25,1.25,9.05,9.22,11.2,12.05,mat='accent')  # 1905 date panel, legible
    for u in (-14.2,-10.6,-7.0,-3.6,3.6,7.0,10.6,14.2):  # storefront display glass + piers
        s.box(u-1.45,u+1.45,8.5,8.74,0.45,3.45,mat='accent')
        s.box(u-0.09,u+0.09,8.74,8.84,0.45,3.45,mat='trim')
        s.box(u-1.45,u+1.45,8.74,8.84,3.2,3.45,mat='trim')
    for u in (-16.0,-5.3,5.3,16.0): s.box(u-0.42,u+0.42,8.42,8.8,0,3.85,mat='trim')
def build():
    s=UVSculptor(PTS,T,_th)
    massing(s); openings(s); refinement(s)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,
 "Eave 11.0m/total 12.6m from nomination form, documented dimensions where given, and photo proportion; Overture height not relied on.",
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
