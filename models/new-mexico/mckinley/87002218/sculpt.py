#!/usr/bin/env python3
"""Drake Hotel (87002218), 216 E. Sixty-sixth Ave., Gallup.
Evidence: 1919 two-story Decorative Brick blond brick, flat roof, concrete-capped pedimented parapet, stepped cornice/dentils, 1/1 windows segmental arches dark highlights concrete lug sills, north entry arched transom/sidelites, corner entrance. Photo viewed.
MATCH: score 90.0 point-in-footprint, 825m2. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 23m at 20deg, v depth 32m, front facade at +v, centre offset (2.3,-3.5).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="87002218"; NAME='Drake Hotel'; GERS="9ca2dd4f-968c-4e18-81d0-b3b30713af95"
ANG=20; EAVE=9.0; TOTAL=10.4; W=23; D=32; CU=2.3; CV=-3.5
WALL=[0.84, 0.69, 0.47, 1]; ROOF=[0.3, 0.28, 0.26, 1]; ACCENT=[0.16, 0.13, 0.11, 1]; TEXTURE='brick'
ANCHOR=(-108.73943698,35.52878438)
FOOTPRINTS=[
 {'gersId': '9ca2dd4f-968c-4e18-81d0-b3b30713af95', 'version': 2, 'outline': [[-108.7396245, 35.5288977], [-108.7394857, 35.5285984], [-108.7392494, 35.5286711], [-108.7393883, 35.5289703], [-108.7396245, 35.5288977]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000500000081b4ff01562f5bc0fe367aebb2c341400557d4bb532f5bc0e55bc41ca9c341409c25b7dc4f2f5bc0906b9e7eabc34140e2e24d23522f5bc014877d4cb5c3414081b4ff01562f5bc0fe367aebb2c34140',-108.73943698,35.52878438)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=CU-W/2,CU+W/2,CV-D/2,CV+D/2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    # Stage 6 fix round (see README); stage 5: (judge HELD): triangular pedimented parapet replacing flat slab, dentil stepped cornice, larger/fewer arch windows with lug sills, corner entrance, dark storefronts, party-wall rows removed
    s=UVSculptor(PTS,T,_th)
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.box(U0-0.15,U1+0.15,V0-0.15,V1+0.15,EAVE,TOTAL-0.45,mat='trim')  # concrete-capped parapet
    s.band(U0,U1,V0,V1,EAVE-0.5,EAVE-0.12,mat='trim',off=0.13)  # stepped cornice
    for i in range(16):
        u=U0+0.7+i*(W-1.4)/15; s.box(u-0.17,u+0.17,V1-0.02,V1+0.3,EAVE-0.92,EAVE-0.52,mat='trim')  # dentils
    # TRIANGULAR pedimented parapet centre (gable prism, not flat slab)
    s.roof_gable(CU-5.2,CU+5.2,V1-0.55,V1+0.35,TOTAL-0.45,TOTAL+1.5,axis='v',over=0.12,mat='trim',gable='wall')  # taller pediment
    s.box(CU-4.9,CU+4.9,V1-0.2,V1+0.42,TOTAL-0.72,TOTAL-0.42,mat='trim')
    # larger, fewer segmental-arch upper windows with concrete lug sills
    for t in (0.13,0.31,0.5,0.69,0.87):
        s.win(F,t,1.35,5.35,7.85,'arch')
        u=U0+W*t; s.box(u-0.85,u+0.85,V1,V1+0.22,5.08,5.32,mat='trim')
    # side arches removed (invented); corner entrance only on side
    # storefronts dark glass + corner entrance with arched transom/sidelites
    for t in (0.2,0.42,0.64): s.win(F,t,3.2,0.5,3.35,'rect')
    s.win(F,0.9,1.8,0.12,3.15,'door'); s.win(F,0.9,1.8,3.28,3.95,'arch')
    s.win(Rt,0.08,1.6,0.12,3.0,'door')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 9.0m/total 10.4m from nomination form + photo proportion; Overture height not relied on.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=6,wall_color_from_stage=6))  # stage 6: light texture + wall baseColorFactor
if __name__=="__main__":
    main()
