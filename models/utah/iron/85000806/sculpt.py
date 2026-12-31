#!/usr/bin/env python3
"""Modena Elementary School (Off UT 56, Modena).
Evidence: Modena Elementary School 1935-36 WPA: narrow 1-story rock-faced ashlar, rectangular plan, symmetrical principal (east) facade, sharply pitched gable roof, central front entrance portico with elaborate decorative arch, sunburst wood inset, stone in portico gable with name 'Modena', 1936 keystone, boarded windows in photo, excellent original condition. Text description + Photo p.1 (east facade) viewed.
MATCH: Top candidate 725760ac (1.5 m, score 38.5, 238 m2) rotated outline with east portico notch; score>=34 with margin, size/orientation converge.
Frame u at 24 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above. Unseen elevations follow documented bay rhythm."""
import math, sys
from pathlib import Path
REF='85000806'; NAME='Modena Elementary School'; GERS='725760ac-d84c-49c8-bb93-40c7ebfdf569'
ANG=24; EAVE=3.8; TOTAL=6.2
WALL=[0.72, 0.64, 0.54, 1]; ROOF=[0.4, 0.36, 0.32, 1]; ACCENT=[0.17, 0.2, 0.23, 1]; TEXTURE='ashlar'
ANCHOR=(-113.92542225833334, 37.800119841666664)
FOOTPRINTS=[
 {'gersId': '725760ac-d84c-49c8-bb93-40c7ebfdf569', 'version': 3, 'outline': [[-113.9253878, 37.8001676], [-113.9254281, 37.8002406], [-113.9255212, 37.8002085], [-113.9254748, 37.8001244], [-113.9255121, 37.8001115], [-113.9254872, 37.8000664], [-113.9254467, 37.8000804], [-113.9254072, 37.8000087], [-113.9253195, 37.8000389], [-113.9253577, 37.8001082], [-113.9253462, 37.8001121], [-113.9253786, 37.8001708], [-113.9253878, 37.8001676]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, Builder, install_panelization
# Panelised walls: single-quad walls overpaint openings in painter renders and read as blank.
install_panelization(Builder,[True,1.6])
PTS=footprint_from_wkb('0103000000010000000d0000008347c08d397b5cc0cfa854e46be642402a13c8363a7b5cc039f7b2486ee642404d7045bd3b7b5cc098bd6c3b6de642406bd1a7fa3a7b5cc0a65df1796ae6424059631a973b7b5cc0a6d3ba0d6ae642407737aa2e3b7b5cc07150679368e642403baccb843a7b5cc0d615d80869e64240e8de1edf397b5cc0fb8161af66e6424078b6476f387b5cc08f83b7ac67e6424084a6800f397b5cc076210cf269e64240969e44df387b5cc02351c3126ae64240c5da2967397b5cc0699b2cff6be642408347c08d397b5cc0cfa854e46be64240',-113.92542225833334,37.800119841666664)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=1.8)
    def W(p,q,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win((p,q),t,w,h0,h1,kind)

    s.box(-4.3,5.3,-12.2,12.8,0,0.5,mat='trim')
    s.walls(-4.0,5.0,-11.9,12.5,0.5,3.8)
    s.roof_gable(-4.0,5.0,-11.9,12.5,3.8,6.2,axis='v',over=0.5)
    s.walls(5.0,6.4,-2.2,2.2,0.5,3.6)
    s.roof_gable(5.0,6.4,-2.2,2.2,3.6,5.0,axis='u',over=0.3)
 
    W((5.0,-11.9),(5.0,12.5),[0.14,0.30,0.70,0.86],1.7,1.1,3.2)
    W((6.4,-2.2),(6.4,2.2),[0.5],1.25,0.5,3.1,'arch')
    W((-4.0,-11.9),(-4.0,12.5),[0.2,0.45,0.7,0.9],1.4,1.1,3.2)
    W((-4.0,12.5),(5.0,12.5),[0.5],1.1,1.1,3.1)
    W((-4.0,-11.9),(5.0,-11.9),[0.5],1.1,1.1,3.1)
    s.win(((6.4,-2.2),(6.4,2.2)),0.5,0.95,3.35,4.35,'disc')
    s.steps(((6.4,-2.2),(6.4,2.2)),0.5,w=1.9,top=0.5,n=3)
 
    s.band(-4.0,5.0,-11.9,12.5,3.45,3.82,mat='trim',off=0.09)
    s.chimney(0.5,7.5,5.4,6.7,0.65,mat='wall')
    s.box(6.35,6.55,-0.75,0.75,4.35,4.8,mat='trim')

    # stage-5: elaborate central east portico - arch, sunburst, name stone, keystone, pilasters
    s.box(5.0,7.05,-2.65,2.65,0.5,3.9,mat='wall'); s.roof_gable(5.0,7.05,-2.65,2.65,3.9,5.65,axis='u',over=0.28)
    W((7.05,-2.65),(7.05,2.65),[0.5],1.65,0.5,3.45,'arch')
    s.win(((7.05,-2.65),(7.05,2.65)),0.5,1.15,3.75,4.8,'disc')
    s.box(7.0,7.22,-0.85,0.85,4.85,5.3,mat='trim'); s.box(7.0,7.24,-0.18,0.18,3.5,4.05,mat='trim')
    for v in (-2.45,2.45): s.box(6.78,7.12,v-0.24,v+0.24,0.5,3.9,mat='trim')
    s.steps(((7.05,-2.65),(7.05,2.65)),0.5,w=2.4,top=0.5,n=3)
    # symmetrical regular (boarded) windows: dark sash with horizontal board strips
    for v in (-8.65,-4.95,5.25,9.55):
        for h in (1.45,2.15,2.85): s.box(4.98,5.2,v-0.9,v+0.9,h,h+0.16,mat='trim')
    W((-4.0,-11.9),(-4.0,12.5),[0.32,0.58,0.82],1.4,1.1,3.2)
    W((-4.0,12.5),(5.0,12.5),[0.25,0.75],1.0,1.1,3.1); W((-4.0,-11.9),(5.0,-11.9),[0.25,0.75],1.0,1.1,3.1)
    # rock-faced ashlar coursing + bay pilasters dividing the long narrow plan
    for h in (1.35,2.2,3.05): s.band(-4.0,5.0,-11.9,12.5,h,h+0.09,mat='trim',off=0.045)
    for v in (-11.9,-6.9,-2.65,2.65,7.4,12.5):
        s.box(4.82,5.14,v-0.2,v+0.2,0.5,3.8,mat='trim'); s.box(-4.14,-3.82,v-0.2,v+0.2,0.5,3.8,mat='trim')
    s.win(((-4.0,12.5),(5.0,12.5)),0.5,0.8,4.3,5.1,'disc')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 3.8/sharp ridge 6.2 m from photo (1 story stone school); Overture height 4.3 m between.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
