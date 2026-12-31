#!/usr/bin/env python3
"""Soliz--Baca House (88000518), SE of NM 61 and S of Eby Ranch Rd., Dwyer.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF. L-shaped stuccoed adobe, corrugated metal gable roofs, 2/2 double-hung, single door, porch in the L; stone/adobe outbuilding + former school garage separate (not modelled). Photo 67 viewed.
MATCH: Nearest 9.4m score 30.6 assumptive; clear nearest, 174m2 fits L house. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 16m at 45deg, v depth 12m, front facade at +v.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="88000518"; NAME='Soliz--Baca House'; GERS="8a5966b8-283d-4f6d-af7c-ea5a0d6eef68"
ANG=45; EAVE=3.4; TOTAL=4.55; W=16; D=12; CU=0; CV=0
WALL=[0.9, 0.84, 0.74, 1]; ROOF=[0.44, 0.42, 0.4, 1]; ACCENT=[0.34, 0.26, 0.18, 1]; TEXTURE='stucco'
ANCHOR=(-107.87145681, 32.62442896)
FOOTPRINTS=[
 {'gersId': '8a5966b8-283d-4f6d-af7c-ea5a0d6eef68', 'version': 4, 'outline': [[-107.8714668, 32.6243637], [-107.8714139, 32.6244117], [-107.8713967, 32.6243981], [-107.8713439, 32.6244459], [-107.8714547, 32.6245327], [-107.8715242, 32.6244697], [-107.8715041, 32.6244539], [-107.8715402, 32.6244212], [-107.8714668, 32.6243637]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('010300000001000000090000002f63af1cc6f75ac0a0275426eb4f4040e871ce3ec5f75ac0b15efbb8ec4f4040e915aaf6c4f75ac09f97e546ec4f40406c843419c4f75ac0864fdfd7ed4f4040831cefe9c5f75ac02ce400b0f04f40400b2b700dc7f75ac0e56b859fee4f40401df521b9c6f75ac0092efb1aee4f40408e098c50c7f75ac0ec76ac08ed4f40402f63af1cc6f75ac0a0275426eb4f4040',-107.87145681,32.62442896)
T,_th=uv_transform(ANG)
U0,U1,V0,V1=CU-W/2,CU+W/2,CV-D/2,CV+D/2
W2=W/2; D2=D/2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    # Stage 6: TRUE L plan -- west front leg + east rear leg with the porch
    # sitting IN the open notch between them (was porch on a rectangle front).
    s.walls(-W2,0.5,-1.0,D2,0,EAVE)  # west front leg
    s.roof_gable(-W2,0.5,-1.0,D2,EAVE,TOTAL,axis='u',over=0.32)
    s.walls(0.5,W2,-D2,1.5,0,3.25)  # east rear leg, slightly lower
    s.roof_gable(0.5,W2,-D2,1.5,3.25,TOTAL-0.35,axis='v',over=0.3)
    # Openings: 2/2 windows on both legs, rear leg no longer blank.
    for tt in (0.22,0.55,0.85): s.win(((-W2,D2),(0.5,D2)),tt,1.15,0.92,2.6,'rect')  # west leg front
    for tt in (0.3,0.7): s.win(((-W2,D2),(-W2,-1.0)),tt,1.05,0.92,2.6,'rect')  # west leg side
    for tt in (0.25,0.55,0.85): s.win(((W2,1.5),(W2,-D2)),tt,1.05,0.92,2.6,'rect')  # east leg side
    for tt in (0.3,0.7): s.win(((W2,-D2),(0.5,-D2)),tt,1.05,0.92,2.6,'rect')  # rear leg back
    s.win(((0.5,1.5),(W2,1.5)),0.72,1.1,0.92,2.6,'rect')  # window beside porch door
    # Porch in the notch: shed roof spanning leg-to-leg, clear of both eaves.
    s.roof_shed_v(0.5,W2-0.2,1.5,D2+0.1,3.0,2.55,over=0.14)
    s.box(0.5,W2-0.2,D2-0.05,D2+0.14,2.4,2.58,mat='accent')  # porch fascia at notch mouth
    for u in (1.1,3.6,6.1,7.6): s.column(u,D2-0.25,0,2.55,0.1,mat='accent')
    s.win(((0.5,1.5),(W2,1.5)),0.3,1.15,0.12,2.6,'door')  # single door onto porch, in the notch
    s.chimney(-W2+1.2,2.2,3.9,5.7,0.65)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.4m/total 5.4m from nomination form, photo proportion and footprint scale; Overture height not relied on.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=6,texture_from_stage=6,wall_color_from_stage=6))
if __name__=="__main__":
    main()
