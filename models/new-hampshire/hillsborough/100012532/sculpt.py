#!/usr/bin/env python3
"""First Unitarian Congregational Church (100012532), 586 Isaac Frye Highway, Wilton.
Evidence: Not digitized at NPS (placeholder PNG); no Mapillary pano. NH DHR release: dedicated 1861, two-story clapboard Greek+Gothic Revival, symmetrical facade pedimented central entrance in gable end, centered two-tier bell tower clapboarded narrow corner boards, octagonal wooden spire weathervane ball finial, composite gothic-arched window with quatrefoil in circular enclosure, 1924 1.5-story rear Sunday-school wing.
MATCH: confident point-in-footprint: score107.9 dist0 area304.4 (23.2x13.4m), next 71m. Overture 2026-12-16.0. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 16deg from east. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="100012532"; NAME='First Unitarian Congregational Church'; GERS="1f7c019a-c904-4780-958d-91b7666d79b2"
ANG=16; EAVE=7.5; TOTAL=19.0
WALL=[0.94, 0.93, 0.89, 1]; ROOF=[0.3, 0.3, 0.32, 1]; ACCENT=[0.5, 0.42, 0.3, 1]; TEXTURE="clapboard"
ANCHOR=(-71.776612, 42.83154505)
FOOTPRINTS=[{'gersId': '1f7c019a-c904-4780-958d-91b7666d79b2', 'version': 2, 'outline': [[-71.776499, 42.8316321], [-71.7767711, 42.8315739], [-71.776725, 42.831458], [-71.7764529, 42.8315162], [-71.776499, 42.8316321]]}]
UVPTS=[(11.52, 6.71), (-11.61, 6.65), (-11.52, -6.71), (11.61, -6.65)]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000001c98dc28b2f151c0e3e6afeb726a454097be219eb6f151c0855a7803716a4540143fc6dcb5f151c0b0ff3a376d6a454099188167b1f151c00f8c721f6f6a45401c98dc28b2f151c0e3e6afeb726a4540",-71.776612,42.83154505)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)

    s.walls(-11.6,7,-6.7,6.7,0,7.5); s.roof_gable(-11.6,7,-6.7,6.7,7.5,11.2,axis='u',over=0.4)
    s.walls(7,11.6,-5,5,0,5.5); s.roof_gable(7,11.6,-5,5,5.5,8.2,axis='u',over=0.3)
    s.walls(-11.6,-8.2,-2.2,2.2,7.5,11.5); s.walls(-11.2,-8.6,-1.8,1.8,11.5,14.2)
    s.cone(-9.9,0,2.3,14.2,19.0,seg=8)


    for seg in [((-11.6,6.7),(7,6.7)),((7,-6.7),(-11.6,-6.7))]:
        for t in (0.2,0.42,0.64,0.86): s.win(seg,t,1.15,2.0,6.4,'gothic')
    s.win(((-11.6,6.7),(-11.6,-6.7)),0.5,1.7,0.4,3.2,'door')
    s.win(((-11.6,6.7),(-11.6,-6.7)),0.16,1.1,2.0,5.6,'gothic'); s.win(((-11.6,6.7),(-11.6,-6.7)),0.84,1.1,2.0,5.6,'gothic')
    s.win(((-11.6,6.7),(-11.6,-6.7)),0.5,1.9,4.2,7.2,'gothic')
    s.win(((-11.6,6.7),(-11.6,-6.7)),0.5,1.0,7.4,8.4,'disc')
    for seg in [((-11.2,1.8),(-8.6,1.8)),((-8.6,-1.8),(-11.2,-1.8)),((-11.2,1.8),(-11.2,-1.8))]:
        s.win(seg,0.5,1.3,12.0,13.8,'gothic')
    for t in (0.3,0.7): s.win(((7,5),(11.6,5)),t,1.0,1.6,4.2); s.win(((11.6,-5),(7,-5)),t,1.0,1.6,4.2)


    s.box(-12.7,-11.6,-1.9,1.9,3.5,3.8,mat='trim'); s.roof_gable(-12.7,-11.6,-1.9,1.9,3.8,4.7,axis='u',over=0.15)
    s.column(-12.5,-1.6,0.4,3.5,0.12); s.column(-12.5,1.6,0.4,3.5,0.12)
    s.band(-11.6,7,-6.7,6.7,7.1,7.5,mat='trim',off=0.1); s.band(-11.6,7,-6.7,6.7,0,0.7,mat='accent',off=0.07)
    s.steps(((-11.6,6.7),(-11.6,-6.7)),0.5,w=2.8,top=0.4,n=3); s.column(-9.9,0,19.0,19.8,0.05,mat='accent')

    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.5m/total 19.0m from nomination form/story count + photo proportion; no Overture height used.",photo_credit="NRHP nomination / NH DHR / Mapillary CC BY-SA where noted in README")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
