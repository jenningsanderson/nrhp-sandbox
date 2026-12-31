#!/usr/bin/env python3
"""Smiley Junior High School (02001462), 1309 E 3rd Ave., Durango.
Evidence (text+photos): Mission Revival 3-story brick junior high, concrete foundation, primary entrance south, east entries, flat/asphalt roof. Photo 1 viewed: long light-brick block, arched openings, curved Mission parapet elements.
MATCH: nearest 15m assumptive named Smiley Cafe (current use); chosen GERS 1a2698cb-0719-43a0-bbc8-27ffdba83272 v2 score25.0 dist15.0m area1691.6m2. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 42.6m at 165.2deg, v depth 39.7m, front facade at +v (street side inference where not documented).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='02001462'; NAME='Smiley Junior High School'; GERS='1a2698cb-0719-43a0-bbc8-27ffdba83272'
ANG=165.2; EAVE=10.5; TOTAL=11.5; W=42.6; D=39.7
WALL=[0.78, 0.68, 0.55, 1]; ROOF=[0.62, 0.36, 0.28, 1]; ACCENT=[0.92,0.90,0.84,1]; TEXTURE='brick'
ANCHOR=(-107.87698651818182, 37.2775349)
FOOTPRINTS=[{"gersId":'1a2698cb-0719-43a0-bbc8-27ffdba83272',"version":2,"outline":[[-107.8771057, 37.2775329], [-107.8773411, 37.2775828], [-107.8773967, 37.2774165], [-107.8770195, 37.2773366], [-107.8770107, 37.2773627], [-107.8767592, 37.2773095], [-107.876715, 37.2774418], [-107.8768974, 37.2774804], [-107.8767936, 37.277791], [-107.8768084, 37.2777941], [-107.8770044, 37.2778356], [-107.8771057, 37.2775329]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000c000000a728f27f22f85ac03288b43286a34240f2fb485b26f85ac04ff74bd587a3424093077d4427f85ac0766f456282a34240139d651621f85ac0ee7d05c47fa342407eaf7cf120f85ac0acd0f69e80a34240e59d9ed21cf85ac060afb0e07ea34240693a3b191cf85ac08dc5803683a34240a3bc45161ff85ac0f8a34d7a84a34240e555e7621df85ac0c30fcea78ea34240ebb6faa01df85ac0c942cfc18ea34240ae1c10d720f85ac010d5ef1d90a34240a728f27f22f85ac03288b43286a34240',-107.87698651818182,37.2775349)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.prism([(-W2,-D2),(W2,-D2),(W2,D2),(-W2,D2)],EAVE,TOTAL,mat="roof",cap="roof")
    # Stage 2: openings/features
    s.win(F,0.12,1.05,0.9,3.05,"arch")
    s.win(F,0.215,1.05,0.9,3.05,"arch")
    s.win(F,0.31,1.05,0.9,3.05,"arch")
    s.win(F,0.405,1.05,0.9,3.05,"arch")
    s.win(F,0.5,1.7,0.12,2.90,"door")
    s.win(F,0.595,1.05,0.9,3.05,"arch")
    s.win(F,0.69,1.05,0.9,3.05,"arch")
    s.win(F,0.785,1.05,0.9,3.05,"arch")
    s.win(F,0.88,1.05,0.9,3.05,"arch")
    s.win(Bk,0.12,1.05,0.9,3.05,"arch")
    s.win(Bk,0.229,1.05,0.9,3.05,"arch")
    s.win(Bk,0.337,1.05,0.9,3.05,"arch")
    s.win(Bk,0.446,1.05,0.9,3.05,"arch")
    s.win(Bk,0.554,1.05,0.9,3.05,"arch")
    s.win(Bk,0.663,1.05,0.9,3.05,"arch")
    s.win(Bk,0.771,1.05,0.9,3.05,"arch")
    s.win(Bk,0.88,1.05,0.9,3.05,"arch")
    s.win(Lf,0.18,1.0,0.9,3.05,"arch"); s.win(Rt,0.18,1.0,0.9,3.05,"arch")
    s.win(Lf,0.308,1.0,0.9,3.05,"arch"); s.win(Rt,0.308,1.0,0.9,3.05,"arch")
    s.win(Lf,0.436,1.0,0.9,3.05,"arch"); s.win(Rt,0.436,1.0,0.9,3.05,"arch")
    s.win(Lf,0.564,1.0,0.9,3.05,"arch"); s.win(Rt,0.564,1.0,0.9,3.05,"arch")
    s.win(Lf,0.692,1.0,0.9,3.05,"arch"); s.win(Rt,0.692,1.0,0.9,3.05,"arch")
    s.win(Lf,0.82,1.0,0.9,3.05,"arch"); s.win(Rt,0.82,1.0,0.9,3.05,"arch")
    s.win(F,0.12,1.05,4.5,6.55,"arch")
    s.win(F,0.215,1.05,4.5,6.55,"arch")
    s.win(F,0.31,1.05,4.5,6.55,"arch")
    s.win(F,0.405,1.05,4.5,6.55,"arch")
    s.win(F,0.5,1.05,4.5,6.55,"arch")
    s.win(F,0.595,1.05,4.5,6.55,"arch")
    s.win(F,0.69,1.05,4.5,6.55,"arch")
    s.win(F,0.785,1.05,4.5,6.55,"arch")
    s.win(F,0.88,1.05,4.5,6.55,"arch")
    s.win(Bk,0.12,1.05,4.5,6.55,"arch")
    s.win(Bk,0.229,1.05,4.5,6.55,"arch")
    s.win(Bk,0.337,1.05,4.5,6.55,"arch")
    s.win(Bk,0.446,1.05,4.5,6.55,"arch")
    s.win(Bk,0.554,1.05,4.5,6.55,"arch")
    s.win(Bk,0.663,1.05,4.5,6.55,"arch")
    s.win(Bk,0.771,1.05,4.5,6.55,"arch")
    s.win(Bk,0.88,1.05,4.5,6.55,"arch")
    s.win(Lf,0.18,1.0,4.5,6.55,"arch"); s.win(Rt,0.18,1.0,4.5,6.55,"arch")
    s.win(Lf,0.308,1.0,4.5,6.55,"arch"); s.win(Rt,0.308,1.0,4.5,6.55,"arch")
    s.win(Lf,0.436,1.0,4.5,6.55,"arch"); s.win(Rt,0.436,1.0,4.5,6.55,"arch")
    s.win(Lf,0.564,1.0,4.5,6.55,"arch"); s.win(Rt,0.564,1.0,4.5,6.55,"arch")
    s.win(Lf,0.692,1.0,4.5,6.55,"arch"); s.win(Rt,0.692,1.0,4.5,6.55,"arch")
    s.win(Lf,0.82,1.0,4.5,6.55,"arch"); s.win(Rt,0.82,1.0,4.5,6.55,"arch")
    s.win(F,0.12,1.05,8.0,10.05,"arch")
    s.win(F,0.215,1.05,8.0,10.05,"arch")
    s.win(F,0.31,1.05,8.0,10.05,"arch")
    s.win(F,0.405,1.05,8.0,10.05,"arch")
    s.win(F,0.5,1.05,8.0,10.05,"arch")
    s.win(F,0.595,1.05,8.0,10.05,"arch")
    s.win(F,0.69,1.05,8.0,10.05,"arch")
    s.win(F,0.785,1.05,8.0,10.05,"arch")
    s.win(F,0.88,1.05,8.0,10.05,"arch")
    s.win(Bk,0.12,1.05,8.0,10.05,"arch")
    s.win(Bk,0.229,1.05,8.0,10.05,"arch")
    s.win(Bk,0.337,1.05,8.0,10.05,"arch")
    s.win(Bk,0.446,1.05,8.0,10.05,"arch")
    s.win(Bk,0.554,1.05,8.0,10.05,"arch")
    s.win(Bk,0.663,1.05,8.0,10.05,"arch")
    s.win(Bk,0.771,1.05,8.0,10.05,"arch")
    s.win(Bk,0.88,1.05,8.0,10.05,"arch")
    s.win(Lf,0.18,1.0,8.0,10.05,"arch"); s.win(Rt,0.18,1.0,8.0,10.05,"arch")
    s.win(Lf,0.308,1.0,8.0,10.05,"arch"); s.win(Rt,0.308,1.0,8.0,10.05,"arch")
    s.win(Lf,0.436,1.0,8.0,10.05,"arch"); s.win(Rt,0.436,1.0,8.0,10.05,"arch")
    s.win(Lf,0.564,1.0,8.0,10.05,"arch"); s.win(Rt,0.564,1.0,8.0,10.05,"arch")
    s.win(Lf,0.692,1.0,8.0,10.05,"arch"); s.win(Rt,0.692,1.0,8.0,10.05,"arch")
    s.win(Lf,0.82,1.0,8.0,10.05,"arch"); s.win(Rt,0.82,1.0,8.0,10.05,"arch")
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,EAVE-0.55,EAVE,mat="trim",off=0.1)
    s.band(-W2,W2,-D2,D2,0.0,0.55,mat="trim",off=0.07)  # foundation/watertable
    s.band(-W2,W2,-D2,D2,3.32,3.55,mat="trim",off=0.06)
    s.band(-W2,W2,-D2,D2,6.82,7.05,mat="trim",off=0.06)
    s.steps(F,0.5,w=2.4,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 10.5m/total 11.5m from nomination stories/form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
