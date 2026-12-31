#!/usr/bin/env python3
"""Wildhack's Grocery Store-Post Office (85001059), 510 Main St., Frisco.
Evidence (text+photos): One-story frame vernacular store/post office with 2.5-story frame addition, original 14x14ft cabin encased, 1.5-story west wing fish-scale gable shingles, false front one-story section, 1920s east 2.5-story addition front flush double door transom sidelight windows two second windows single gable window, metal sheathing walls/roofs, two chimneys. Photo 1 viewed: tall gabled addition left double door/two upper/gable window, lower false-front/metal-roof store right stone chimney.
MATCH: score14.4 dist25.6m nearest, footprint 92m2 9.6x9.5m; assumptive nearest flagged, footprint likely only part of complex (photo wider), identity held.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u=9.6m at -166.2deg, v=9.5m, front at +v unless noted in build.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="85001059"; NAME="Wildhack's Grocery Store-Post Office"; GERS="25e8064c-8c16-4333-8184-890750cf9ced"
ANG=-166.2; EAVE=6.4; TOTAL=8.8; W=9.6; D=9.5
WALL=[0.45, 0.42, 0.4, 1]; ROOF=[0.38, 0.36, 0.35, 1]; ACCENT=[0.88, 0.85, 0.78, 1]; TEXTURE="wood"
ANCHOR=(-106.09572595,39.575948175)
FOOTPRINTS=[
 {'gersId': '25e8064c-8c16-4333-8184-890750cf9ced', 'version': 4, 'outline': [[-106.095685, 39.5760004], [-106.0957937, 39.5759797], [-106.0957669, 39.575896], [-106.0956582, 39.5759166], [-106.095685, 39.5760004]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000f06dfab31f865ac0d03d9061bac943406c2ae67b21865ac07754ebb3b9c9434084e27d0b21865ac0d8f2caf5b6c94340082692431f865ac09c1c99a2b7c94340f06dfab31f865ac0d03d9061bac94340",-106.09572595,39.575948175)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-W2,-0.6,-D2,D2,0,EAVE)
    s.roof_gable(-W2,-0.6,-D2,D2,EAVE,TOTAL,axis='v',over=0.4)
    s.walls(-0.6,W2,-D2+0.8,D2-0.8,0,3.4,mat='wall')
    s.roof_shed_v(-0.6,W2,-D2+0.8,D2-0.8,4.4,3.4,over=0.3)
    #STAGE2
    s.win(((-W2,D2),(-0.6,D2)),0.5,1.5,0.2,2.9,'door')
    s.win(((-W2,D2),(-0.6,D2)),0.18,0.95,0.9,2.8); s.win(((-W2,D2),(-0.6,D2)),0.82,0.95,0.9,2.8)
    s.win(((-W2,D2),(-0.6,D2)),0.3,0.95,4.3,6.0); s.win(((-W2,D2),(-0.6,D2)),0.7,0.95,4.3,6.0)
    s.win(((-W2,D2),(-0.6,D2)),0.5,0.85,7.0,8.2)
    s.win(((-0.6,D2-0.8),(W2,D2-0.8)),0.3,1.1,1.0,2.7); s.win(((-0.6,D2-0.8),(W2,D2-0.8)),0.75,1.05,0.2,2.7,'door')
    #STAGE3
    s.box(-0.6,W2,D2-1.0,D2-0.65,3.4,4.55,mat='wall')
    s.chimney(-3.4,-1.5,7.8,9.7,0.7,mat='accent'); s.chimney(2.2,0.5,3.8,5.8,0.85,mat='accent')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Tall addition eave 6.4/total 8.8m, store 3.4m; Overture 2.89m store eave only.',photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
