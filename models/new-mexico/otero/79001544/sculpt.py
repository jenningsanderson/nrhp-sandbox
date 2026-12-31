#!/usr/bin/env python3
"""La Luz Pottery Factory (79001544), 2 mi. (3.2 km) E of La Luz, La Luz.
Evidence: La Luz Pottery Factory complex (1929-42): stone/adobe/frame residences, kiln with 20ft cylindrical tile chimney, warehouse, drying room; first residence one-story rectangular field stone, clay-tile gable roof, pot chimney, stuccoed west wall painted 'La Luz Pottery'. Photos 1-2 viewed.
MATCH: nearest 18.9m (score 21.1) on La Luz Canyon complex; assumptive - which complex building the footprint is, is unverified; model is the stone residence in Photo 2. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 17m at 180deg, v depth 12m, front facade at +v, centre offset (-3.2,-1.5).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="79001544"; NAME='La Luz Pottery Factory'; GERS="a7ed842c-2390-45f1-953b-e5385c853b97"
ANG=180; EAVE=3.4; TOTAL=6.4; W=17; D=12; CU=-3.2; CV=-1.5
WALL=[0.48, 0.41, 0.33, 1]; ROOF=[0.58, 0.33, 0.22, 1]; ACCENT=[0.2, 0.13, 0.09, 1]; TEXTURE='stone'
ANCHOR=(-105.90302248,32.9792673)
FOOTPRINTS=[
 {'gersId': 'a7ed842c-2390-45f1-953b-e5385c853b97', 'version': 3, 'outline': [[-105.9030639, 32.9792014], [-105.9029014, 32.9792539], [-105.9029414, 32.9793411], [-105.9030792, 32.9792966], [-105.9030621, 32.9792594], [-105.9030869, 32.9792514], [-105.9030639, 32.9792014]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000007000000b02c87cccb795ac04599b278567d4040cf20f422c9795ac0807d1931587d404016cdb9cac9795ac07810960c5b7d4040a96cb30ccc795ac0c00a4b97597d40407470fac4cb795ac079a63c5f587d40408c3cff2ccc795ac0f7c7201c587d4040b02c87cccb795ac04599b278567d4040',-105.90302248,32.9792673)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=CU-W/2,CU+W/2,CV-D/2,CV+D/2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    # Stage 6 fix round (see README); stage 5: (judge HELD): sign moved to west gable end as stucco panel with letter bars, kiln+20ft tile chimney and low warehouse added for complex, sliding door/porch, darker stone, steeper tile gable
    s=UVSculptor(PTS,T,_th)
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_gable(U0,U1,V0,V1,EAVE,TOTAL,axis='u',over=0.4)
    # painted sign on WEST GABLE END (Photo 3), stucco panel + letter bars, not long wall
    s.box(U0-0.16,U0+0.02,CV-3.4,CV+3.4,1.05,3.35,mat='trim')
    for i in range(5): s.box(U0-0.24,U0-0.16,CV-2.6+i*1.15,CV-1.95+i*1.15,2.15,2.95,mat='accent')  # single painted-letter row, not window grid
    s.box(U0-0.24,U0-0.16,CV-2.9,CV+2.9,1.75,1.92,mat='accent')  # painted underline
    # stone long side: sliding door + sparse windows; small porch at east end
    s.win(F,0.32,2.2,0.12,2.7,'door')
    for t in (0.58,0.78,0.93): s.win(F,t,0.95,1.05,2.45,'rect')
    s.win(Rt,0.5,0.95,1.05,2.45,'rect')
    s.box(U1-4.2,U1,V1,V1+1.9,2.75,2.98,mat='roof')
    for u in (U1-3.9,U1-0.3): s.column(u,V1+1.7,0,2.75,0.09,mat='accent')
    s.cyl(U1-2.2,CV,0.34,4.6,6.5,mat='accent')  # pot chimney
    # complex context: kiln + 20ft tile chimney + low warehouse behind residence
    s.cyl(U0+3.5,V0-5.5,1.35,0,2.9,mat='wall')
    s.cyl(U0+3.5,V0-5.5,0.46,2.9,8.9,mat='roof')  # cylindrical tile chimney (~20ft above kiln)
    s.walls(CU+1,U1+2,V0-8.5,V0-3.5,0,3.1); s.roof_gable(CU+1,U1+2,V0-8.5,V0-3.5,3.1,4.7,axis='u',over=0.3)
    s.win(((CU+1,V0-3.5),(U1+2,V0-3.5)),0.3,2.4,0.12,2.6,'door')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.4m/total 5.6m from nomination form + photo proportion; Overture height not relied on.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=6,wall_color_from_stage=6))  # stage 6: light texture + wall baseColorFactor
if __name__=="__main__":
    main()
