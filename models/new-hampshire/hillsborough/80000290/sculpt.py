#!/usr/bin/env python3
"""All Saints' Church (80000290), 51 Concord St., Peterborough.
Evidence read/viewed: NPS nomination Section 7 text + Photos PDF (cache-hillsborough-3). Peterborough granite rough ashlar Norman/Early English cruciform church, altar east, equal transepts, apsidal chancel + small apsidal lady chapel east of south transept, square central tower over crossing two recessed lancets per side plain parapet, tall lancets, wagon-wheel rose over west entrance, corner buttresses west. Photos frontal (rose/arched door/transept roofs) + side (tower, nave lancets). Rectory south / vestry north are separate candidates, rejected.
MATCH: assumptive reassigned: REJECT top 84610f06 (north, vestry with east ell) and 7b26e441 (southwest rectory); chosen 1383c53b score25.8 dist14.2 area329 east/set-back cruciform-diagonal footprint between rectory/vestry, photo2 facing SE; identity_held=true. GERS 1383c53b-f017-4f25-8388-03c0c9d35e75 v2 score25.8 dist14.2m area328.6m2, Overture 2026-12-16.0. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u at -11.7deg from east, dimensions explicit in build(). No procedural generator.
Heights eave 6.0m total 15.0m from nomination form/photo proportion.
"""
import math, sys
from pathlib import Path
REF="80000290"; NAME="All Saints' Church"; GERS="1383c53b-f017-4f25-8388-03c0c9d35e75"
ANG=-11.7; EAVE=6.0; TOTAL=15.0
WALL=[0.62, 0.6, 0.56, 1]; ROOF=[0.28, 0.3, 0.34, 1]; ACCENT=[0.2, 0.22, 0.3, 1]; TEXTURE="ashlar"
ANCHOR=(-71.94575079583333, 42.880514812499996)
FOOTPRINTS=[{'gersId': '1383c53b-f017-4f25-8388-03c0c9d35e75', 'version': 2, 'outline': [[-71.9458168, 42.8805765], [-71.9459396, 42.8805966], [-71.9459509, 42.8805594], [-71.9459605, 42.8805282], [-71.9458391, 42.8805082], [-71.9458514, 42.8804681], [-71.9458, 42.8804597], [-71.9458056, 42.8804414], [-71.945785, 42.880438], [-71.9457616, 42.8804342], [-71.9457554, 42.8804543], [-71.9457279, 42.8804498], [-71.9457162, 42.8804881], [-71.9456549, 42.880478], [-71.9456373, 42.8804789], [-71.9456246, 42.8804869], [-71.945617, 42.880495], [-71.9456185, 42.8805082], [-71.9456291, 42.88052], [-71.9456642, 42.8805257], [-71.9456357, 42.8806188], [-71.9457062, 42.8806304], [-71.945716, 42.8805982], [-71.9458056, 42.8806129], [-71.9458168, 42.8805765]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000190000007900304388fc51c0259012bbb6704540727f3f468afc51c001fcae63b7704540cbc7a4758afc51c0bb97a02bb6704540b3b3e89d8afc51c0561ae725b5704540cc71b8a088fc51c00f6e217eb47045400d784fd488fc51c0ec55bf2db3704540a323b9fc87fc51c0167948e7b2704540ea17361488fc51c0b185c54db27045400803cfbd87fc51c0ec134031b27045400274a95b87fc51c0d5a35f11b2704540fc40a84187fc51c0b00ffcb9b27045408b5a50ce86fc51c087623c94b270454009933d9d86fc51c0330285d5b37045405633219c85fc51c07a6ccb80b37045402d584f5285fc51c0b6285888b3704540c2d20a1d85fc51c0390774cbb3704540aa622afd84fc51c051a5660fb470454086ff740385fc51c00f6e217eb470454057a9ea2f85fc51c0a9bc1de1b4704540dfff22c385fc51c0cd64ee10b5704540865b994b85fc51c0131fe91db8704540f7274c7386fc51c084ee377fb870454074d3669c86fc51c04ff51a71b7704540ea17361488fc51c0c6f76aecb77045407900304388fc51c0259012bbb6704540",-71.94575079583333,42.880514812499996)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-17,-6,-2.2,5.7,0,6.0); s.roof_gable(-17,-6,-2.2,5.7,6.0,9.6,axis='u',over=0.3)
    s.walls(-7,1,5.7,13.2,0,5.6); s.roof_gable(-7,1,5.7,13.2,5.6,8.8,axis='v',over=0.3)
    s.walls(-7,3.4,-8.9,-2.2,0,5.6); s.roof_gable(-7,3.4,-8.9,-2.2,5.6,8.8,axis='v',over=0.3)
    s.walls(1,8.5,-2.4,2.6,0,6.0); s.roof_gable(1,8.5,-2.4,2.6,6.0,9.4,axis='u',over=0.3)
    s.cyl(8.5,0.1,2.6,0,6.0,mat='wall'); s.cone(8.5,0.1,2.9,6.0,9.2,mat='roof',seg=10)
    s.walls(-6,1,-2.2,5.7,0,15.0)

    s.win(((-17,5.7),(-17,-2.2)),0.5,3.2,5.2,8.4,'disc')
    s.win(((-17,5.7),(-17,-2.2)),0.5,1.5,0.2,3.4,'arch')
    for u in (-14.5,-11.5,-8.5):
        s.win(((-17,-2.2),(-6,-2.2)),(u+17)/11,0.75,1.6,4.8,'gothic')
        s.win(((-6,5.7),(-17,5.7)),(-6-u)/11,0.75,1.6,4.8,'gothic')
    for u in (3,5.5): s.win(((1,-2.4),(8.5,-2.4)),(u-1)/7.5,0.75,1.6,4.8,'gothic'); s.win(((8.5,2.6),(1,2.6)),(8.5-u)/7.5,0.75,1.6,4.8,'gothic')
    s.win(((-7,13.2),(1,13.2)),0.5,1.1,1.6,5.2,'gothic')
    s.win(((3.4,-8.9),(-7,-8.9)),0.5,1.1,1.6,5.2,'gothic')
    for seg in [((-6,-2.2),(1,-2.2)),((1,5.7),(-6,5.7)),((-6,5.7),(-6,-2.2)),((1,-2.2),(1,5.7))]:
        s.win(seg,0.35,0.65,11.2,13.8,'gothic'); s.win(seg,0.65,0.65,11.2,13.8,'gothic')

    s.band(-6,1,-2.2,5.7,14.4,15.0,mat='trim',off=0.14)
    s.band(-6,1,-2.2,5.7,9.8,10.2,mat='trim',off=0.1)
    for u,v in [(-16.8,-2),(-16.8,5.5)]: s.box(u-0.45,u+0.45,v-0.45,v+0.45,0,6.4,mat='wall')
    s.box(-17.2,-16.8,1.2,2.3,9.6,10.7,mat='trim')
    s.steps(((-17,5.7),(-17,-2.2)),0.5,w=2.4,top=0.35,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.0m/total 15.0m from nomination form + photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
