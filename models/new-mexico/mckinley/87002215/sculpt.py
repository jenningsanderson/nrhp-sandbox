#!/usr/bin/env python3
"""Rex Hotel (87002215), 300 W. Sixty-sixth, Gallup.
Evidence: 1910 two-story Stone Commercial sandstone, hipped roof behind brick cornice, dentil stone cornice, seven upper windows east, two north + one over NE diagonal corner entrance, storefronts north, arched doorway south-east side, chimneys. Photo viewed.
MATCH: score 36.2 nearest 3.8m, now 'Gallup History Museum'; narrow 231m2 footprint fits corner hotel (7 windows east side, 2 north). Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 8.5m at 20deg, v depth 30m, front facade at +v, centre offset (-0.6,-3.2).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="87002215"; NAME='Rex Hotel'; GERS="e7ffeedc-7789-41f0-9b4c-60d6a038fb10"
ANG=20; EAVE=8.0; TOTAL=10.6; W=8.5; D=30; CU=-0.6; CV=-3.2
WALL=[0.64, 0.5, 0.36, 1]; ROOF=[0.28, 0.26, 0.25, 1]; ACCENT=[0.18, 0.13, 0.1, 1]; TEXTURE='stone'
ANCHOR=(-108.74441835,35.5272916)
FOOTPRINTS=[
 {'gersId': 'e7ffeedc-7789-41f0-9b4c-60d6a038fb10', 'version': 1, 'outline': [[-108.7444497, 35.5274397], [-108.7445211, 35.5274164], [-108.744387, 35.5271435], [-108.7443156, 35.5271668], [-108.7444497, 35.5274397]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000500000017c15a10a52f5bc0580ee32483c34140a5ebd33ba62f5bc0e1af6e6182c3414053245f09a42f5bc045662e7079c34140c4f9e5dda22f5bc0bcc4a2337ac3414017c15a10a52f5bc0580ee32483c34140',-108.74441835,35.5272916)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=CU-W/2,CU+W/2,CV-D/2,CV+D/2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    # Stage 6 fix round (see README); stage 5: (judge HELD): hip roof lowered/set back behind parapet with dentil cornice, diagonal chamfered corner entrance with window over, darker stone, seven east windows kept/one party side blank
    s=UVSculptor(PTS,T,_th)
    # chamfered NE corner; hipped roof LOW behind brick cornice/parapet
    s.prism([(U0,V0),(U1,V0),(U1,V1-3.0),(U1-3.0,V1),(U0,V1)],0,8.7,mat='wall')
    s.band(U0,U1,V0,V1,8.05,9.05,mat='wall',off=0.12)  # parapet hiding hip
    s.band(U0,U1,V0,V1,7.72,8.05,mat='trim',off=0.14)  # dentil stone cornice band
    for i in range(14):
        v=V0+1.2+i*(D-2.4)/13; s.box(U1-0.02,U1+0.3,v-0.16,v+0.16,7.35,7.72,mat='trim')
    s.roof_hip(U0+0.9,U1-0.9,V0+0.9,V1-0.9,8.35,9.3,2.2,over=0.05)  # hip lowered/set back behind parapet
    # diagonal corner entrance + window over it
    s.win(((U1,V1-3.0),(U1-3.0,V1)),0.5,1.7,0.12,3.1,'door')
    s.win(((U1,V1-3.0),(U1-3.0,V1)),0.5,1.05,5.0,7.1,'rect')
    for t in (0.22,0.62): s.win(F,t,1.05,5.0,7.1,'rect')  # two north upper
    s.win(F,0.4,2.6,0.5,3.25,'rect')  # north storefront
    for t in (0.1,0.24,0.38,0.52,0.66,0.8,0.93): s.win(Rt,t,0.95,5.0,7.1,'rect')  # seven east upper
    for t in (0.24,0.52,0.8): s.win(Rt,t,1.0,1.0,3.1,'rect')
    s.win(Rt,0.93,1.2,0.12,3.0,'arch')  # arched SE doorway
    s.chimney(CU,CV-6,9.2,11.0,0.8,mat='wall'); s.chimney(CU,CV+6,9.2,11.0,0.8,mat='wall')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.0m/total 10.6m from nomination form + photo proportion; Overture height not relied on.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=6,wall_color_from_stage=6))  # stage 6: light texture + wall baseColorFactor
if __name__=="__main__":
    main()
