#!/usr/bin/env python3
"""Dover Church (86002153), Washington between Third and Fourth, Dover, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-2).
One-story frame H-plan church (built as summer cottage), moderately pitched hip roof, main ridge higher than ells, entry belfry with wide hip roof over louvered vents, cedar-bark vertical wall finish, unpeeled cedar pole brackets, multi-paned casements in pairs and 6/6 sash, double front entry under later shed roof. Photo: looking southeast, belfry left of center.
MATCH: Top candidate score 38.3 at 1.7m, area 303m2, H/notched outline 21.9x15.0m matching H-plan; rejected small unnamed blocks 18-22m away.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 0deg.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="86002153"; NAME='Dover Church'; GERS="048dc495-2420-4939-930c-05db5e765ef3"
ANG=0; EAVE=3.2; TOTAL=5.4
x0,x1,y0,y1=(-11.7, 10.3, -7, 4.7)
WALL=[0.35, 0.27, 0.2, 1]; ROOF=[0.3, 0.28, 0.26, 1]; ACCENT=[0.85, 0.8, 0.7, 1]; TEXTURE="shingle"
ANCHOR=(-116.6060521875,48.248151375)
FOOTPRINTS=[
 {'gersId': '048dc495-2420-4939-930c-05db5e765ef3', 'version': 4, 'outline': [[-116.6062094, 48.2480576], [-116.6059133, 48.2480585], [-116.6059142, 48.2481942], [-116.6059958, 48.248194], [-116.6059955, 48.24816], [-116.6060894, 48.2481597], [-116.6060896, 48.2481937], [-116.6062103, 48.2481933], [-116.6062094, 48.2480576]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000c7e18222cc265dc01bc3f759c01f484088ed9348c7265dc0567f8461c01f4840a64b5a4cc7265dc04807dad3c41f4840dba09ba2c8265dc01e882cd2c41f48407c8159a1c8265dc07216f6b4c31f4840f2dc312bca265dc0b4d771b2c31f4840879c082cca265dc06049a8cfc41f4840e53f4926cc265dc00c4b4dccc41f4840c7e18222cc265dc01bc3f759c01f4840",-116.6060521875,48.248151375)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-11.7,-4,-7,4.7,0,EAVE); s.roof_hip(-11.7,-4,-7,4.7,EAVE,5.0,2.6,over=0.5)
    s.walls(3,10.3,-7,4.7,0,EAVE); s.roof_hip(3,10.3,-7,4.7,EAVE,5.0,2.6,over=0.5)
    s.walls(-4,3,-4.5,4.7,0,3.5); s.roof_hip(-4,3,-4.5,4.7,3.5,TOTAL,2.4,over=0.5)
    s.walls(-3.4,-0.6,-7.6,-4.5,0,6.4); s.pyramid(-2.0,-6.05,2.3,2.3,6.4,8.0)
    for a,b in ((-11.7,-4),(3,10.3)):
     for t in (0.3,0.7): s.win(((a,-7),(b,-7)),t,1.6,1.0,2.7)
    s.win(((-3.4,-7.6),(-0.6,-7.6)),0.5,1.5,0.2,2.6,'door')
    for t in (0.25,0.5,0.75): s.win(((-11.7,4.7),(10.3,4.7)),t,1.4,1.0,2.7)
    for v in (-4,0,3.5):
     s.win(((-11.7,v-1),(-11.7,v+1)),0.5,1.1,1.0,2.7)
     s.win(((10.3,v+1),(10.3,v-1)),0.5,1.1,1.0,2.7)
    for t in (0.2,0.5,0.8):
     s.win(((-3.4,-7.6),(-0.6,-7.6)),t,0.55,5.0,6.1)
    s.roof_shed_v(-3.8,-0.2,-8.6,-7.4,2.9,3.3,over=0.15)
    s.steps(((-3.4,-7.6),(-0.6,-7.6)),0.5,1.8,0.5,3)
    s.chimney(6,1,4.4,6.0,0.6)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.2m/total 5.4m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
