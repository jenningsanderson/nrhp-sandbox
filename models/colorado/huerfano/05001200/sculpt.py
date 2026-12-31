#!/usr/bin/env python3
"""Huerfano County High School (05001200), 415 Walsen Ave., Walsenburg.
Evidence (text+photos): 1920 three-story school facing Walsen Ave, rectangular parcel NW-SE, 1976 gym + locker additions NW/rear non-compatible, Tioga School SW not modelled. Photo 1 viewed: dark brick 3-story block, regular sash bays, flat roof/parapet, central entry.
MATCH: point-in score90; chosen GERS b86169e8-1502-431e-8f1d-8d562c785fbe v1 score90.0 dist0.0m area899.4m2. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 48.1m at 120.8deg, v depth 18.7m, front facade at +v (street side inference where not documented).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='05001200'; NAME='Huerfano County High School'; GERS='b86169e8-1502-431e-8f1d-8d562c785fbe'
ANG=120.8; EAVE=10.5; TOTAL=11.3; W=48.1; D=18.7
WALL=[0.45, 0.22, 0.18, 1]; ROOF=[0.25, 0.24, 0.26, 1]; ACCENT=[0.92,0.90,0.84,1]; TEXTURE='brick'
ANCHOR=(-104.78657705, 37.6309208)
FOOTPRINTS=[{"gersId":'b86169e8-1502-431e-8f1d-8d562c785fbe',"version":1,"outline":[[-104.7866253, 37.63115], [-104.7868077, 37.6310644], [-104.7865288, 37.6306916], [-104.7863464, 37.6307772], [-104.7866253, 37.63115]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000005000000326da41158325ac0696ff085c9d042406cefae0e5b325ac0bed5dfb7c6d042402d57e47c56325ac053ee9980bad04240f3d4d97f53325ac0fe87aa4ebdd04240326da41158325ac0696ff085c9d04240',-104.78657705,37.6309208)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.prism([(-W2,-D2),(W2,-D2),(W2,D2),(-W2,D2)],EAVE,TOTAL,mat="roof",cap="roof")
    # Stage 2: openings/features
    s.win(F,0.12,1.05,0.9,3.05,"rect")
    s.win(F,0.215,1.05,0.9,3.05,"rect")
    s.win(F,0.31,1.05,0.9,3.05,"rect")
    s.win(F,0.405,1.05,0.9,3.05,"rect")
    s.win(F,0.5,1.7,0.12,2.90,"door")
    s.win(F,0.595,1.05,0.9,3.05,"rect")
    s.win(F,0.69,1.05,0.9,3.05,"rect")
    s.win(F,0.785,1.05,0.9,3.05,"rect")
    s.win(F,0.88,1.05,0.9,3.05,"rect")
    s.win(Bk,0.12,1.05,0.9,3.05,"rect")
    s.win(Bk,0.229,1.05,0.9,3.05,"rect")
    s.win(Bk,0.337,1.05,0.9,3.05,"rect")
    s.win(Bk,0.446,1.05,0.9,3.05,"rect")
    s.win(Bk,0.554,1.05,0.9,3.05,"rect")
    s.win(Bk,0.663,1.05,0.9,3.05,"rect")
    s.win(Bk,0.771,1.05,0.9,3.05,"rect")
    s.win(Bk,0.88,1.05,0.9,3.05,"rect")
    s.win(Lf,0.18,1.0,0.9,3.05,"rect"); s.win(Rt,0.18,1.0,0.9,3.05,"rect")
    s.win(Lf,0.34,1.0,0.9,3.05,"rect"); s.win(Rt,0.34,1.0,0.9,3.05,"rect")
    s.win(Lf,0.5,1.0,0.9,3.05,"rect"); s.win(Rt,0.5,1.0,0.9,3.05,"rect")
    s.win(Lf,0.66,1.0,0.9,3.05,"rect"); s.win(Rt,0.66,1.0,0.9,3.05,"rect")
    s.win(Lf,0.82,1.0,0.9,3.05,"rect"); s.win(Rt,0.82,1.0,0.9,3.05,"rect")
    s.win(F,0.12,1.05,4.5,6.55,"rect")
    s.win(F,0.215,1.05,4.5,6.55,"rect")
    s.win(F,0.31,1.05,4.5,6.55,"rect")
    s.win(F,0.405,1.05,4.5,6.55,"rect")
    s.win(F,0.5,1.05,4.5,6.55,"rect")
    s.win(F,0.595,1.05,4.5,6.55,"rect")
    s.win(F,0.69,1.05,4.5,6.55,"rect")
    s.win(F,0.785,1.05,4.5,6.55,"rect")
    s.win(F,0.88,1.05,4.5,6.55,"rect")
    s.win(Bk,0.12,1.05,4.5,6.55,"rect")
    s.win(Bk,0.229,1.05,4.5,6.55,"rect")
    s.win(Bk,0.337,1.05,4.5,6.55,"rect")
    s.win(Bk,0.446,1.05,4.5,6.55,"rect")
    s.win(Bk,0.554,1.05,4.5,6.55,"rect")
    s.win(Bk,0.663,1.05,4.5,6.55,"rect")
    s.win(Bk,0.771,1.05,4.5,6.55,"rect")
    s.win(Bk,0.88,1.05,4.5,6.55,"rect")
    s.win(Lf,0.18,1.0,4.5,6.55,"rect"); s.win(Rt,0.18,1.0,4.5,6.55,"rect")
    s.win(Lf,0.34,1.0,4.5,6.55,"rect"); s.win(Rt,0.34,1.0,4.5,6.55,"rect")
    s.win(Lf,0.5,1.0,4.5,6.55,"rect"); s.win(Rt,0.5,1.0,4.5,6.55,"rect")
    s.win(Lf,0.66,1.0,4.5,6.55,"rect"); s.win(Rt,0.66,1.0,4.5,6.55,"rect")
    s.win(Lf,0.82,1.0,4.5,6.55,"rect"); s.win(Rt,0.82,1.0,4.5,6.55,"rect")
    s.win(F,0.12,1.05,8.0,10.05,"rect")
    s.win(F,0.215,1.05,8.0,10.05,"rect")
    s.win(F,0.31,1.05,8.0,10.05,"rect")
    s.win(F,0.405,1.05,8.0,10.05,"rect")
    s.win(F,0.5,1.05,8.0,10.05,"rect")
    s.win(F,0.595,1.05,8.0,10.05,"rect")
    s.win(F,0.69,1.05,8.0,10.05,"rect")
    s.win(F,0.785,1.05,8.0,10.05,"rect")
    s.win(F,0.88,1.05,8.0,10.05,"rect")
    s.win(Bk,0.12,1.05,8.0,10.05,"rect")
    s.win(Bk,0.229,1.05,8.0,10.05,"rect")
    s.win(Bk,0.337,1.05,8.0,10.05,"rect")
    s.win(Bk,0.446,1.05,8.0,10.05,"rect")
    s.win(Bk,0.554,1.05,8.0,10.05,"rect")
    s.win(Bk,0.663,1.05,8.0,10.05,"rect")
    s.win(Bk,0.771,1.05,8.0,10.05,"rect")
    s.win(Bk,0.88,1.05,8.0,10.05,"rect")
    s.win(Lf,0.18,1.0,8.0,10.05,"rect"); s.win(Rt,0.18,1.0,8.0,10.05,"rect")
    s.win(Lf,0.34,1.0,8.0,10.05,"rect"); s.win(Rt,0.34,1.0,8.0,10.05,"rect")
    s.win(Lf,0.5,1.0,8.0,10.05,"rect"); s.win(Rt,0.5,1.0,8.0,10.05,"rect")
    s.win(Lf,0.66,1.0,8.0,10.05,"rect"); s.win(Rt,0.66,1.0,8.0,10.05,"rect")
    s.win(Lf,0.82,1.0,8.0,10.05,"rect"); s.win(Rt,0.82,1.0,8.0,10.05,"rect")
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,EAVE-0.55,EAVE,mat="trim",off=0.1)
    s.band(-W2,W2,-D2,D2,0.0,0.55,mat="trim",off=0.07)  # foundation/watertable
    s.band(-W2,W2,-D2,D2,3.32,3.55,mat="trim",off=0.06)
    s.band(-W2,W2,-D2,D2,6.82,7.05,mat="trim",off=0.06)
    s.steps(F,0.5,w=2.4,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 10.5m/total 11.3m from nomination stories/form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
