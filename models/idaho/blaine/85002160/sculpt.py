#!/usr/bin/env python3
"""Werthheimer Building (85002160), 101 S. Main St., Hailey, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-2).
1889 one-story brick commercial building, rectangular, flat roof, about 30ft wide originally 60ft long extended 37ft rear 1906-07, one-bay storefront central recessed double entry flanked plate glass and iron columns, Mesker iron cornice on parapet, Bullion St north facade segmental-arch windows and rear double door. Photos: NE storefront, NW long side.
MATCH: Top candidate score 38.9 at 1.1m, 30.0x9.0m matching documented 97ft length x 30ft width (29.6x9.1m) exact convergence.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 29deg.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="85002160"; NAME='Werthheimer Building'; GERS="ff9143d7-63fb-492a-93db-2d059f7845d8"
ANG=29; EAVE=5.0; TOTAL=5.7
x0,x1,y0,y1=(-15.2, 15.1, -4.6, 4.7)
WALL=[0.55, 0.28, 0.2, 1]; ROOF=[0.3, 0.26, 0.24, 1]; ACCENT=[0.85, 0.8, 0.7, 1]; TEXTURE="brick"
ANCHOR=(-114.315588925,43.5193502)
FOOTPRINTS=[
 {'gersId': 'ff9143d7-63fb-492a-93db-2d059f7845d8', 'version': 1, 'outline': [[-114.315723, 43.5192487], [-114.3153996, 43.5193818], [-114.3154508, 43.5194495], [-114.3157823, 43.5193208], [-114.315723, 43.5192487]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000015e63dce34945cc0c97eccbd76c24540facacd812f945cc09d91521a7bc24540cf5f8d5830945cc037363b527dc24540f6c9f6c635945cc0f8109e1a79c2454015e63dce34945cc0c97eccbd76c24540",-114.315588925,43.5193502)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(x0,x1,y0,y1,0,EAVE)
    s.band(x0,x1,y0,y1,EAVE-0.3,EAVE+0.4,mat='wall')
    s.roof_shed_v(x0+0.3,x1-0.3,y0+0.3,y1-0.3,EAVE-0.3,EAVE-0.05)
    F=((-15.2,4.7),(-15.2,-4.6))
    s.win(F,0.5,1.9,0.2,3.4,'door')
    for t in (0.16,0.84): s.win(F,t,2.0,0.5,3.6)
    for t in (0.18,0.42,0.66,0.88): s.win(((-15.2,4.7),(15.1,4.7)),t,1.15,1.5,3.9,'arch')
    s.win(((15.1,4.7),(15.1,-4.6)),0.5,1.5,0.2,3.2,'arch')
    s.band(x0,x1,y0,y1,4.15,4.5,mat='trim',off=0.12)
    for v in (-4.4,4.5): s.cyl(-15.35,v,0.14,0,4.15,mat='trim')
    s.box(x0-0.35,x0+0.1,y0,y1,EAVE+0.4,EAVE+0.75,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.0m/total 5.7m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
