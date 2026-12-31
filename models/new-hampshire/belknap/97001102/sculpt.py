#!/usr/bin/env python3
"""Mooney, Washington, House (97001102), Jct. of NH 104 and I-93, New Hampton.
Evidence: NPS nomination Text Section 7 read + Photos PDF (see README for photo-view note). Vernacular Federal house: 2.5-storey gable central-chimney main block facing SE to Route 104, 5-bay symmetrical front paired windows, 9/6 sash, central entry pilasters/sidelights/projecting cornice, granite step; gable ends 2x 9/6 each floor + 2x 6/6 in gable, side entry SW; massive plain brick centre chimney, cedar shake roof (modelled brown-grey), clapboard, brick foundation; 1-storey gabled ell perpendicular at rear west end with narrow SW addition and deck. Text read; photo render incomplete.
MATCH: confident: top score 35.3 dist 4.7m margin over 0, 157.6m2 L-outline main u[-5.5,7.6] v[-9.2,1] + ell u[-5.6,-2] v[1,8.2]. GERS 32346633-54cf-461a-a647-dab4301d4a52 v4 score 35.3 dist 4.7m area 157.6m2 sources ['Microsoft ML Buildings']. Anchor=footprint ring vertex-mean, never NRHP point [-71.64094396399997, 43.614553381000064].
Frame u at 44deg. No procedural generator; explicit dimensions from evidence."""
import math, sys
from pathlib import Path
REF="97001102"; NAME="Mooney, Washington, House"; GERS="32346633-54cf-461a-a647-dab4301d4a52"
ANG=44; EAVE=5.6; TOTAL=8.8
WALL=[0.93, 0.92, 0.88, 1]; ROOF=[0.42, 0.36, 0.3, 1]; ACCENT=[0.16, 0.19, 0.22, 1]; TEXTURE="clapboard"
ANCHOR=(-71.64106116666666,43.614483)
FOOTPRINTS=[{'gersId': '32346633-54cf-461a-a647-dab4301d4a52', 'version': 4, 'outline': [[-71.641087, 43.614477], [-71.64115, 43.614524], [-71.641182, 43.614501], [-71.641031, 43.614389], [-71.640915, 43.614471], [-71.641002, 43.614536], [-71.641087, 43.614477]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000700000002b9c49107e951c07592ad2ea7ce45402575029a08e951c0b64df1b8a8ce45402b323a2009e951c0fd2d01f8a7ce4540382ee3a606e951c0d6027b4ca4ce4540042159c004e951c093ab58fca6ce4540ebaa402d06e951c07a1b9b1da9ce454002b9c49107e951c07592ad2ea7ce4540",-71.64106116666666,43.614483)
T,_th=uv_transform(ANG)
F=((-5.5,-9.2),(7.6,-9.2)); Lf=((-5.5,1.0),(-5.5,-9.2)); Rt=((7.6,-9.2),(7.6,1.0)); Bk=((7.6,1.0),(-5.5,1.0))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-5.5,7.6,-9.2,1.0,0,EAVE); s.roof_gable(-5.5,7.6,-9.2,1.0,EAVE,TOTAL,axis='u',over=.35)
    s.walls(-5.6,-2.0,1.0,8.2,0,3.0); s.roof_gable(-5.6,-2.0,1.0,8.2,3.0,5.0,axis='v',over=.3)
    s.box(-5.9,-1.7,7.6,8.9,.0,.35,mat='trim')
    for u in (-3.8,-1.6,3.8,6.0):
     s.win(F,(u+5.5)/13.1,.95,1.0,2.9); s.win(F,(u+5.5)/13.1,.95,3.7,5.4)
    s.win(F,(1.05+5.5)/13.1,1.5,0,2.7,'door'); s.win(F,(1.05+5.5)/13.1,.95,3.7,5.4)
    for seg in (Lf,Rt):
     for t in (.3,.7):
      s.win(seg,t,.95,1.0,2.9); s.win(seg,t,.95,3.7,5.4)
     s.win(seg,.5,.8,6.2,7.4)
    for t in (.55,.8): s.win(Bk,t,.95,1.0,2.9); s.win(Bk,t,.95,3.7,5.4)
    s.win(((-2.0,1.0),(-2.0,8.2)),.5,.9,1.0,2.5); s.win(((-5.6,8.2),(-2.0,8.2)),.5,.9,1.0,2.5)
    s.band(-5.5,7.6,-9.2,1.0,5.25,EAVE,mat='trim',off=.1); s.band(-5.5,7.6,-9.2,1.0,0,.7,mat='accent',off=.05)
    s.chimney(1.05,-4.1,6.5,9.6,1.15,mat='accent')
    s.box(-.1,2.2,-9.55,-9.15,2.85,3.2,mat='trim'); s.steps(F,(1.05+5.5)/13.1,w=2.4,top=.45,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.6m/total 8.8m from nomination form + photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
