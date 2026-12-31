#!/usr/bin/env python3
"""Curry, Abraham, House (406 N. Nevada St., Carson City).
Evidence: Abraham Curry House, 406 N Nevada (c.1871). NPS Text Section 7 + Photos viewed. Single-story symmetrical masonry, sandstone foundation, hip roof, Georgian/Greek Revival vernacular, oriented E to Nevada, seven-bay, original rectangle approx 36x55 ft slightly projecting pavilions centre of two long walls, narrow 40 ft rear addition L-plan, sandstone (E coursed ashlar, other random), 4/4 double-hung sandstone lintels/sills, E entrance + concrete terrace across E, rear shed roof, five brick chimneys perimeter, wooden modillion cornice, 16 ft ceilings.
MATCH: REASSIGNED: top 50dfb49a is St Peter's Church (duplicate GERS, kept by 78003215); chosen named d9750916 'Abraham Curry House' (287 m2, 20.6x14.1 m, 66.6 m from NRHP point) by name/address/size convergence. Flagged.
Frame u at 0 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="87000501"; NAME="Curry, Abraham, House"; GERS="d9750916-ed15-4082-8b7c-c8b95b9b24eb"
ANG=0; EAVE=5.6; TOTAL=7.9
WALL=[0.72, 0.6, 0.45, 1]; ROOF=[0.42, 0.39, 0.36, 1]; ACCENT=[0.28, 0.24, 0.2, 1]; TEXTURE="ashlar"
ANCHOR=(-119.76893175000001,39.165717650000005)
FOOTPRINTS=[
 {'gersId': 'd9750916-ed15-4082-8b7c-c8b95b9b24eb', 'version': 2, 'outline': [[-119.7690498, 39.1657813], [-119.7690512, 39.1656555], [-119.7688137, 39.165654], [-119.7688123, 39.1657798], [-119.7690498, 39.1657813]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000b4ffa61c38f15dc0e9e4565238954340c63c862238f15dc086730d3334954340df8d603e34f15dc0ce39782634954340cd50813834f15dc031abc14538954340b4ffa61c38f15dc0e9e4565238954340",-119.76893175000001,39.165717650000005)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(p,q,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win((p,q),t,w,h0,h1,kind)
    def sashE(x,ys,h0,h1,w=1.05):
        for y in ys:
            s.box(x-0.03,x+0.11,y-0.035,y+0.035,h0,h1,mat='trim')
            s.box(x-0.03,x+0.11,y-w/2,y+w/2,(h0+h1)/2-0.04,(h0+h1)/2+0.04,mat='trim')
            s.box(x-0.02,x+0.17,y-0.68,y+0.68,h1+0.02,h1+0.2,mat='accent')
            s.box(x-0.02,x+0.17,y-0.68,y+0.68,h0-0.2,h0-0.02,mat='accent')
    # Stage 5: seven-bay E facade, pavilions, terrace, modillions, rear L
    s.box(-10.6,10.6,-7.4,7.4,0,0.6,mat='trim')
    s.walls(-6,10,-7,7,0.6,5.6); s.walls(-10.3,-6,-7,0.5,0.6,4.5)
    s.roof_hip(-6,10,-7,7,5.6,7.9,5.5,over=0.6)
    s.roof_shed_u(-10.3,-6,-7,0.5,4.5,5.35,over=0.35)
    s.walls(-1,3,7,7.95,0.6,5.6,sides='NEW'); s.walls(-1,3,-7.95,-7,0.6,5.6,sides='ESW')
    s.roof_hip(-1,3,7,7.95,5.6,6.25,0.8,over=0.25); s.roof_hip(-1,3,-7.95,-7,5.6,6.25,0.8,over=0.25)
    s.box(10.0,11.9,-7.2,7.2,0.3,0.62,mat='trim')
    s.rail(((11.75,-7.0),(11.75,-1.4)),0.62,1.45,n=9); s.rail(((11.75,1.4),(11.75,7.0)),0.62,1.45,n=9)
    s.steps(((11.9,-7.2),(11.9,7.2)),0.5,w=2.8,top=0.62,n=2)
    ys=[-6.0,-4.0,-2.0,2.0,4.0,6.0]
    W((10,-7),(10,7),[(y+7)/14 for y in ys],1.05,1.5,4.35); sashE(10,ys,1.5,4.35)
    W((10,-7),(10,7),[0.5],1.45,0.68,3.95,'door')
    s.box(10.0,10.85,-1.05,1.05,4.05,4.3,mat='trim')
    for v in (-0.85,0.85): s.column(10.65,v,0.62,4.05,0.13)
    W((-6,-7),(10,-7),[0.13,0.34,0.66,0.88],1.05,1.5,4.35)
    W((10,7),(-6,7),[0.12,0.34,0.66,0.87],1.05,1.5,4.35)
    W((-1,7.95),(3,7.95),[0.5],1.1,1.5,4.35); W((-1,-7.95),(3,-7.95),[0.5],1.1,1.5,4.35)
    W((-10.3,-7),(-10.3,0.5),[0.3,0.7],1.0,1.4,3.9); W((-6,0.5),(-10.3,0.5),[0.5],1.0,1.4,3.9)
    s.band(-6,10,-7,7,5.12,5.6,mat='trim',off=0.17)
    s.brackets(((10.38,-7),(10.38,7)),5.14,n=16); s.brackets(((-6,-7.38),(10,-7.38)),5.14,n=18)
    s.brackets(((10,7.38),(-6,7.38)),5.14,n=18); s.brackets(((-6.38,7),(-6.38,-7)),5.14,n=14)
    for u,v in ((-5,-6.3),(9,-6.3),(-5,6.3),(9,6.3),(2,0)): s.chimney(u,v,6.5,8.35,0.8,mat='accent')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.6 m (16 ft ceilings + cornice) / hip ridge 7.9 m; candidate Overture 5.10 m ML close to eave.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
