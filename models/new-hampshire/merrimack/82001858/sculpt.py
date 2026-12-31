#!/usr/bin/env python3
"""Farrington House (82001858), 30 S. Main St. Concord.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (text+photos).
c.1844 Greek Revival double house, 2.5-story flank-gable main block + 2-story ell, formal 5-bay flushboard east facade, paneled corner pilasters, belt course, pedimented central pavilion with sidelit entrance, entablature on banded-ashlar pilasters, upper pavilion balustrade, 6/6+6/9 sash paneled enframements, interior end chimneys corbeled caps, pedimented gable ends, 1930s south enclosed porch, vinyl siding sides/rear. Photo viewed: eastern facade.
MATCH: Chosen 68a97481 v2 score36.0 dist4.0m area209.7m2; confident (score>=34, margin 11). L footprint: main u-4.1..8.5/v-2.6..7.5, ell SW u-8.4..0/v-7.5..0.5. Rejected 7f7ea875 246.9m2 15m (likely carriage barn/neighbour).
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 10.8deg.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='82001858'; NAME='Farrington House'; GERS='68a97481-c2f2-4f31-8823-3f7e62fc6329'
ANG=10.8; EAVE=7.6; TOTAL=10.3
WALL=[0.94, 0.92, 0.87, 1]; ROOF=[0.35, 0.34, 0.35, 1]; ACCENT=[0.3, 0.3, 0.3, 1]; TEXTURE='clapboard'
ANCHOR=(-71.5451615, 43.20313675)
FOOTPRINTS=[
 {'gersId': '68a97481-c2f2-4f31-8823-3f7e62fc6329', 'version': 2, 'outline': [[-71.545246, 43.203056], [-71.545096, 43.203077], [-71.545107, 43.20312], [-71.545052, 43.203128], [-71.545076, 43.203218], [-71.545229, 43.203198], [-71.545217, 43.203152], [-71.545269, 43.203145], [-71.545246, 43.203056]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000900000097917a4fe5e251c0d7a02fbdfd9945408c4b55dae2e251c0efc8586dfe99454086747808e3e251c0ee940ed6ff994540a4a7c821e2e251c071732a19009a454068757286e2e251c0b1fa230c039a45402cf52c08e5e251c06a4e5e64029a4540490ed8d5e4e251c0fa0e7ee2009a454073a1f2afe5e251c047acc5a7009a454097917a4fe5e251c0d7a02fbdfd994540',-71.5451615,43.20313675)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-4.1,8.5,-2.6,7.5,0,7.6); s.roof_gable(-4.1,8.5,-2.6,7.5,7.6,10.3,axis='v',over=0.35)
    s.walls(-8.4,0.0,-7.5,0.5,0,6.2); s.roof_gable(-8.4,0.0,-7.5,0.5,6.2,8.6,axis='u',over=0.3)
    s.walls(8.5,9.35,0.85,4.05,0,7.6); s.roof_gable(8.5,9.35,0.85,4.05,7.6,9.0,axis='u',over=0.25)
    F=((8.5,-2.6),(8.5,7.5))
    for vv in (-1.45,0.35,4.55,6.35):
     tt=(vv+2.6)/10.1; s.win(F,tt,1.1,0.8,3.4); s.win(F,tt,1.1,4.4,6.8)
    s.win(((9.35,0.85),(9.35,4.05)),0.5,1.5,0.25,3.4,'door')
    s.win(((9.35,0.85),(9.35,4.05)),0.5,1.3,4.5,6.9)
    for tt in (0.2,0.45,0.7,0.9):
     s.win(((8.5,7.5),(-4.1,7.5)),tt,1.05,0.9,3.2); s.win(((8.5,7.5),(-4.1,7.5)),tt,1.05,4.4,6.7)
     s.win(((-8.4,-7.5),(0.0,-7.5)),tt,1.0,0.9,3.0); s.win(((-8.4,-7.5),(0.0,-7.5)),tt,1.0,3.9,5.8)
    s.win(((8.5,-2.6),(8.5,7.5)),0.5,0.9,8.3,9.6)
    s.band(-4.1,8.5,-2.6,7.5,3.75,4.05,mat='trim',off=0.09)
    s.band(-4.1,8.5,-2.6,7.5,7.15,7.6,mat='trim',off=0.12)
    for vv in (-2.35,7.25): s.box(8.35,8.75,vv-0.3,vv+0.3,0,7.6,mat='trim')
    s.box(9.2,9.55,0.7,4.2,3.55,3.95,mat='trim')
    s.rail(((9.45,0.95),(9.45,3.95)),4.05,4.85,n=7)
    s.chimney(2.2,-1.7,9.2,11.3,0.9,mat='accent'); s.chimney(2.2,6.6,9.2,11.3,0.9,mat='accent')
    s.steps(((9.35,0.85),(9.35,4.05)),0.5,w=2.6,top=0.35,n=3)
    s.walls(3.0,8.5,-3.5,-2.6,0,3.1); s.roof_shed_v(3.0,8.5,-3.5,-2.6,3.5,3.1,over=0.15)
    return s

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.6m/total 10.3m from nomination form/dimensions + photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
