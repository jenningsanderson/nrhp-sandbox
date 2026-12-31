#!/usr/bin/env python3
"""Union Chapel (08001411), 220 Sawmill Rd., Hillsborough.
Evidence: NPS Text (photos embedded, viewed): 1886-87 wood-frame gable-front 48x27ft Stick/Queen Anne chapel, granite foundation, basement exposed sides/rear, asphalt roof, finial at front ridge, brick rear chimney, clapboard, vergeboard front eave, windows grouped in threes with bracketed sills/shed roofs, 9x9ft tower NW corner with hip-roof open belfry, louvered openings, pent roof, finial/weathervane.
MATCH: confident: score34.0 dist6.0 area160.6 (9.3x17.4m vs 27x48ft+tower), next candidate 259m. Overture 2026-12-16.0. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0deg from east. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="08001411"; NAME='Union Chapel'; GERS="13e4bdbd-893a-49a8-89dd-6d5d641e9d1a"
ANG=0; EAVE=5.5; TOTAL=13.5
WALL=[0.93, 0.91, 0.85, 1]; ROOF=[0.3, 0.29, 0.3, 1]; ACCENT=[0.45, 0.3, 0.22, 1]; TEXTURE="clapboard"
ANCHOR=(-71.94383450000001, 43.1126735)
FOOTPRINTS=[{'gersId': '13e4bdbd-893a-49a8-89dd-6d5d641e9d1a', 'version': 4, 'outline': [[-71.943892, 43.112752], [-71.943892, 43.112595], [-71.943777, 43.112595], [-71.943777, 43.112752], [-71.943892, 43.112752]]}]
UVPTS=[(-4.67, 8.68), (-4.67, -8.68), (4.67, -8.68), (4.67, 8.68)]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000030bdfdb968fc51c0804754a86e8e454030bdfdb968fc51c0b8585183698e4540e36da5d766fc51c0b8585183698e4540e36da5d766fc51c0804754a86e8e454030bdfdb968fc51c0804754a86e8e4540",-71.94383450000001,43.1126735)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)

    s.walls(-4.1,4.1,-7.3,7.3,0,5.5); s.roof_gable(-4.1,4.1,-7.3,7.3,5.5,8.6,axis='v',over=0.35)
    s.walls(-4.7,-1.9,4.9,8.7,0,9.0); s.box(-4.9,-1.7,4.7,8.9,9.0,9.5,mat='roof')
    s.pyramid(-3.3,6.8,1.9,1.9,11.2,13.5)


    for t in (0.3,0.5,0.7): s.win(((-1.5,7.3),(4.1,7.3)),t,0.85,2.6,5.0)
    s.win(((-1.5,7.3),(4.1,7.3)),0.5,0.8,5.6,6.8)
    s.win(((-4.7,8.7),(-1.9,8.7)),0.5,1.1,0.4,2.8,'door')
    for seg in [((4.1,-7.3),(4.1,7.3)),((-4.1,7.3),(-4.1,-7.3))]:
        for t in (0.22,0.3,0.38,0.62,0.7,0.78): s.win(seg,t,0.8,2.6,5.0)
        for t in (0.3,0.7): s.win(seg,t,0.9,0.5,1.7)
    for t in (0.35,0.65): s.win(((4.1,-7.3),(-4.1,-7.3)),t,0.9,2.6,4.8)
    s.win(((4.1,0),(4.1,7.3)),0.15,1.0,0.4,2.4,'door')


    for u,v in [(-4.5,5.1),(-2.1,5.1),(-4.5,8.5),(-2.1,8.5)]: s.column(u,v,9.5,11.2,0.12)
    s.box(-4.9,-1.7,4.7,8.9,11.0,11.3,mat='trim'); s.column(-3.3,6.8,13.5,14.2,0.05,mat='accent')
    s.band(-4.1,4.1,-7.3,7.3,0,1.8,mat='accent',off=0.07)
    s.box(-1.8,4.3,7.3,7.75,5.15,5.35,mat='roof')
    s.brackets(((-4.1,7.65),(4.1,7.65)),5.5,n=9)
    s.chimney(0,-7.6,0,7.6,w=0.9,mat='accent'); s.column(0,7.3,8.6,9.4,0.06,mat='trim')
    s.steps(((-4.7,8.7),(-1.9,8.7)),0.5,w=1.8,top=0.4,n=3)

    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.5m/total 13.5m from nomination form/story count + photo proportion; no Overture height used.",photo_credit="NRHP nomination / NH DHR / Mapillary CC BY-SA where noted in README")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
