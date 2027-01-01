#!/usr/bin/env python3
"""St. Thomas Episcopal Church (03000285), 607 Fourth St., Alamosa.
Evidence (text+photos): Mission Revival tan stucco church+parish hall, 2 gabled front sections curvilinear parapets reddish coping semicircular openings, parish hall 95x51ft elongated, sanctuary set back, gated entry wall. Photo 1 viewed: Mission gable front arched windows. Modelled nearest elongated section only.
MATCH: nearest 11.1m assumptive; 2nd 16.7m is other section; chosen GERS 92929703-90d9-4231-9cb0-8eae567eabef v2 score28.9 dist11.1m area449.9m2. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 10.8m at 0.6deg, v depth 41.5m, front facade at +v (street side inference where not documented).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='03000285'; NAME='St. Thomas Episcopal Church'; GERS='92929703-90d9-4231-9cb0-8eae567eabef'
ANG=0.6; EAVE=6.0; TOTAL=8.0; W=10.8; D=41.5
WALL=[0.78, 0.68, 0.55, 1]; ROOF=[0.62, 0.36, 0.28, 1]; ACCENT=[0.92,0.90,0.84,1]; TEXTURE='stucco'
ANCHOR=(-105.86614372857143, 37.46956288571429)
FOOTPRINTS=[{"gersId":'92929703-90d9-4231-9cb0-8eae567eabef',"version":2,"outline":[[-105.866107, 37.4694632], [-105.8661076, 37.4694651], [-105.8661103, 37.4696622], [-105.8661119, 37.4697758], [-105.8662339, 37.4697747], [-105.8662287, 37.4693991], [-105.8661067, 37.4694001], [-105.866107, 37.4694632]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('010300000001000000080000008cf50d4c6e775ac07756c15e17bc42404b34924e6e775ac0838eb16e17bc4240a44ee5596e775ac06e9516e41dbc42404b4b9b606e775ac0e3b9089d21bc4240f0cb4f6070775ac07e7ece9321bc4240d256804a70775ac0cba20b4515bc42402dd6cb4a6e775ac09c1e6f4d15bc42408cf50d4c6e775ac07756c15e17bc4240',-105.86614372857143,37.46956288571429)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_gable(-W2,W2,-D2,D2,EAVE,8.0,axis="v",over=0.4)
    # Stage 2: openings/features
    s.win(F,0.12,1.25,0.9,5.55,"arch")
    s.win(F,0.5,1.7,0.12,2.90,"door")
    s.win(F,0.88,1.25,0.9,5.55,"arch")
    s.win(Bk,0.12,1.05,0.9,5.55,"arch")
    s.win(Bk,0.88,1.05,0.9,5.55,"arch")
    s.win(Lf,0.18,1.0,0.9,5.55,"arch"); s.win(Rt,0.18,1.0,0.9,5.55,"arch")
    s.win(Lf,0.308,1.0,0.9,5.55,"arch"); s.win(Rt,0.308,1.0,0.9,5.55,"arch")
    s.win(Lf,0.436,1.0,0.9,5.55,"arch"); s.win(Rt,0.436,1.0,0.9,5.55,"arch")
    s.win(Lf,0.564,1.0,0.9,5.55,"arch"); s.win(Rt,0.564,1.0,0.9,5.55,"arch")
    s.win(Lf,0.692,1.0,0.9,5.55,"arch"); s.win(Rt,0.692,1.0,0.9,5.55,"arch")
    s.win(Lf,0.82,1.0,0.9,5.55,"arch"); s.win(Rt,0.82,1.0,0.9,5.55,"arch")
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,EAVE-0.55,EAVE,mat="trim",off=0.1)
    s.band(-W2,W2,-D2,D2,0.0,0.55,mat="trim",off=0.07)  # foundation/watertable
    s.prism([(-0.09,D2-1.25),(0.09,D2-1.25),(0.09,D2-1.05),(-0.09,D2-1.05)],7.8,9.1,mat="trim",cap="trim")  # cross upright
    s.prism([(-0.42,D2-1.25),(0.42,D2-1.25),(0.42,D2-1.05),(-0.42,D2-1.05)],8.4,8.6,mat="trim",cap="trim")  # cross arm
    s.steps(F,0.5,w=2.4,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.0m/total 8.0m from nomination stories/form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
