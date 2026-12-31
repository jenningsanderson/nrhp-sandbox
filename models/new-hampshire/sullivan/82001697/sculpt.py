#!/usr/bin/env python3
"""Mothers' and Daughters' Club House (82001697), Main St., Plainfield.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (text+photos). One-story 5x1 bay white clapboard 45x26ft, pyramidal hipped roof, large windows N+S, fireplace east end, small kitchen/utility + 15x15ft woodshed attached east, trellised front (west) porch added early. Photo 1 viewed (front+south): white walls, 5 tall south sash, west trellis porch, brick chimney near east/ridge.
MATCH: confident: point-in-footprint, score 90.0, 149.1m2; 18.0x8.5m outline matches 45x26ft main + 15x15ft east woodshed. Rejected 17.8m shed fragment and 18.5m/330.7m2 neighbour. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 18.0m at 156.0deg, v depth 8.5m (see build() for front side).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="82001697"; NAME="Mothers' and Daughters' Club House"; GERS="a83aed93-987a-4bd6-9e6f-99d296b0a4d8"
ANG=156.0; EAVE=3.6; TOTAL=6.4; W=18.0; D=8.5
WALL=[0.93, 0.92, 0.88, 1]; ROOF=[0.32, 0.3, 0.29, 1]; ACCENT=[0.25, 0.25, 0.26, 1]; TEXTURE="clapboard"
ANCHOR=(-72.35474925,43.536217275)
FOOTPRINTS=[
 {'gersId': 'a83aed93-987a-4bd6-9e6f-99d296b0a4d8', 'version': 4, 'outline': [[-72.3548719, 43.5362163], [-72.3546697, 43.5361496], [-72.3546266, 43.5362182], [-72.3548288, 43.536285], [-72.3548719, 43.5362163]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000003e31a138b61652c0830a58bca2c4454075988ae8b21652c0bae1d28ca0c44540ab52c433b21652c08f4248cca2c4454074ebda83b51652c0ed2aa4fca4c445403e31a138b61652c0830a58bca2c44540",-72.35474925,43.536217275)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-4.4,9.0,-4.0,4.0,0,3.6)  # main 45x26ft block, west (+u) front
    s.roof_hip(-4.4,9.0,-4.0,4.0,3.6,6.4,3.4,over=0.45)  # pyramidal-hip read
    s.walls(-9.0,-4.4,-3.6,3.6,0,2.9)  # east kitchen/woodshed
    s.roof_hip(-9.0,-4.4,-3.6,3.6,2.9,4.6,1.8,over=0.3)
    S=((9.0,-4.0),(-4.4,-4.0)); N=((-4.4,4.0),(9.0,4.0)); Wf=((9.0,4.0),(9.0,-4.0)); E=((-9.0,-3.6),(-9.0,3.6))
    for u in (7.2,4.9,2.6,0.3,-2.0):  # five tall south windows (Photo 1)
        s.win(S,(9.0-u)/13.4,0.95,0.9,3.1); s.win(N,(u+4.4)/13.4,0.95,0.9,3.1)
    s.win(Wf,0.5,1.05,0.15,2.7,'door'); s.win(Wf,0.22,0.85,0.9,2.9); s.win(Wf,0.78,0.85,0.9,2.9)
    s.win(E,0.5,0.9,0.15,2.4,'door')
    for t in (0.3,0.7): s.win(((-4.4,-3.6),(-9.0,-3.6)),t,0.75,1.0,2.4)
    s.box(9.0,10.15,-3.4,3.4,3.05,3.25,mat='trim')  # trellised west porch roof (slight footprint overhang at entry)
    for v in (-3.2,-1.1,1.1,3.2): s.column(9.95,v,0.15,3.05,0.07)
    s.rail(((10.0,-3.4),(10.0,3.4)),0.15,0.95,n=15)
    s.chimney(-3.4,0,5.2,7.2,0.75,mat='accent')
    s.band(-4.4,9.0,-4.0,4.0,0,0.45,mat='trim',off=0.06)
    s.steps(Wf,0.5,w=1.8,top=0.25,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 3.6m/total 6.4m from one-story 45x26ft form + Photo 1 hip proportion.',photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
