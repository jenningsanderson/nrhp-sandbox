#!/usr/bin/env python3
"""Brown, Dr. Flavius, House (Old Wilderness Rd., Summersville).
Evidence: Neoclassical Revival house c.1925, 2-story c.2400 sq ft, German siding, stone foundation, west main facade six 6/1 sash second floor and 9/1 first in two groups of three, two-story gabled portico with slender Doric columns, entrance transom/sidelights, north 1-story hip porch, east rear near-copy with enclosed porch, brick chimneys. Photos: white siding, hip roof, tall central portico with pediment and semicircular attic window.
MATCH: Dist 0.8 m score 39.2, 139.1 m2 stepped footprint incl. portico/porch projections; accepted.
Frame u at 105 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="02001053"; NAME='Brown, Dr. Flavius, House'; GERS="325842ea-bcf1-4aa2-9be5-12b12699edd4"
ANG=105; EAVE=6.4; TOTAL=8.6
WALL=[0.92, 0.9, 0.84, 1]; ROOF=[0.3, 0.3, 0.32, 1]; ACCENT=[0.16, 0.2, 0.24, 1]; TEXTURE="siding"
ANCHOR=(-80.8499047125, 38.277193600000004)
FOOTPRINTS=[
 {'gersId': '325842ea-bcf1-4aa2-9be5-12b12699edd4', 'version': 2, 'outline': [[-80.8499175, 38.2771704], [-80.8499063, 38.2771363], [-80.8497979, 38.2771582], [-80.8498355, 38.2772725], [-80.8499507, 38.2772492], [-80.8499347, 38.2772003], [-80.8499527, 38.2771966], [-80.8499424, 38.2771653], [-80.8499175, 38.2771704]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import Builder, UVSculptor, footprint_from_wkb, install_panelization, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000900000014b35e0c653654c0aab5d5517a23434085ca64dd643654c06984c83379234340682dbb16633654c0bc687eeb79234340b5de6fb4633654c043ca4faa7d23434096ed9e97653654c0cc6bdbe67c234340140f8354653654c07f78a74c7b234340676902a0653654c0fdc79d2d7b234340f6dece74653654c0038b0d277a23434014b35e0c653654c0aab5d5517a234340",-80.8499047125,38.277193600000004)
T,_th=uv_transform(ANG)
install_panelization(Builder,[True,2.2])
def build():
    s=UVSculptor(PTS,T,_th,gable_panel_step=2.2)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)

    s.box(-6.1,7.0,-8.0,2.3,0,0.7,mat='trim')
    s.walls(-6.1,7.0,-8.0,2.3,0.7,6.4)
    s.roof_hip(-6.1,7.0,-8.0,2.3,6.4,8.6,inset=3.4,over=0.4)
    s.box(-2.2,1.4,2.3,4.0,0.7,1.0,mat='trim')
    for u in (-1.9,1.1): s.column(u,3.8,1.0,6.2,r=0.17)
    s.roof_gable(-2.4,1.6,2.1,4.2,6.2,7.7,axis='v',over=0.2)
    s.box(7.0,8.0,-6.5,-1.5,0.7,1.0,mat='trim'); s.roof_hip(6.9,8.1,-6.6,-1.4,3.6,4.5,inset=0.7,over=0.15)
    for v in (-6.2,-4.0,-1.8): s.column(7.85,v,1.0,3.6,r=0.11)
    W(((-6.1,2.3),(7.0,2.3)),[0.12,0.24,0.36,0.64,0.76,0.88],0.9,1.3,3.5)
    W(((-6.1,2.3),(7.0,2.3)),[0.12,0.24,0.36,0.5,0.64,0.76,0.88],0.85,4.2,6.0)
    W(((-6.1,2.3),(7.0,2.3)),[0.5],1.5,0.7,3.4,'door')
    W(((-2.2,4.0),(1.4,4.0)),[0.5],0.9,6.35,7.05,'arch')
    W(((-6.1,-8.0),(7.0,-8.0)),[0.15,0.3,0.45,0.65,0.85],0.9,1.3,3.5); W(((-6.1,-8.0),(7.0,-8.0)),[0.15,0.3,0.45,0.65,0.85],0.85,4.2,6.0)
    W(((7.0,-8.0),(7.0,2.3)),[0.25,0.75],0.9,4.2,6.0); W(((-6.1,2.3),(-6.1,-8.0)),[0.3,0.7],0.9,1.3,3.5); W(((-6.1,2.3),(-6.1,-8.0)),[0.3,0.7],0.85,4.2,6.0)
    s.band(-6.1,7.0,-8.0,2.3,6.05,6.4,mat='trim',off=0.08)
    s.chimney(4.8,-6.8,6.4,9.2,w=0.85); s.chimney(-4.5,-1.0,6.4,9.0,w=0.8)
    s.steps(((-2.2,4.0),(1.4,4.0)),0.5,w=2.2,top=1.0,n=4)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.4 m / total 8.6 m from nomination description + photo proportion; Overture height 8.627556800842285 not used as eave.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=1,texture_from_stage=1,wall_color_from_stage=1))
if __name__=="__main__":
    main()
