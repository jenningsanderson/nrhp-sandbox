#!/usr/bin/env python3
"""Lay School (13000080), 7 Eddy Ave., Lay.
Evidence (text-only (Photos PDF placeholder)): L-shaped wood-frame school three components: original one-room 24x16ft lap siding to 8ft board-batten gable ends 10/12 pitch rolled asphalt 12in eaves, south coatroom addition 10x16ft side-gabled east entrance stoop flat bracket roof, NE teacherage 10x12ft side-gable ridge ~6ft lower lap/asphalt siding, east facade two 4/4 windows original section, west three 4/4 windows brick chimney SW roof, south coatroom two four-light windows, plywood-covered openings. Photos PDF 1 page viewed as not-digitized/placeholder in cache check.
MATCH: score25.3 dist14.7m nearest, margin25.3, footprint 66m2 11x9m L-ish 7 verts converges original+additions; assumptive nearest<=25m flagged, road match unverified.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u=11.0m at -91.2deg, v=9.0m, front at +v unless noted in build.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="13000080"; NAME='Lay School'; GERS="19e26176-e61e-49b8-959d-a0dfef80ce55"
ANG=-91.2; EAVE=3.0; TOTAL=5.6; W=11.0; D=9.0
WALL=[0.82, 0.8, 0.74, 1]; ROOF=[0.32, 0.3, 0.3, 1]; ACCENT=[0.45, 0.4, 0.35, 1]; TEXTURE="wood"
ANCHOR=(-107.88191348333334,40.52748831666667)
FOOTPRINTS=[
 {'gersId': '19e26176-e61e-49b8-959d-a0dfef80ce55', 'version': 4, 'outline': [[-107.8818591, 40.5275323], [-107.8819649, 40.527534], [-107.8819676, 40.5274341], [-107.8819155, 40.5274333], [-107.8819137, 40.5274985], [-107.8818601, 40.5274977], [-107.8818591, 40.5275323]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000858b266170f85ac0b50aac2d86434440136ee81c72f85ac098c3ee3b864344406c883b2872f85ac0c925e9f5824344407995b54d71f85ac0222933ef824344403dd9284671f85ac033182312854344406d49586570f85ac08c1b6d0b85434440858b266170f85ac0b50aac2d86434440",-107.88191348333334,40.52748831666667)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-W2+1,W2-2.2,-D2+1,D2-2.2,0,EAVE)
    s.roof_gable(-W2+1,W2-2.2,-D2+1,D2-2.2,EAVE,TOTAL,axis='u',over=0.35)
    s.walls(W2-2.2,W2,-D2+2.5,D2,0,2.5,mat='wall'); s.roof_gable(W2-2.2,W2,-D2+2.5,D2,2.5,3.9,axis='v',over=0.3)
    s.walls(-W2,-W2+1.6,-D2+1,D2-1,0,2.6,mat='wall'); s.roof_gable(-W2,-W2+1.6,-D2+1,D2-1,2.6,4.0,axis='v',over=0.3)
    #STAGE2
    for t in (0.35,0.65): s.win(((-W2+1,D2-2.2),(W2-2.2,D2-2.2)),t,0.8,1.1,2.5)
    for t in (0.25,0.5,0.75): s.win(((W2-2.2,-D2+1),(-W2+1,-D2+1)),t,0.8,1.1,2.5)
    s.win(((-W2,D2-1),(-W2+1.6,D2-1)),0.5,0.95,0.15,2.2,'door')
    s.win(((W2,-D2+2.5),(W2,D2)),0.5,0.8,1.0,2.1)
    #STAGE3
    s.box(-W2-0.1,-W2+1.7,D2-1,D2+0.7,2.35,2.55,mat='roof')
    s.steps(((-W2,D2-1),(-W2+1.6,D2-1)),0.5,w=1.4,top=0.4,n=2)
    s.chimney(-W2+1.6,-D2+1.6,4.2,6.2,0.6,mat='accent')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 3.0/total 5.6m 10/12 pitch original; teacherage lower per text.',photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
