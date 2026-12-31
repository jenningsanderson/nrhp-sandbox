#!/usr/bin/env python3
"""Chester Congregational Church (86001231), 4 Chester St., Chester.
Evidence read/viewed: NPS nomination Section 7 text + Photos PDF (text+photos). Greek Revival rectangular wooden church 40x75ft granite rubble foundation gable asphalt roof, SW gable facade temple front 3 bays 4 flush piers recessed panels, central paired 6-panel doors, flanking paired 1/1 windows, 3 gallery windows above, architrave/cornice pediment triangular louvered fan, side elevations 3 high paired 6/6 windows louvered blinds, rear organ shed arched windows +12/12 attic, 3-stage tower SW ridge: square clock stage, belfry corner piers pediments louvered panels, diagonal 4-sided spire weathervane. Photo front/east viewed.
MATCH: Chosen ade530cd score82.8 dist4.1m name 'Chester Congregational & Baptist Church' 345.8m2 (40x75ft=279m2 + tower/foundation); rejected aff54958 Vestry NW. Confident.
Frame: u width 23m at 54.6deg, v depth 13m. Anchor = footprint ring vertex-mean, never NRHP point.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="86001231"; NAME="Chester Congregational Church"; GERS="ade530cd-9c4c-489b-a925-d856e1481669"
ANG=54.6; EAVE=7; TOTAL=17; W=23; D=13
WALL=[0.93, 0.92, 0.88, 1]; ROOF=[0.34, 0.34, 0.36, 1]; ACCENT=[0.2, 0.22, 0.24, 1]; TEXTURE="clapboard"
ANCHOR=(-71.2568969, 42.95766725)
FOOTPRINTS=[{'gersId': 'ade530cd-9c4c-489b-a925-d856e1481669', 'version': 3, 'outline': [[-71.2570555, 42.9576179], [-71.2569075, 42.9575414], [-71.2567383, 42.9577166], [-71.2568863, 42.9577931], [-71.2570555, 42.9576179]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000007270e99873d051c038482d39937a454037a6272c71d051c074c872b7907a45405c887a666ed051c00ceb2175967a454097523cd370d051c0d06adcf6987a45407270e99873d051c038482d39937a4540",-71.2568969,42.95766725)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-11.5,11.5,-6.2,6.2,0,EAVE); s.roof_gable(-11.5,11.5,-6.2,6.2,EAVE,10.6,axis='u',over=0.45)
    s.walls(-13.2,-9.8,-2.2,2.2,0,11.0); s.walls(-12.9,-10.1,-1.9,1.9,11.0,13.2)
    s.pyramid(-11.5,0,2.0,2.0,13.2,TOTAL)
    s.walls(11.5,13.2,-2,2,0,3.8); s.roof_shed_u(11.5,13.2,-2,2,4.4,3.8,over=0.25)
    s.win(((-11.5,-6.2),(-11.5,6.2)),0.5,2.2,0.5,3.6,'door')
    for v in (-4.2,4.2): s.win(((-11.5,-6.2),(-11.5,6.2)),(v+6.2)/12.4,1.5,1.2,3.8,'rect')
    for v in (-4.2,0,4.2): s.win(((-11.5,-6.2),(-11.5,6.2)),(v+6.2)/12.4,1.3,4.4,6.7,'rect')
    for u in (-6,0,6):
     s.win(((-11.5,6.2),(11.5,6.2)),(u+11.5)/23,1.7,2.2,5.8,'rect'); s.win(((-11.5,-6.2),(11.5,-6.2)),(u+11.5)/23,1.7,2.2,5.8,'rect')
    s.win(((-13.2,-2.2),(-13.2,2.2)),0.5,1.5,8.6,10.4,'disc'); s.win(((-12.9,-1.9),(-12.9,1.9)),0.5,1.4,11.35,12.9,'rect')
    s.win(((11.5,-6.2),(11.5,6.2)),0.5,1.1,7.6,9.3,'rect')
    s.band(-11.5,11.5,-6.2,6.2,6.55,7.0,mat='trim',off=0.12)
    for v in (-6,-2,2,6): s.box(-11.75,-11.45,v-0.45,v+0.45,0,7.0,mat='trim')
    s.box(-13.35,-13.15,-1.0,1.0,11.0,11.35,mat='trim'); s.cyl(-11.5,0,0.07,16.8,17.7,mat='trim')
    s.steps(((-11.5,-6.2),(-11.5,6.2)),0.5,w=2.6,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7m/total 17m from nomination form, photo proportion and footprint scale.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
