#!/usr/bin/env python3
"""Northern Pacific Depot (82002926), 20 Pacific St., SW, Aitkin.
Evidence: 1915-16 Northern Pacific Depot Mission Revival: rectangular brick, concrete foundation, 1.5-storey gable-roofed central office flanked by 1-storey hip-roofed wings, rectangular bay track side, gabled dormers/fanlights, stone watertable, regularly spaced rectangular windows, red clay tile roof, scalloped parapeted gable ends, brick platform. Photo viewed (S facade, mission gables, chimney).
MATCH: chosen candidate idx0 score 63.8 dist 1.2m area 447.0m2 margin_vs_other 55.3 sources OpenStreetMap name=Northern Pacific Depot; footprint 33.1x16.0m at 0deg. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u 33.1m at 0deg, v depth 16.0m, centre offset (-0.75,0.03).
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="82002926"; NAME='Northern Pacific Depot'; GERS="88a664e0-4a77-4925-bffa-808f7e0060f3"
ANG=0; EAVE=4.4; TOTAL=7.6; W=33.1; D=16.0; CU=-0.75; CV=0.03
WALL=[0.55, 0.3, 0.24, 1]; ROOF=[0.58, 0.26, 0.18, 1]; ACCENT=[0.82, 0.78, 0.68, 1]; TEXTURE="brick"
ANCHOR=(-93.70775536,46.53157029)
FOOTPRINTS=[{'gersId': '88a664e0-4a77-4925-bffa-808f7e0060f3', 'version': 1, 'outline': [[-93.7078374, 46.5316229], [-93.7079815, 46.5316206], [-93.7079779, 46.5315146], [-93.7078544, 46.5315166], [-93.7078538, 46.5314984], [-93.7076529, 46.5315016], [-93.7076534, 46.5315167], [-93.7075487, 46.5315183], [-93.7075523, 46.5316264], [-93.7076567, 46.5316247], [-93.7076573, 46.5316428], [-93.707838, 46.5316399], [-93.7078374, 46.5316229]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d000000aff83c354d6d57c000a71c380c444740132ba3914f6d57c0a070d1240c4447409cb289824f6d57c05b2ca0ab084447401a958a7c4d6d57c0fc2367bc084447405b56067a4d6d57c02bf0ba2308444740da9a632f4a6d57c0c6e2923e08444740ce797c314a6d57c090e33dbd08444740f3b4577a486d57c0dedca9ca084447406a2d7189486d57c059d878550c444740e6d2533f4a6d57c0771f36470c444740a411d8414a6d57c0b2930bdf0c4447406d37c1374d6d57c0d6dfb7c60c444740aff83c354d6d57c000a71c380c444740",-93.70775536,46.53157029)
_T,_th=uv_transform(ANG)
def T(u,v):
    x,y=_T(u,v); cx,cy=_T(CU,CV); return [x+cx,y+cy]
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_hip(-W2,-5,-D2,D2,EAVE,6.0,3.2); s.roof_hip(5,W2,-D2,D2,EAVE,6.0,3.2)
    s.walls(-5,5,-D2,D2,0,5.6); s.roof_gable(-5,5,-D2,D2,5.6,TOTAL,axis='u',over=0.4)
    # Stage 2: openings/features
    for t in (0.08,0.18,0.28,0.72,0.82,0.92): s.win(Bk,t,1.05,1.2,3.4); s.win(F,t,1.05,1.2,3.4)
    s.win(Bk,0.5,1.3,0.2,3.2,'door'); s.win(F,0.5,1.3,0.2,3.2,'door')
    for t in (0.42,0.58): s.win(Bk,t,1.05,1.2,3.4); s.win(F,t,1.05,1.2,3.4)
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,0,0.95,mat='trim',off=0.09)
    for u in (-5,5):  # scalloped mission parapets simplified as stepped boxes
        s.box(u-0.35,u+0.35,-D2-0.25,-D2+0.25,5.4,7.9,mat='wall'); s.box(u-0.35,u+0.35,D2-0.25,D2+0.25,5.4,7.9,mat='wall')
        s.win(Bk,0.5+u/66,0.8,6.2,7.2,'arch')
    s.dormer(0,-D2+0.6,'S',5.7,w=1.6,h=1.2,depth=1.8); s.dormer(0,D2-0.6,'N',5.7,w=1.6,h=1.2,depth=1.8)
    s.box(-2.2,2.2,D2,D2+1.1,0,3.6,mat='wall'); s.box(-2.4,2.4,D2,D2+1.3,3.6,3.9,mat='roof')  # track-side bay
    s.chimney(2.5,0,6.4,8.6,0.7); s.box(-W2-1,W2+1,-D2-1.6,-D2,0,0.35,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.4m/total 7.6m from nomination form + photo proportion; Overture height None noted not solely relied on.",photo_credit="NRHP nomination Photos/Text PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
