#!/usr/bin/env python3
"""Naff House (92000957), Jct. of 3rd Ave. and Fir St., NW corner, Portland.
Evidence: c.1919 Prairie School 2.5-story brick, irregular plan single-story front section + recessed porch south, intersecting slate gable roofs spreading eaves, two tall interior brick chimneys + exterior stone chimney east, concrete foundation. South shed porch between gabled sections, west porch gable open on four rectangular brick columns, tiled steps/deck, sidelight entry, large fixed + Prairie muntin windows, enclosed east porch section pair doors, two bays pair 4-pane casements + transoms, second-story gables grouping five fixed + transoms, tripartite centre, shed dormer horizontal window, varied side windows, banks five tall fixed bedroom gable. Photo viewed SE: dark brick, stone chimney, slate. Photos PDF placeholder; plates in Text viewed.
MATCH: score 32.1, dist 7.9m, area 287.6m2, margin 16.3; nearest <=25m at 3rd/Fir NW corner, 16.2x20.8m fits irregular house; assumptive identity_held=true. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0deg from east, v 90deg CCW. No procedural generator; explicit dimensions from evidence."""
import math, sys
from pathlib import Path
REF="92000957"; NAME='Naff House'; GERS="38812df1-2968-400d-9945-e771ff03811f"
ANG=0; EAVE=7.0; TOTAL=10.8
WALL=[0.52, 0.3, 0.24, 1]; ROOF=[0.24, 0.26, 0.3, 1]; ACCENT=[0.2, 0.26, 0.3, 1]; TEXTURE="brick"
ANCHOR=(-91.50277069,33.23848957)
FOOTPRINTS=[{'gersId': '38812df1-2968-400d-9945-e771ff03811f', 'version': 4, 'outline': [[-91.5027102, 33.2384875], [-91.5027504, 33.2384882], [-91.502748, 33.2385824], [-91.5028794, 33.2385847], [-91.5028841, 33.2383999], [-91.5027125, 33.2383968], [-91.5027102, 33.2384875]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000661767672ce056c09d8026c2869e4040428303102de056c0afbd05c8869e40404888f2052de056c05ab33ade899e40404135142d2fe056c0b9e985f1899e40406bcbca402fe056c051ef4ee3839e404096b20c712ce056c04bbc4dc9839e4040661767672ce056c09d8026c2869e4040",-91.50277069,33.23848957)
T,_th=uv_transform(ANG)
def massing(s):
    s.walls(-7.5,7.5,-1,10.2,0,EAVE)
    s.roof_gable(-7.5,7.5,-1,10.2,EAVE,TOTAL,axis='v',over=0.65)
    s.roof_gable(-7.5,7.5,1.5,10.2,EAVE-0.4,TOTAL-0.7,axis='u',over=0.65)  # intersecting gable
    s.walls(-7.5,7.5,-10,-1,0,3.5)  # single-story front section
    s.roof_shed_v(-7.5,7.5,-10,-1,3.9,4.7,over=0.55)  # south shed porch roof
    s.walls(-7.5,-2.5,-10,-6,3.5,5.2); s.roof_gable(-7.5,-2.5,-10,-6,5.2,6.8,axis='v',over=0.45)  # west porch gable
def openings(s):
    F=((7.5,-10),(-7.5,-10)); U=((7.5,-1),(-7.5,-1)); Lf=((-7.5,10.2),(-7.5,-1)); Rt=((7.5,-1),(7.5,10.2)); Bk=((-7.5,10.2),(7.5,10.2))
    s.win(F,0.34,1.3,0.3,2.7,'door'); s.win(F,0.58,2.2,0.9,2.8); s.win(F,0.82,1.5,0.9,2.8)
    for t in (0.18,0.5,0.82): s.win(U,t,1.7,4.2,6.5)
    for seg in (Lf,Rt):
        for t in (0.22,0.5,0.78): s.win(seg,t,1.15,1.0,2.9); s.win(seg,t,1.15,4.2,6.4)
    for t in (0.25,0.5,0.75): s.win(Bk,t,1.15,1.0,2.9); s.win(Bk,t,1.15,4.2,6.4)
    for u in (-7.0,-5.6,-4.2,-2.9): s.box(u-0.28,u+0.28,-10.25,-9.7,0,3.5,mat='wall')  # four brick porch columns
def refine(s):
    s.chimney(-3.5,5,8.5,11.6,0.95); s.chimney(3.0,7,8.5,11.6,0.95)
    s.box(7.5,8.35,-4.5,-3.3,0,8.8,mat='trim')  # exterior stone chimney east
    s.dormer(0,-0.4,'S',7.5,w=2.4,h=1.15,depth=1.5)  # shed dormer read as gable dormer form
    s.steps(((-3.6,-10),(-1.4,-10)),0.5,w=2.0,top=0.35,n=3)
    s.band(-7.5,7.5,-1,10.2,6.7,7.0,mat='trim',off=0.09)
def build():
    s=UVSculptor(PTS,T,_th)
    massing(s); openings(s); refine(s)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.0m/total 10.8m from nomination form, story count and photo proportion; Overture height 5.727944850921631 not used as eave.",photo_credit="NRHP nomination Text PDF photo plates")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
