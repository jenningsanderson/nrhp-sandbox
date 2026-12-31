#!/usr/bin/env python3
"""Carnegie Library (95000439), 120 Jefferson St., Monte Vista.
Evidence (text+photos): Classical Revival one-story raised-basement brick library rectangular 64x30ft hipped asphalt roof wide boxed eaves, red brick beige stringcourses, terra-cotta entry pilasters/entablature stepped cap, exterior brick chimney east, central double doors transom. Photo 1 viewed: brick hip-roof library central entry.
MATCH: point-in score90; Monte Vista Library same footprint rejected there (small stone bldg); chosen GERS a89b9b63-2e7b-4188-bb03-f57518ae0d98 v4 score90.0 dist0.0m area487.9m2. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 25.8m at 178.2deg, v depth 22.8m, front facade at +v (street side inference where not documented).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='95000439'; NAME='Carnegie Library'; GERS='a89b9b63-2e7b-4188-bb03-f57518ae0d98'
ANG=178.2; EAVE=5.0; TOTAL=7.2; W=25.8; D=22.8
WALL=[0.45, 0.22, 0.18, 1]; ROOF=[0.25, 0.24, 0.26, 1]; ACCENT=[0.92,0.90,0.84,1]; TEXTURE='brick'
ANCHOR=(-106.1449638875, 37.579923675)
FOOTPRINTS=[{"gersId":'a89b9b63-2e7b-4188-bb03-f57518ae0d98',"version":4,"outline":[[-106.1449755, 37.5799859], [-106.1449735, 37.5800358], [-106.1450967, 37.5800389], [-106.1451044, 37.5798478], [-106.1449704, 37.5798444], [-106.144971, 37.5798295], [-106.1448129, 37.5798255], [-106.1448067, 37.5799816], [-106.1449755, 37.5799859]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000900000029ce514747895ac010525cfa3cca42405952ee3e47895ac02dc1f39c3eca42407b50ab4349895ac033f4f4b63eca42405d20f76349895ac02bd4e47338ca4240d6b8ed3147895ac066625f5738ca424094f7713447895ac0c6e061da37ca42407e62539d44895ac084f1d3b837ca4240782f528344895ac011244ad63cca424029ce514747895ac010525cfa3cca4240',-106.1449638875,37.579923675)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_hip(-W2,W2,-D2,D2,EAVE,7.2,7.3,over=0.45)
    # Stage 2: openings/features
    s.win(F,0.12,1.25,0.9,4.55,"rect")
    s.win(F,0.5,1.7,0.12,2.90,"door")
    s.win(F,0.88,1.25,0.9,4.55,"rect")
    s.win(Bk,0.12,1.05,0.9,4.55,"rect")
    s.win(Bk,0.88,1.05,0.9,4.55,"rect")
    s.win(Lf,0.18,1.0,0.9,4.55,"rect"); s.win(Rt,0.18,1.0,0.9,4.55,"rect")
    s.win(Lf,0.308,1.0,0.9,4.55,"rect"); s.win(Rt,0.308,1.0,0.9,4.55,"rect")
    s.win(Lf,0.436,1.0,0.9,4.55,"rect"); s.win(Rt,0.436,1.0,0.9,4.55,"rect")
    s.win(Lf,0.564,1.0,0.9,4.55,"rect"); s.win(Rt,0.564,1.0,0.9,4.55,"rect")
    s.win(Lf,0.692,1.0,0.9,4.55,"rect"); s.win(Rt,0.692,1.0,0.9,4.55,"rect")
    s.win(Lf,0.82,1.0,0.9,4.55,"rect"); s.win(Rt,0.82,1.0,0.9,4.55,"rect")
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,0.0,0.55,mat="trim",off=0.07)  # foundation/watertable
    s.prism([(-7.0,D2),(7.0,D2),(7.0,D2+1.9),(-7.0,D2+1.9)],3.05,3.25,mat="roof",cap="roof")  # porch/canopy roof
    s.prism([(-7.0,D2),(7.0,D2),(7.0,D2+1.9),(-7.0,D2+1.9)],0.28,0.48,mat="trim",cap="trim")  # porch deck
    s.column(-7.0,D2+1.65,0.48,3.05,0.12)
    s.column(-3.5,D2+1.65,0.48,3.05,0.12)
    s.column(0.0,D2+1.65,0.48,3.05,0.12)
    s.column(3.5,D2+1.65,0.48,3.05,0.12)
    s.column(7.0,D2+1.65,0.48,3.05,0.12)
    s.chimney(11.5,0,5.0,7.8,0.8)
    s.chimney(-11.5,0,5.0,7.8,0.8)
    s.steps(F,0.5,w=2.4,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.0m/total 7.2m from nomination stories/form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
