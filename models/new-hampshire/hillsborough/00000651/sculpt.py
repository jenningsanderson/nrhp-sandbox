#!/usr/bin/env python3
"""Hamblet--Putnam--Frye House (00000651), 293 Burton Hwy., Wilton.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (photo 1 viewed).
c.1761 2.5-story 5x2-bay Georgian clapboard main house facing south, granite foundation, asphalt gable roof, pair of brick interior ridge chimneys, 6/6 sash with louvered blinds, centered entrance with fluted surround/sidelights/entablature; long 2-story ell behind east wall; single-story carriage-shed wing west set back from facade with porch and two shed openings. Photo 1 viewed (south/east, wing left).
MATCH: assumptive identity_held: nearest candidate 12.5m, score 27.5; footprint plan itself converges exactly with nomination (main block SE, ell extending north at east, set-back carriage wing west) and next candidate 24.4m north is a separate outbuilding/barn mass. No address/name tag on footprint, hence assumptive.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 11.9deg from east.
Heights eave 6.0m/total 8.8m estimated from story count + photo proportion.
No procedural generator; explicit dimensions from evidence above."""
import sys
from pathlib import Path
REF="00000651"; NAME="Hamblet--Putnam--Frye House"; GERS="bd4b5ed4-284c-4cc9-a2c2-63050e27c365"
ANG=11.9; EAVE=6.0; TOTAL=8.8
WALL=[0.93, 0.92, 0.88, 1]; ROOF=[0.3, 0.3, 0.32, 1]; ACCENT=[0.25, 0.25, 0.27, 1]; TEXTURE="clapboard"
ANCHOR=(-71.7903410125,42.8563438875)
FOOTPRINTS=[
 {'gersId': 'bd4b5ed4-284c-4cc9-a2c2-63050e27c365', 'version': 4, 'outline': [[-71.7903374, 42.8563081], [-71.7903249, 42.8562648], [-71.7901772, 42.8562877], [-71.7902256, 42.8564552], [-71.7903143, 42.8564414], [-71.7902952, 42.8563756], [-71.7905352, 42.8563383], [-71.7905183, 42.85628], [-71.7903374, 42.8563081]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000907351e394f251c06366fa809b6d4540baade3ae94f251c0a55bc0159a6d4540df02644392f251c0c9bbd9d59a6d4540911d650e93f251c09c3ef152a06d4540ea036e8294f251c061f82ddf9f6d4540e48b513294f251c0d38b35b79d6d45408e95f32098f251c0f767507e9c6d4540ee5811da97f251c0041c42959a6d4540907351e394f251c06366fa809b6d4540",-71.7903410125,42.8563438875)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-0.5,11.8,-8.8,2.7,0,6.0)
    s.roof_gable(-0.5,11.8,-8.8,2.7,6.0,8.8,axis='u',over=0.35)
    s.walls(4.4,11.8,2.7,10.1,0,5.4)
    s.roof_gable(4.4,11.8,2.7,10.1,5.4,7.6,axis='v',over=0.3)
    s.walls(-15.6,-0.5,-3.9,2.7,0,3.1)
    s.roof_gable(-15.6,-0.5,-3.9,2.7,3.1,4.9,axis='u',over=0.3)
    s.chimney(2.5,-3.0,6.0,9.4,w=0.9,mat='accent'); s.chimney(8.5,-3.0,6.0,9.4,w=0.9,mat='accent')
    F=((-0.5,-8.8),(11.8,-8.8)); E=((11.8,-8.8),(11.8,10.1)); WF=((-15.6,-3.9),(-0.5,-3.9))
    for u in (1.5,3.7,7.8,10.0):
        s.win(F,(u+0.5)/12.3,0.95,1.0,2.7); s.win(F,(u+0.5)/12.3,0.95,3.7,5.7)
    s.win(F,(5.65+0.5)/12.3,1.15,0.15,2.75,'door')
    for t in (0.18,0.42,0.66,0.88):
        s.win(E,t,0.9,1.1,2.6); s.win(E,t,0.9,3.8,5.3)
    for u in (-12.5,-9.5,-4.5,-2.0): s.win(WF,(u+15.6)/15.1,0.9,1.0,2.5)
    s.win(WF,0.32,2.2,0.1,2.6,'door'); s.win(WF,0.58,2.2,0.1,2.6,'door')
    s.band(-0.5,11.8,-8.8,2.7,0,0.55,mat='accent',off=0.07)
    s.band(-0.5,11.8,-8.8,2.7,5.65,6.0,mat='trim',off=0.09)
    s.box(4.75,6.55,-9.05,-8.8,2.75,3.15,mat='trim')
    s.steps(F,(5.65+0.5)/12.3,w=1.8,top=0.35,n=2)
    s.box(-9.0,-0.5,-5.3,-3.9,2.65,2.9,mat='trim')
    for u in (-8.6,-6.2,-3.8,-1.2): s.column(u,-5.05,0,2.65,0.1)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.0m/total 8.8m from nomination story count + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
