#!/usr/bin/env python3
"""Cotton, C. N., Warehouse (87002226), 101 N. Third St., Gallup.
Evidence: 1880s adobe warehouse long rectangular pitched corrugated-metal roof, truncated hipped-glass skylights at ridge, east brick facade (1963) obscuring adobe storefront, Manuelito statue over entrance, sandstone foundation, two south loading docks, stretches west parallel to tracks. Photo viewed.
MATCH: score 90.0 point-in-footprint 'Cash Cow Homestore' but footprint merged (3604m2); warehouse portion modelled along tracks, flagged. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 20m at -70deg, v depth 80m, front facade at +v, centre offset (-2,-2).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="87002226"; NAME='Cotton, C. N., Warehouse'; GERS="d21a3468-2fb7-4aa5-9951-47d1d57462e8"
ANG=-70; EAVE=7.0; TOTAL=11.0; W=20; D=80; CU=-2; CV=-2
WALL=[0.8, 0.64, 0.46, 1]; ROOF=[0.55, 0.57, 0.58, 1]; ACCENT=[0.38, 0.22, 0.16, 1]; TEXTURE='stucco'
ANCHOR=(-108.74533866,35.52783242)
FOOTPRINTS=[
 {'gersId': 'd21a3468-2fb7-4aa5-9951-47d1d57462e8', 'version': 2, 'outline': [[-108.7449541, 35.5281834], [-108.7460927, 35.5278441], [-108.7459782, 35.5275895], [-108.7453801, 35.5277675], [-108.7453475, 35.5276984], [-108.7450451, 35.5277887], [-108.7450721, 35.5278592], [-108.7448395, 35.5279286], [-108.7449541, 35.5281834]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('010300000001000000090000005a21f653ad2f5bc022a57e839bc34140339298fbbf2f5bc07b713d6590c34140da21591bbe2f5bc0431b800d88c34140b625bc4eb42f5bc02332ace28dc34140f12900c6b32f5bc06513059f8bc34140e2a2a4d1ae2f5bc064d982948ec341405faae342af2f5bc04572e8e390c3414037514b73ab2f5bc0c1cf132a93c341405a21f653ad2f5bc022a57e839bc34140',-108.74533866,35.52783242)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=CU-W/2,CU+W/2,CV-D/2,CV+D/2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    # Stage 6 fix round (see README); stage 5: (judge HELD): east brick facade panel with stepped parapet, Manuelito statue as plinth/robed figure/head over entrance, hipped-glass skylights, loading platform/canopy, larger windows, sandstone foundation
    s=UVSculptor(PTS,T,_th)
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_gable(U0,U1,V0,V1,EAVE,TOTAL,axis='v',over=0.4)
    # EAST brick facade (1963) distinguished: brick panel + parapet step + entrance
    s.box(U0-0.1,U1+0.1,V1-0.55,V1+0.12,0,8.3,mat='accent')  # 1963 brick facade, brick-red accent
    s.box(CU-3.2,CU+3.2,V1-0.55,V1+0.12,8.3,9.1,mat='accent')
    for t in (0.18,0.82): s.win(F,t,1.3,1.6,4.4,'arch')
    s.win(F,0.5,2.2,0.12,3.6,'door')
    # Manuelito statue: plinth, robed figure (tapered cyl), shoulders, head, over entrance
    s.box(CU-0.85,CU+0.85,V1+0.25,V1+1.25,3.85,4.35,mat='trim')
    s.cyl(CU,V1+0.75,0.58,4.35,6.6,mat='trim',seg=10)  # enlarged robed figure, pale stone vs brick
    s.box(CU-0.85,CU+0.85,V1+0.35,V1+1.15,6.15,6.75,mat='trim')  # shoulders
    s.cyl(CU,V1+0.75,0.36,6.75,7.55,mat='trim',seg=10)  # head
    s.box(CU+0.55,CU+1.25,V1+0.6,V1+0.9,5.9,6.2,mat='trim')  # arm
    # truncated hipped-glass skylights at ridge
    for i in range(6):
        v=V0+8+i*12; s.pyramid(CU,v,1.25,1.65,10.55,11.65,mat='accent')
        s.box(CU-1.3,CU+1.3,v-1.7,v+1.7,10.35,10.58,mat='trim')
    # south loading docks: platform, canopy, large doors; larger sparse windows
    for t in (0.35,0.65):
        s.win(Lf,t,3.6,0.85,4.1,'door')
    s.box(U0-1.7,U0,V0+18,V1-18,0,0.85,mat='trim')
    s.roof_shed_u(U0-1.9,U0,V0+18,V1-18,4.65,5.15,over=0.08,mat='roof')
    for t in (0.14,0.5,0.86): s.win(Lf,t,1.25,1.7,4.3,'rect')
    for t in (0.25,0.55,0.85): s.win(Rt,t,1.1,1.9,4.2,'rect')
    s.band(U0,U1,V0,V1,0,0.95,mat='trim',off=0.09)  # sandstone foundation
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.0m/total 11.0m from nomination form + photo proportion; Overture height not relied on.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=6,wall_color_from_stage=6))  # stage 6: light texture + wall baseColorFactor
if __name__=="__main__":
    main()
