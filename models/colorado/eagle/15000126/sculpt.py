#!/usr/bin/env python3
"""Upper Brush Creek School (15000126), Between Coulter Meadow & W. Brush Cr. Rds., Eagle.
Evidence (text-only (Photos PDF not digitized)): 1915 one-story wood-frame school rectangular front-gabled overhanging eaves, 15x30ft, native red sandstone foundation, horizontal siding white with green trim, wood shake roof, projecting front-gable full-width porch ~8ft deep 2ft lower than main gable on four square columns, centered east door 3'4x6'10, north/south long sides three evenly spaced 2'4x5'4 one-over-one windows each, west side no fenestration, chimney/stovepipe at west ridge. Photos PDF not digitized.
MATCH: score37.5 dist2.5m margin29.3; footprint 10.8x6.2m vs text 9.1x4.6m+porch, oversize flagged.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u=10.8m at 174.8deg, v=6.2m, front at +v unless noted in build.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="15000126"; NAME='Upper Brush Creek School'; GERS="36e14e5b-e0ec-4604-a61a-cf48be6102ad"
ANG=174.8; EAVE=3.1; TOTAL=4.9; W=10.8; D=6.2
WALL=[0.88, 0.86, 0.8, 1]; ROOF=[0.4, 0.32, 0.24, 1]; ACCENT=[0.2, 0.35, 0.25, 1]; TEXTURE="wood"
ANCHOR=(-106.7536632,39.539114850000004)
FOOTPRINTS=[
 {'gersId': '36e14e5b-e0ec-4604-a61a-cf48be6102ad', 'version': 2, 'outline': [[-106.7535972, 39.5391384], [-106.7537226, 39.5391472], [-106.7537292, 39.5390913], [-106.7536038, 39.5390825], [-106.7535972, 39.5391384]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000dc16c0ef3ab05ac04602b27c02c543406450b7fd3cb05ac070dd83c602c54340930266193db05ac0718797f100c543400bc96e0b3bb05ac047acc5a700c54340dc16c0ef3ab05ac04602b27c02c54340",-106.7536632,39.539114850000004)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-W2+1.8,W2,-D2,D2,0,EAVE)
    s.roof_gable(-W2+1.8,W2,-D2,D2,EAVE,TOTAL,axis='u',over=0.45)
    #STAGE2
    for t in (0.25,0.5,0.75):
        s.win(((-W2+1.8,D2),(W2,D2)),t,0.75,1.0,2.65)
        s.win(((W2,-D2),(-W2+1.8,-D2)),t,0.75,1.0,2.65)
    s.win(((-W2+1.8,-D2),(-W2+1.8,D2)),0.5,1.05,0.15,2.25,'door')
    #STAGE3
    s.box(-W2,-W2+1.8,-D2,D2,0.25,0.45,mat='trim')
    s.roof_gable(-W2,-W2+1.8,-D2,D2,2.7,4.15,axis='u',over=0.3)
    for v in (-D2+0.25,-D2/3,D2/3,D2-0.25): s.column(-W2+0.25,v,0.45,2.7,0.13,mat='trim')
    s.chimney(W2-0.7,0,4.2,5.5,0.55,mat='accent')
    s.band(-W2+1.8,W2,-D2,D2,0,0.45,mat='accent',off=0.08)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 3.1/total 4.9m inferred one-story school; Overture height 3.36m is eave-ish not ridge.',photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
