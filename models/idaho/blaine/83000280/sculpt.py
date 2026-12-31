#!/usr/bin/env python3
"""Greenhow and Rumsey Store Building (83000280), Main Ave., Ketchum, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-2).
One-story Romanesque Revival brick store, three-bay front with round-arched openings and stone moldings, outset brick panel/stepped corbel table/denticulated cornice, gently sloping flat roof, curved brick parapet joining taller front wall on southeast side, rear sash windows high, interior brick chimney. Photos: historic post-office view and 1983 view from east.
MATCH: Point-in-footprint score 90 area 497m2 30.0x16.8m; rejected Whiskey Jacques footprint adjacent NW (name evidence). Party wall NW side - side windows only SE/rear as documented.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 44deg.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="83000280"; NAME='Greenhow and Rumsey Store Building'; GERS="0d89ef17-a90f-4f52-b90e-b0533207bfd1"
ANG=44; EAVE=5.6; TOTAL=6.4
x0,x1,y0,y1=(-15, 15, -8.3, 8.5)
WALL=[0.55, 0.28, 0.2, 1]; ROOF=[0.3, 0.26, 0.24, 1]; ACCENT=[0.85, 0.8, 0.7, 1]; TEXTURE="brick"
ANCHOR=(-114.36392105,43.68002965)
FOOTPRINTS=[
 {'gersId': '0d89ef17-a90f-4f52-b90e-b0533207bfd1', 'version': 1, 'outline': [[-114.3639829, 43.6798812], [-114.3637151, 43.6800701], [-114.3638617, 43.6801778], [-114.3641245, 43.6799895], [-114.3639829, 43.6798812]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000068f3ee7e4b975cc02695df5806d74540ede3b21b47975cc0653e7b890cd745401671958249975cc08d3bef1010d7454008cbd8d04d975cc0cb0f5ce509d7454068f3ee7e4b975cc02695df5806d74540",-114.36392105,43.68002965)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(x0,x1,y0,y1,0,EAVE)
    s.band(x0,x1,y0,y1,EAVE-0.35,EAVE+0.45,mat='wall')
    s.roof_shed_u(x0+0.4,x1-0.4,y0+0.4,y1-0.4,EAVE-0.45,EAVE-0.05)
    s.box(x0-0.25,x0+0.25,y0,y1,EAVE,EAVE+0.8,mat='wall')
    F=((-8.3,-15),(8.5,-15))
    for t in (0.2,0.5,0.8): s.win(F,t,1.9,0.25,4.3,'arch')
    for t in (0.3,0.65): s.win(((-15,-8.3),(-15,8.5)),t,1.1,3.2,4.9)
    s.win(((15,8.5),(15,-8.3)),0.5,1.2,0.25,3.4,'arch')
    for v in range(-7,8,2): s.box(x0-0.2,x0+0.2,v-0.4,v+0.4,EAVE+0.35,EAVE+0.85,mat='trim')
    s.band(x0,x1,y0,y1,4.75,5.1,mat='trim',off=0.1)
    s.chimney(-11,6.5,5.6,7.4,0.75)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.6m/total 6.4m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
