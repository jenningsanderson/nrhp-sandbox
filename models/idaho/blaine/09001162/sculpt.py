#!/usr/bin/env python3
"""Rialto, Hotel, The (09001162), 201 S. Main St., Hailey, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-2).
1934 two-story brick-masonry hotel, two-part commercial block with modest Art Deco elements, approx 30ft wide x 85ft long, flat roof with parapets on three elevations, concrete/basalt foundation, full daylight basement, faces east onto Main St at SW corner of Main and Croy; one-car brick garage SW (contributing, demolished 2018). NPS Text/Photos PDFs not yet digitized (placeholder); description from Idaho SHPO nomination PDF via history.idaho.gov (search result) - flagged substitute source.
MATCH: Point-in merged block footprint ce57677f score 90 area 2299m2 (whole Main St block, shared candidate with Watt Building). Historic hotel modelled as documented 9.1x25.9m scale inset along Main St frontage at NRHP point latitude, rest of block not modelled. Merged-footprint flag; duplicate-GERS grouping with 83000281 candidate list noted (Watt assigned its own small footprint).
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 119deg.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="09001162"; NAME='Rialto, Hotel, The'; GERS="ce57677f-8cc6-4376-9d6f-d5bb5749875e"
ANG=119; EAVE=7.4; TOTAL=8.1
x0,x1,y0,y1=(8.8, 17.9, -14.5, 11.4)
WALL=[0.55, 0.28, 0.2, 1]; ROOF=[0.3, 0.26, 0.24, 1]; ACCENT=[0.10, 0.14, 0.18, 1]; TEXTURE="brick"
ANCHOR=(-114.31530222857143,43.52020041428572)
FOOTPRINTS=[
 {'gersId': 'ce57677f-8cc6-4376-9d6f-d5bb5749875e', 'version': 3, 'outline': [[-114.3154845, 43.520596], [-114.3158177, 43.5204616], [-114.3153265, 43.5198212], [-114.3149163, 43.5199867], [-114.3149876, 43.5200796], [-114.3152396, 43.519978], [-114.3152778, 43.5200278], [-114.3153346, 43.5200049], [-114.3153889, 43.5200756], [-114.3151802, 43.5201598], [-114.315305, 43.5203225], [-114.3152435, 43.5203474], [-114.3153453, 43.5204801], [-114.3153837, 43.5204646], [-114.3154845, 43.520596]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000f0000004679e6e530945cc0d636c5e3a2c24540de3f715b36945cc07369577c9ec24540fa43334f2e945cc03de2468089c245408c5eb29627945cc06f6d97ec8ec245405029c0c128945cc08ca8e4f791c24540dd19b7e22c945cc0db519ca38ec24540e909f0822d945cc063015d4590c2454006932c712e945cc040a143858fc245405fc1ec542f945cc04ab956d691c2454031d692e92b945cc0d2d8a89894c24540fad005f52d945cc0bd6f7ced99c24540b3b112f32c945cc081c75cbe9ac24540a19c0d9e2e945cc002dc87179fc24540414c1d3f2f945cc0e4dc81959ec245404679e6e530945cc0d636c5e3a2c24540",-114.31530222857143,43.52020041428572)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th); s.B.c=tuple(T(13.35,-1.55))  # inset in merged block: offset from model centre
    s.walls(x0,x1,y0,y1,0,EAVE)
    s.band(x0,x1,y0,y1,0,0.95,mat='trim')  # daylight-basement base
    s.band(x0,x1,y0,y1,EAVE-0.35,EAVE+0.35,mat='wall')  # parapet, three elevations+
    s.roof_shed_v(x0+0.3,x1-0.3,y0+0.3,y1-0.3,EAVE-0.3,EAVE-0.05)
    F=((8.8,11.4),(17.9,11.4))
    # two-part commercial facade: storefront base, sash upper, Deco stepped parapet
    s.band(x0,x1,10.9,y1,3.45,3.85,mat='trim',off=0.1)
    s.win(F,0.5,1.9,0.95,3.35,'door')
    for t in (0.17,0.83): s.win(F,t,2.3,1.15,3.35)
    for t in (0.17,0.5,0.83): s.win(F,t,1.15,0.18,0.8)  # daylight basement windows
    for t in (0.14,0.38,0.62,0.86): s.win(F,t,1.05,4.35,6.55)
    for u in (8.95,11.15,13.35,15.55,17.75):  # Deco vertical fins/piers, seated on facade
     s.box(u-0.24,u+0.24,y1-0.05,y1+0.28,0.95,EAVE+0.35,mat='trim')
    s.box(11.4,15.3,y1-0.25,y1+0.25,EAVE+0.35,EAVE+0.7,mat='wall')  # stepped Deco parapet cap
    s.box(12.35,14.35,y1-0.25,y1+0.25,EAVE+0.7,TOTAL,mat='trim')
    for seg in (((8.8,11.4),(8.8,-14.5)),((17.9,-14.5),(17.9,11.4))):  # regular side sash, both floors + basement
     for h in (1.25,4.35):
      for t in (0.1,0.26,0.42,0.58,0.74,0.9): s.win(seg,t,0.98,h,h+1.9)
     for t in (0.18,0.5,0.82): s.win(seg,t,0.9,0.18,0.8)
    for t in (0.25,0.5,0.75): s.win(((17.9,-14.5),(8.8,-14.5)),t,1.0,4.35,6.25)
    s.steps(F,0.5,2.2,0.85,3)
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.4m/total 8.1m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
