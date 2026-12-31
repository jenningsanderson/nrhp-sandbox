#!/usr/bin/env python3
"""Willard House (86002166), 114 W. Main, Cottonwood.
Evidence: c1886-90 2-story brick Queen Anne Willard House, cross-gable roof (asbestos shingles over wood), shed-roof rear addition, 2/2 wood windows with blind arches and hooded crowns, central entry, porch on concrete base with shed roof and four wood posts (original porch gabled), brackets, fireplaces/rebricked chimney. Photo p.1 viewed: front cross-gable, full porch, chimney.
MATCH: nearest 26.1, 13.9m, 300m2 irregular; house ~40x30ft so footprint merged with additions/garage; modelled cross-gable sub-blocks inside outline, assumptive. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0deg from east; openings placed on modelled sub-block walls, never bbox.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="86002166"; NAME='Willard House'; GERS="c9928a16-19f0-4440-9181-e6d44b958226"
ANG=0; EAVE=6.0; TOTAL=8.8
WALL=[0.58, 0.34, 0.26, 1]; ROOF=[0.42, 0.42, 0.44, 1]; ACCENT=[0.93, 0.9, 0.82, 1]; TEXTURE="brick"
ANCHOR=(-112.02935531666667,34.75033413333333)
FOOTPRINTS=[{'gersId': 'c9928a16-19f0-4440-9181-e6d44b958226', 'version': 2, 'outline': [[-112.0292728, 34.7502744], [-112.0292579, 34.7503569], [-112.0292634, 34.7503576], [-112.0292568, 34.7503962], [-112.0293035, 34.7504026], [-112.0293032, 34.750404], [-112.0294562, 34.7504229], [-112.0294785, 34.7502998], [-112.0294695, 34.7502987], [-112.0294775, 34.7502617], [-112.0293658, 34.7502498], [-112.0293587, 34.750285], [-112.0292728, 34.7502744]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000d00000064aa059bdf015cc05583d5fd0860414094e9865cdf015cc0fae9e4b10b604140117e9873df015cc00c27c4b70b604140e1cbe957df015cc0760591fb0c604140228ac91be0015cc0acea40310d604140c36a871ae0015cc0d064ff3c0d60414086ea419ce2015cc0b1d58adb0d604140d95bcaf9e2015cc00199e7d209604140b0ae0ad4e2015cc09c5dadc909604140f19d98f5e2015cc07f784c9308604140bca71721e1015cc04f6a792f0860414099165003e1015cc0f5d6c0560960414064aa059bdf015cc05583d5fd08604140",-112.02935531666667,34.75033413333333)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-7.5,5.0,-6.0,6.5,0,EAVE); s.roof_gable(-7.5,5.0,-6.0,6.5,EAVE,TOTAL-0.6,axis='u',over=0.4)
    s.walls(-4.5,1.5,2.0,9.3,0,EAVE); s.roof_gable(-4.5,1.5,2.0,9.3,EAVE,TOTAL,axis='v',over=0.4)
    s.walls(1.0,8.6,-6.4,2.4,0,3.2); s.roof_shed_v(1.0,8.6,-6.4,2.4,3.9,3.2,over=0.3)
    F=((-4.5,9.3),(1.5,9.3)); N=((-7.5,6.5),(-4.5,6.5)); N2=((1.5,6.5),(5.0,6.5))
    W=((-7.5,6.5),(-7.5,-6.0)); Sth=((5.0,-6.0),(-7.5,-6.0)); E=((8.6,-6.4),(8.6,2.4))
    s.win(F,0.5,1.1,0.15,2.6,'door')
    for t in (0.18,0.82): s.win(F,t,0.9,1.0,2.7,'arch'); s.win(F,t,0.9,3.9,5.6,'arch')
    s.win(F,0.5,0.9,3.9,5.6,'arch'); s.win(F,0.5,0.7,6.8,7.9,'arch')
    for t in (0.3,0.7): s.win(W,t,0.9,1.0,2.7,'arch'); s.win(W,t,0.9,3.9,5.6,'arch')
    for t in (0.25,0.55,0.85): s.win(Sth,t,0.9,1.0,2.7,'arch'); s.win(Sth,t,0.9,3.9,5.6,'arch')
    s.win(E,0.5,0.9,1.0,2.5,'arch')
    # porch attached across front cross-gable wall: concrete base, shed roof, 4 wood posts
    s.box(-5.2,2.2,9.3,11.1,0,0.35,mat='trim'); s.box(-5.4,2.4,9.2,11.3,2.95,3.2,mat='roof')
    for u in (-4.9,-2.6,-0.4,1.9): s.column(u,10.9,0.35,2.95,0.09)
    s.rail(((-5.1,11.0),(2.1,11.0)),0.4,1.15,n=10)
    s.chimney(-6.3,-3.5,6.4,9.2,0.85)
    s.band(-7.5,5.0,-6.0,6.5,5.75,6.0,mat='trim',off=0.08)
    s.steps(((-5.2,11.1),(2.2,11.1)),0.5,w=1.8,top=0.4,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.0m/total 8.8m from nomination stories/dimensions + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
