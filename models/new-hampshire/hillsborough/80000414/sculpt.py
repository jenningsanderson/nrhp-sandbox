#!/usr/bin/env python3
"""Parker's Store (80000414), W of Goffstown on NH 114, Goffstown.
Evidence read/viewed: NPS nomination Section 7 text + Photos PDF (cache-hillsborough-3). Rectangular 36x43ft two-story+attic store, moderate gable, SW gable facade to North Mast Rd, one-story open porch full front slightly-pitched hip on four cylindrical Doric columns, three asymmetrical bays door/door/large 8/8, three 12/8 above, small 12/8 gable, side 8/8 and doubled/single 12/8, louvered shutters, white clapboard watertable/cornerboards, boxed cornice returns, granite foundation, metal standing-seam roof, two brick chimneys; flanked one-story gabled sheds perpendicular (SE two-bay rolling door, west four open bays). Photos facade+sheds, facade+SE side.
MATCH: confident: score40 dist0 area401 point-in-footprint incl sheds; main 11x13.1m from stated 36x43ft. GERS 4d20ee3e-b8bd-46e2-8252-16f1381214ea v2 score40.0 dist0.0m area400.8m2, Overture 2026-12-16.0. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u at -25.2deg from east, dimensions explicit in build(). No procedural generator.
Heights eave 6.5m total 9.5m from nomination form/photo proportion.
"""
import math, sys
from pathlib import Path
REF="80000414"; NAME="Parker's Store"; GERS="4d20ee3e-b8bd-46e2-8252-16f1381214ea"
ANG=-25.2; EAVE=6.5; TOTAL=9.5
WALL=[0.94, 0.92, 0.88, 1]; ROOF=[0.48, 0.5, 0.52, 1]; ACCENT=[0.18, 0.22, 0.2, 1]; TEXTURE="clapboard"
ANCHOR=(-71.62794157142856, 43.02633864285714)
FOOTPRINTS=[{'gersId': '4d20ee3e-b8bd-46e2-8252-16f1381214ea', 'version': 2, 'outline': [[-71.627821, 43.026331], [-71.627783, 43.026366], [-71.627925, 43.026447], [-71.627977, 43.026398], [-71.627957, 43.026387], [-71.627985, 43.02636], [-71.628107, 43.02643], [-71.628154, 43.026385], [-71.628033, 43.026316], [-71.628069, 43.026282], [-71.62795, 43.026214], [-71.627872, 43.026288], [-71.627798, 43.026246], [-71.627751, 43.026291], [-71.627821, 43.026331]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000f0000007daf21382ee851c07cef6fd05e834540067fbf982de851c0f9dc09f65f834540d0d556ec2fe851c0e509849d62834540f96871c630e851c00457790261834540d5928e7230e851c0100533a6608345403a58ffe730e851c016f6b4c35f834540e0d8b3e732e851c00fd1e80e6283454080b6d5ac33e851c06f0d6c9560834540c3f352b131e851c047ae9b525e83454069a8514832e851c09b3c65355d8345407c61325530e851c04359f8fa5a834540be840a0e2fe851c07d23ba675d834540a19fa9d72de851c04ed367075c83454001c287122de851c0ee96e4805d8345407daf21382ee851c07cef6fd05e834540",-71.62794157142856,43.02633864285714)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-5.5,5.5,-11,2.1,0,6.5); s.roof_gable(-5.5,5.5,-11,2.1,6.5,9.5,axis='v',over=0.35)
    s.walls(-17,-5.5,-4,3.4,0,3.5); s.roof_gable(-17,-5.5,-4,3.4,3.5,5.2,axis='u',over=0.3)
    s.walls(5.5,15,-4,7,0,3.8); s.roof_gable(5.5,15,-4,7,3.8,5.9,axis='u',over=0.3)

    F=((-5.5,-11),(5.5,-11))
    s.win(F,0.18,1.05,0.3,2.7,'door'); s.win(F,0.48,1.05,0.3,2.7,'door'); s.win(F,0.82,1.35,0.9,3.0)
    for t in (0.18,0.48,0.82): s.win(F,t,0.95,3.9,6.0)
    s.win(F,0.5,0.8,7.0,8.5)
    for v in (-7,-3):
        s.win(((5.5,-11),(5.5,2.1)),(v+11)/13.1,1.05,0.9,3.0)
        s.win(((-5.5,2.1),(-5.5,-11)),(2.1-v)/13.1,1.05,0.9,3.0)
    s.win(((5.5,-11),(5.5,2.1)),0.18,1.5,3.9,6.0); s.win(((5.5,-11),(5.5,2.1)),0.82,0.95,3.9,6.0)
    s.win(((-5.5,2.1),(-5.5,-11)),0.18,0.95,3.9,6.0); s.win(((-5.5,2.1),(-5.5,-11)),0.82,1.5,3.9,6.0)
    s.win(((15,7),(15,-4)),0.5,0.9,1.0,2.6)
    s.win(((-17,-4),(-5.5,-4)),0.25,2.2,0.2,2.9,'door'); s.win(((-17,-4),(-5.5,-4)),0.65,1.6,1.2,2.4)
    s.win(((5.5,-4),(15,-4)),0.55,2.4,0.2,3.0,'door')

    for u in (-5,-1.7,1.7,5): s.column(u,-12.7,0.25,3.55,0.17)
    s.roof_hip(-5.7,5.7,-13.0,-11,3.55,4.15,1.2,over=0.25)
    s.box(-5.7,5.7,-13.0,-11,0,0.28,mat='accent')
    s.band(-5.5,5.5,-11,2.1,6.15,6.5,mat='trim',off=0.1)
    s.chimney(-3.8,-9.5,7.5,10.3,0.65,mat='accent'); s.chimney(2.5,1.2,6.5,9.3,0.65,mat='accent')
    s.box(1.8,5.4,-11.25,-11.05,0.55,0.8,mat='accent')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.5m/total 9.5m from nomination form + photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
