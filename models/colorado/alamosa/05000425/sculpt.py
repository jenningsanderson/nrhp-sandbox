#!/usr/bin/env python3
"""First Baptist Church (05000425), 408 State Ave., Alamosa.
Evidence (text+photos): 1908 Queen Anne ornamental concrete-block church white/red-brown trim elongated irregular plan corner tower steeply pitched multi-plane roof, cross-gabled transepts, buttresses, brick rear addition 1933. Photo 1 viewed: white church corner tower pyramidal roof.
MATCH: point-in named Mountain Valley Church score90; chosen GERS a0af115e-f26d-4b66-9c86-86d91d65de5a v3 score90.0 dist0.0m area395.2m2. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 15.1m at 91.0deg, v depth 26.8m, front facade at +v (street side inference where not documented).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='05000425'; NAME='First Baptist Church'; GERS='a0af115e-f26d-4b66-9c86-86d91d65de5a'
ANG=91.0; EAVE=6.5; TOTAL=10.5; W=15.1; D=26.8
WALL=[0.92, 0.9, 0.85, 1]; ROOF=[0.45, 0.22, 0.18, 1]; ACCENT=[0.92,0.90,0.84,1]; TEXTURE='concrete block'
ANCHOR=(-105.865131275, 37.46893515)
FOOTPRINTS=[{"gersId":'a0af115e-f26d-4b66-9c86-86d91d65de5a',"version":3,"outline":[[-105.8649811, 37.4690043], [-105.8652841, 37.4690001], [-105.8652788, 37.4688681], [-105.8649811, 37.4688681], [-105.8649811, 37.4690043]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('010300000001000000050000001e0ab0d95b775ac07917395508bc4240eccf8fd060775ac00ea9fd3108bc424004fb54ba60775ac09fd1b1de03bc42401e0ab0d95b775ac09fd1b1de03bc42401e0ab0d95b775ac07917395508bc4240',-105.865131275,37.46893515)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_gable(-W2,W2,-D2,D2,EAVE,9.1,axis="v",over=0.4)
    s.prism([(-1.7,D2-2.4),(1.7,D2-2.4),(1.7,D2+0.35),(-1.7,D2+0.35)],0,10.5,mat="wall",cap="wall")  # front tower
    s.pyramid(0,D2-1.0,1.9,1.65,8.9,10.5,mat="roof")
    # Stage 2: openings/features
    s.win(F,0.12,1.25,0.9,6.05,"arch")
    s.win(F,0.5,1.7,0.12,2.90,"door")
    s.win(F,0.88,1.25,0.9,6.05,"arch")
    s.win(Bk,0.12,1.05,0.9,6.05,"arch")
    s.win(Bk,0.88,1.05,0.9,6.05,"arch")
    s.win(Lf,0.18,1.0,0.9,6.05,"arch"); s.win(Rt,0.18,1.0,0.9,6.05,"arch")
    s.win(Lf,0.308,1.0,0.9,6.05,"arch"); s.win(Rt,0.308,1.0,0.9,6.05,"arch")
    s.win(Lf,0.436,1.0,0.9,6.05,"arch"); s.win(Rt,0.436,1.0,0.9,6.05,"arch")
    s.win(Lf,0.564,1.0,0.9,6.05,"arch"); s.win(Rt,0.564,1.0,0.9,6.05,"arch")
    s.win(Lf,0.692,1.0,0.9,6.05,"arch"); s.win(Rt,0.692,1.0,0.9,6.05,"arch")
    s.win(Lf,0.82,1.0,0.9,6.05,"arch"); s.win(Rt,0.82,1.0,0.9,6.05,"arch")
    s.win(((-1.1,D2+0.36),(1.1,D2+0.36)),0.5,1.0,5.9,8.3,"arch")  # belfry opening
    s.win(((-1.1,D2+0.36),(1.1,D2+0.36)),0.5,1.5,0.12,2.9,"door")
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,0.0,0.55,mat="trim",off=0.07)  # foundation/watertable
    s.prism([(-0.09,D2-1.25),(0.09,D2-1.25),(0.09,D2-1.05),(-0.09,D2-1.05)],10.3,11.6,mat="trim",cap="trim")  # cross upright
    s.prism([(-0.42,D2-1.25),(0.42,D2-1.25),(0.42,D2-1.05),(-0.42,D2-1.05)],10.9,11.1,mat="trim",cap="trim")  # cross arm
    s.prism([(-7.5,D2-0.25),(-6.7,D2-0.25),(-6.7,D2+0.65),(-7.5,D2+0.65)],0,4.7,mat="wall",cap="wall")  # buttress
    s.prism([(6.7,D2-0.25),(7.5,D2-0.25),(7.5,D2+0.65),(6.7,D2+0.65)],0,4.7,mat="wall",cap="wall")  # buttress
    s.steps(F,0.5,w=2.4,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.5m/total 10.5m from nomination stories/form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
