#!/usr/bin/env python3
"""Kurtz-Van Sicklin House (82000376), 439 W. 3rd. St., Weiser, Idaho.
Evidence read/viewed: One-and-a-half-story frame house veneered red brick below/shaped shingles above, SE corner Third/West Main; broad angular wraparound porch from NW front across front and down east side (low brick walls, stone foundation), hip-and-ridge main block with shallow gabled outsets/dormers all elevations, front outset square above/beveled parlor bay below, west bay balcony, east beveled bay, upper story flares, elongated roof over east elevation with short second-story windows, triangular apex lights, two-story porch addition SW. Separate hip-roofed brick garage right rear not modelled. Photos from northeast and northwest.
MATCH: Chosen candidate 0 score 36.0 (>=34) dist 4.0m area 212.8m2, margin only 3.3 over candidate 1 (223.5m2) so flagged close; candidate 2 (48.8m2) is garage-scale, rejected as house. No duplicate GERS (candidate 3 is Varian house).
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at -112deg (front facade at low v), v inward.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="82000376"; NAME='Kurtz-Van Sicklin House'; GERS="90edd979-3848-4299-aba2-7d29f215a376"
ANG=-112; EAVE=5.6; TOTAL=8.8
WALL=[0.52, 0.26, 0.19, 1]; ROOF=[0.32, 0.29, 0.26, 1]; ACCENT=[0.10, 0.14, 0.18, 1]; TEXTURE="brick"
ANCHOR=(-116.973304813,44.247048250)
FOOTPRINTS=[
 {'gersId': '90edd979-3848-4299-aba2-7d29f215a376', 'version': 2, 'outline': [[-116.9732734, 44.2469921], [-116.9732674, 44.2470027], [-116.973249, 44.2469973], [-116.9731756, 44.2471275], [-116.9733268, 44.2471712], [-116.9734001, 44.247041], [-116.9733701, 44.2470324], [-116.9733761, 44.2470218], [-116.9732734, 44.2469921]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000900000045c4831c4a3e5dc068efe76f9d1f4640d45059034a3e5dc00943d3c89d1f464057772cb6493e5dc0a3d9869b9d1f4640f9d04f82483e5dc09b38b9dfa11f464080947dfc4a3e5dc0ac414e4ea31f464015dbee2f4c3e5dc0b5e21b0a9f1f4640df991ab24b3e5dc0b586f7c19e1f4640500d45cb4b3e5dc014330c699e1f464045c4831c4a3e5dc068efe76f9d1f4640",-116.973304813,44.247048250)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-11.0,3.6,-5.0,6.3,0,3.3,mat='wall')  # red brick below
    s.walls(-11.0,3.6,-5.0,6.3,3.3,5.6,mat='roof')  # shaped shingles above
    s.roof_hip(-11.0,3.6,-5.0,6.3,5.6,8.8,4.0,over=0.35)
    s.box(-12.0,4.8,-6.7,-5.0,0,0.6,mat='trim')
    s.roof_hip(-12.0,4.8,-6.7,-5.0,3.2,4.05,1.1,over=0.22)
    s.column(-11.70,-6.45,0.6,3.2,0.13)
    s.column(-9.00,-6.45,0.6,3.2,0.13)
    s.column(-6.30,-6.45,0.6,3.2,0.13)
    s.column(-3.60,-6.45,0.6,3.2,0.13)
    s.column(-0.90,-6.45,0.6,3.2,0.13)
    s.column(1.80,-6.45,0.6,3.2,0.13)
    s.column(4.50,-6.45,0.6,3.2,0.13)
    s.box(3.6,4.8,-6.7,4.6,0,0.6,mat='trim')
    s.roof_hip(3.6,4.8,-6.7,4.6,3.2,4.05,1.1,over=0.22)
    s.column(4.55,-6.40,0.6,3.2,0.13)
    s.column(4.55,-3.73,0.6,3.2,0.13)
    s.column(4.55,-1.05,0.6,3.2,0.13)
    s.column(4.55,1.62,0.6,3.2,0.13)
    s.column(4.55,4.30,0.6,3.2,0.13)
    s.walls(-8.5,-3.5,-6.2,-3.0,0,3.3,mat='wall'); s.walls(-8.5,-3.5,-6.2,-3.0,3.3,5.6,mat='roof')
    s.roof_gable(-8.5,-3.5,-6.2,-3.0,5.6,7.8,axis='v',over=0.35)
    s.walls(-12.0,-8.0,-2.0,3.0,0,3.3,mat='wall'); s.walls(-12.0,-8.0,-2.0,3.0,3.3,5.6,mat='roof')
    s.roof_gable(-12.0,-8.0,-2.0,3.0,5.6,7.6,axis='u',over=0.35)
    s.win(((-11.0,-5.0),(3.6,-5.0)),0.685,1.1,0.6,2.8,'door')
    s.win(((-11.0,-5.0),(3.6,-5.0)),0.342,2.0,1.0,2.8,'rect')
    s.win(((-11.0,-5.0),(3.6,-5.0)),0.877,1.2,1.0,2.8,'rect')
    s.win(((-11.0,-5.0),(3.6,-5.0)),0.342,1.1,3.8,5.3,'rect')
    s.win(((-11.0,-5.0),(3.6,-5.0)),0.788,1.1,3.8,5.3,'rect')
    s.win(((3.6,-5.0),(3.6,6.3)),0.354,1.6,1.0,2.8,'rect')
    s.win(((3.6,-5.0),(3.6,6.3)),0.664,1.0,3.9,5.0,'rect')
    s.win(((-11.0,6.3),(-11.0,-5.0)),0.442,1.2,1.0,2.8,'rect')
    s.win(((-11.0,6.3),(-11.0,-5.0)),0.442,1.0,3.8,5.3,'rect')
    s.band(-11.0,3.6,-5.0,6.3,3.3,3.55)
    s.dormer(1.5,-4.2,'S',5.3,w=1.9,h=1.7,depth=1.6)
    s.dormer(-4.0,5.5,'N',5.3,w=1.9,h=1.7,depth=1.6)
    s.chimney(-2.0,3.0,6.5,9.4,0.8,mat='wall')
    s.steps(((-12.0,-6.7),(4.8,-6.7)),0.655,w=2.2,top=0.6,n=4)
    # stage-5 judge fix
    s.band(-11.0,3.6,-5.0,6.3,3.3,3.85,mat='roof',off=0.2)  # flared shingle upper storey
    s.prism([(3.6,-1.5),(4.7,-0.6),(4.7,1.8),(3.6,2.7)],0,3.3,mat='wall')  # east beveled bay
    s.win(((4.7,-0.6),(4.7,1.8)),0.5,1.4,1.0,2.8,'rect')
    s.prism([(-8.5,-6.2),(-7.6,-7.0),(-4.4,-7.0),(-3.5,-6.2)],0,3.3,mat='wall')  # beveled parlor bay
    s.win(((-7.6,-7.0),(-4.4,-7.0)),0.5,1.8,1.0,2.8,'rect')
    for tt in (0.14,0.52,0.68,0.93): s.win(((-11.0,-5.0),(3.6,-5.0)),tt,0.95,3.85,5.3,'rect')
    for tt in (0.18,0.5,0.82):
        s.win(((3.6,-5.0),(3.6,6.3)),tt,0.9,3.9,5.0,'rect')  # short east second-storey sash
        s.win(((-11.0,6.3),(3.6,6.3)),tt,1.0,3.85,5.3,'rect'); s.win(((-11.0,6.3),(3.6,6.3)),tt,1.05,1.0,2.8,'rect')
    s.win(((-12.0,-2.0),(-12.0,3.0)),0.5,1.0,3.85,5.3,'rect')
    s.box(-12.0,-1.0,-6.85,-6.6,0.6,1.15,mat='wall'); s.box(0.2,4.8,-6.85,-6.6,0.6,1.15,mat='wall')  # low brick porch walls
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.6m/total 8.8m from nomination form, documented dimensions and photo proportion.",photo_credit='NRHP nomination Photos PDF')
def main():
    res=write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5)
    (HERE/"rounds").mkdir(exist_ok=True); (HERE/"rounds/stage-5.gltf").write_bytes((HERE/"candidate.gltf").read_bytes())
    print(REF,res)
if __name__=="__main__":
    main()
