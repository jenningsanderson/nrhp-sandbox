#!/usr/bin/env python3
"""Tigiwon Community House (15000060), FSR 707, Holy Cross Dist., White River NF, Minturn.
Evidence (text-only (Photos PDF not digitized)): 1933-34 one-story Rustic log meeting hall 48x24ft stone foundation, full-round saddle-notched log walls, side-gabled moderate roof cedar shingles overhung end gables, small gabled dormers both sides, massive 10ft-wide uncoursed stone chimney centered south wall, four triple-casement windows north+south, east/west casements with transoms, centered north batten door 6'10x4ft, east side door, 44ft-wide shed porch north with log columns/railing/8 concrete steps. Photos PDF not digitized.
MATCH: score90 point-in-footprint dist0 margin85; footprint 15.6x8.3m includes porch zone vs text hall 14.6x7.3m.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u=15.6m at -22deg, v=8.3m, front at +v unless noted in build.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="15000060"; NAME='Tigiwon Community House'; GERS="7c753334-bb06-42e1-b1bb-71db66c41c6e"
ANG=-22; EAVE=3.2; TOTAL=5.4; W=15.6; D=8.3
WALL=[0.38, 0.27, 0.18, 1]; ROOF=[0.3, 0.22, 0.15, 1]; ACCENT=[0.85, 0.8, 0.7, 1]; TEXTURE="wood"
ANCHOR=(-106.420577175,39.523222075)
FOOTPRINTS=[
 {'gersId': '7c753334-bb06-42e1-b1bb-71db66c41c6e', 'version': 1, 'outline': [[-106.4206786, 39.5232152], [-106.4205099, 39.5231622], [-106.4204794, 39.5232268], [-106.4206408, 39.5232841], [-106.4206786, 39.5232152]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000002248ef65ec9a5ac0936236b7f8c243403b095ba2e99a5ac070c09dfaf6c2434012e96d22e99a5ac004328518f9c2434040d763c7eb9a5ac0260230f9fac243402248ef65ec9a5ac0936236b7f8c24340",-106.420577175,39.523222075)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-W2,W2,-D2+1.2,D2-1.6,0,EAVE)
    s.roof_gable(-W2,W2,-D2+1.2,D2-1.6,EAVE,TOTAL,axis='u',over=0.5)
    #STAGE2
    for t in (0.16,0.36,0.64,0.84):
        s.win(((-W2,D2-1.6),(W2,D2-1.6)),t,1.5,1.1,2.5)
        s.win(((W2,-D2+1.2),(-W2,-D2+1.2)),t,1.5,1.1,2.5)
    s.win(((-W2,D2-1.6),(W2,D2-1.6)),0.5,1.25,0.15,2.25,'door')
    s.win(Rt,0.42,0.95,0.15,2.25,'door'); s.win(Lf,0.5,1.0,1.1,2.7)
    #STAGE3
    s.box(-W2+0.6,W2-0.6,D2-1.6,D2+0.1,0.35,0.55,mat='trim')
    s.roof_shed_v(-W2+0.4,W2-0.4,D2-1.7,D2+0.2,3.25,2.75,over=0.15)
    for u in (-6.5,-4.3,-2.1,2.1,4.3,6.5): s.column(u,D2-0.05,0.55,2.8,0.14,mat='wall')
    s.rail(((-W2+0.6,D2-0.05),(-1.0,D2-0.05)),0.55,1.45,n=12); s.rail(((1.0,D2-0.05),(W2-0.6,D2-0.05)),0.55,1.45,n=12)
    s.steps(((-W2,D2+0.1),(W2,D2+0.1)),0.5,w=2.2,top=0.55,n=4)
    s.chimney(0,-D2+0.75,0,6.0,2.6,mat='accent')
    s.dormer(-3.6,D2-2.2,'S',3.7,w=1.2,h=1.1,depth=1.2); s.dormer(3.6,D2-2.2,'S',3.7,w=1.2,h=1.1,depth=1.2)
    s.dormer(-3.6,-D2+2.6,'N',3.7,w=1.2,h=1.1,depth=1.2); s.dormer(3.6,-D2+2.6,'N',3.7,w=1.2,h=1.1,depth=1.2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 3.2/total 5.4m inferred one-story log hall moderate gable; chimney 6.0m.',photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
