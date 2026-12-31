#!/usr/bin/env python3
"""Cottage Hotel (98000080), Jct. of First St. and Shoeny Ave., Seligman.
Evidence: c1920 Cottage Hotel: 1-story woodframe clapboard (German siding), rectangular plan, compound front-gabled corrugated-tin roof (inverse-gambrel section), full-width front porch with flat parapet and historic 'Cottage Hotel' signage, shed porch roof on four ponderosa posts, picket balustrade, 2/2 and 1/1 sash. Photo p.1 viewed: sign parapet over porch.
MATCH: score 90 point-in-footprint, 148m2 (16.5x9.0m); main block + porch split inside footprint depth. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 76deg from east; openings placed on modelled sub-block walls, never bbox.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="98000080"; NAME='Cottage Hotel'; GERS="535e10f0-71d3-4a5d-9626-2bb690d005d7"
ANG=76; EAVE=3.4; TOTAL=5.4
WALL=[0.94, 0.92, 0.88, 1]; ROOF=[0.58, 0.6, 0.62, 1]; ACCENT=[0.28, 0.24, 0.2, 1]; TEXTURE="clapboard"
ANCHOR=(-112.87697779999999,35.327699175)
FOOTPRINTS=[{'gersId': '535e10f0-71d3-4a5d-9626-2bb690d005d7', 'version': 2, 'outline': [[-112.8769081, 35.327762], [-112.877004, 35.3277811], [-112.8770475, 35.3276364], [-112.8769516, 35.3276172], [-112.8769081, 35.327762]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000003dc626431f385cc08f6fef1af4a94140849d62d520385cc09b5f28bbf4a941407862d68b21385cc0567d53fdefa94140318b9af91f385cc0b5cd435cefa941403dc626431f385cc08f6fef1af4a94140",-112.87697779999999,35.327699175)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-8.3,8.3,-2.5,4.5,0,EAVE); s.roof_gable(-8.3,8.3,-2.5,4.5,EAVE,TOTAL,axis='u',over=0.35)
    F=((-8.3,-2.5),(8.3,-2.5)); Bk=((8.3,4.5),(-8.3,4.5)); L=((-8.3,4.5),(-8.3,-2.5)); R=((8.3,-2.5),(8.3,4.5))
    s.win(F,0.5,1.05,0.1,2.5,'door')
    for t in (0.14,0.32,0.68,0.86): s.win(F,t,0.95,0.95,2.55)
    for t in (0.2,0.4,0.6,0.8): s.win(Bk,t,0.9,0.95,2.55)
    s.win(L,0.5,0.9,0.1,2.45,'door'); s.win(R,0.5,0.9,0.95,2.55)
    # full-width porch inside footprint front strip + sign parapet above porch roof
    s.box(-8.3,8.3,-4.5,-2.5,0,0.3,mat='trim'); s.box(-8.6,8.6,-4.8,-2.4,2.85,3.1,mat='roof')
    for u in (-7.6,-2.6,2.6,7.6): s.column(u,-4.3,0.3,2.85,0.11)
    s.rail(((-8.2,-4.45),(-0.9,-4.45)),0.35,1.15,n=16); s.rail(((0.9,-4.45),(8.2,-4.45)),0.35,1.15,n=16)
    s.box(-8.3,8.3,-4.65,-4.35,3.1,5.15,mat='wall')
    s.box(-3.6,3.6,-4.78,-4.62,3.85,4.65,mat='accent')
    s.roof_shed_v(-8.3,8.3,3.4,4.9,4.15,3.35,over=0.2)
    s.steps(((-8.3,-4.5),(8.3,-4.5)),0.5,w=1.9,top=0.35,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.4m/total 5.4m from nomination stories/dimensions + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
