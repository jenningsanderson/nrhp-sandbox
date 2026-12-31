#!/usr/bin/env python3
"""First Congregational Church of Boscawen (82001689), King St. Boscawen.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (text+photos).
1799/1839 Greek Revival frame church 44x70ft, high brick basement/town hall extending beyond rear (north) wall under low roof, south gable temple front: Doric corner pilasters, entablature/pediment, pair doors flanked by 12/12 windows, three 12/12 above, broad 7 granite steps; sides three widely spaced 16/16 windows; rear shed extension + 12/12 gable window; three-stage steeple at front ridge: square panelled stage, belfry openings with Doric corner pilasters, octagonal spire/finial/weathervane; three chimneys (front corners + rear). Photos viewed: east side and south front.
MATCH: Chosen 455a9eca v2 score53.0 dist3.6m area457.6m2, Overture name Boscawen Congregational Church; confident. Main block u-1..19.9 x v-2..11.9 = 20.9x13.9m matches 70x44ft; NW appendage u-10.7..-1 is rear basement/selectmen extension, modelled low. Rejected ce2d9b82 62.5m2 house 33.8m.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at -45.4deg.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='82001689'; NAME='First Congregational Church of Boscawen'; GERS='455a9eca-d345-4f6d-a27a-d6a0a5ce3f0c'
ANG=-45.4; EAVE=7.8; TOTAL=21.5
WALL=[0.94, 0.93, 0.89, 1]; ROOF=[0.3, 0.3, 0.32, 1]; ACCENT=[0.25, 0.25, 0.27, 1]; TEXTURE='clapboard'
ANCHOR=(-71.62895735, 43.3219687375)
FOOTPRINTS=[
 {'gersId': '455a9eca-d345-4f6d-a27a-d6a0a5ce3f0c', 'version': 2, 'outline': [[-71.6290485, 43.3220038], [-71.6290854, 43.3219775], [-71.6290259, 43.3219334], [-71.6289848, 43.3219626], [-71.6288036, 43.3218282], [-71.6286807, 43.321916], [-71.6289465, 43.3221131], [-71.6290834, 43.3220153], [-71.6290485, 43.3220038]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000900000043c6a35442e851c00718a76b37a9454007d968ef42e851c02046088f36a945409135d9f541e851c0bb3e181d35a94540976b764941e851c07fc40a1236a94540da6674513ee851c01cf79caa31a945401788f94d3ce851c09207228b34a94540c11bd2a840e851c07d0e87003ba94540375d05e742e851c0e3271fcc37a9454043c6a35442e851c00718a76b37a94540',-71.62895735,43.3219687375)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-1,19.9,-2,11.9,1.6,7.8); s.roof_gable(-1,19.9,-2,11.9,7.8,11.6,axis='u',over=0.35)
    s.walls(-10.7,-1,-2,11.9,0,3.4); s.roof_shed_u(-10.7,-1,-2,11.9,3.4,4.6,over=0.25)
    s.band(-1,19.9,-2,11.9,0,1.6,mat='accent',off=0.08)
    s.walls(14.6,17.6,3.45,6.45,10.2,14.2,mat='trim'); s.box(14.35,17.85,3.2,6.7,14.2,14.65,mat='trim')
    s.walls(15.0,17.2,3.85,6.05,14.65,17.3,mat='trim'); s.cone(16.1,4.95,1.75,17.3,21.2,seg=8)
    F=((19.9,-2),(19.9,11.9))
    s.win(F,0.5,1.9,1.6,4.6,'door')
    for t in (0.22,0.78): s.win(F,t,1.1,2.1,4.7)
    for t in (0.25,0.5,0.75): s.win(F,t,1.1,5.3,7.3)
    for t in (0.25,0.5,0.75):
     s.win(((-1,-2),(19.9,-2)),t,1.3,3.0,6.6); s.win(((19.9,11.9),(-1,11.9)),t,1.3,3.0,6.6)
    s.win(((-1,-2),(-1,11.9)),0.5,1.0,8.4,10.2)
    for t in (0.3,0.7): s.win(((-1,11.9),(-10.7,11.9)),t,1.1,0.7,2.5,'door')
    for seg in [((15.0,6.05),(17.2,6.05)),((17.2,3.85),(15.0,3.85)),((17.2,6.05),(17.2,3.85)),((15.0,3.85),(15.0,6.05))]:
     s.win(seg,0.5,1.15,15.0,17.0,'arch')
    s.band(-1,19.9,-2,11.9,7.25,7.8,mat='trim',off=0.12)
    for vv in (-1.7,11.6): s.box(19.55,20.05,vv-0.35,vv+0.35,1.6,7.8,mat='trim')
    s.box(19.75,20.15,2.6,7.3,4.65,5.0,mat='trim')
    s.steps(F,0.5,w=4.2,top=1.6,n=7)
    s.chimney(18.6,-0.6,9.5,12.3,0.8,mat='accent'); s.chimney(18.6,10.5,9.5,12.3,0.8,mat='accent')
    s.chimney(-1.6,4.95,4.0,8.6,0.8,mat='accent')
    s.cyl(16.1,4.95,0.07,21.2,21.9,mat='accent',seg=6); s.box(15.65,16.55,4.9,5.0,21.55,21.7,mat='accent')
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.8m/total 21.5m from nomination form/dimensions + photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
