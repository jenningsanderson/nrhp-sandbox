#!/usr/bin/env python3
"""Hutchins, Jeremiah, Tavern (84003194), NE of Bath on US 302, Bath.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (text+photos).
Large two-story square white clapboard tavern, kitchen ell west flush south, hip roofs black asphalt, five-bay east front recessed central six-panel door sidelights/transom, 6/6 sash, eight-bay south (five main central entrance + three ell), two tall chimneys longitudinal walls, third kitchen chimney, rear oriel and small hip dormer. Photo 1 viewed.
MATCH: Chosen 4138c00d v4 score37.3 dist2.7m area268.7. Rejected top 2aedd8aa 99.1m2 dist1.7m - too small for 48x40ft main+ell, likely secondary building. Identity: confident by size/form: main 48x40ft + ell 22x26ft =231m2 vs 269m2 footprint; small neighbour rejected. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 65.0deg from east, explicit dimensions below. No procedural generator."""
import math, sys
from pathlib import Path
REF="84003194"; NAME='Hutchins, Jeremiah, Tavern'; GERS="4138c00d-aa54-4526-94d5-12b27aee660d"
ANG=65.0; EAVE=6.3; TOTAL=8.8
WALL=[0.94, 0.92, 0.87, 1]; ROOF=[0.28, 0.27, 0.28, 1]; ACCENT=[0.18, 0.2, 0.22, 1]; TEXTURE="clapboard"
ANCHOR=(-71.94367245, 44.178169233333335)
FOOTPRINTS=[
 {'gersId': '4138c00d-aa54-4526-94d5-12b27aee660d', 'version': 4, 'outline': [[-71.9435884, 44.17806], [-71.943499, 44.1781848], [-71.9436444, 44.1782384], [-71.9436901, 44.1781745], [-71.9437846, 44.1782093], [-71.9438282, 44.1781484], [-71.9435884, 44.17806]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000a3b899c063fc51c0e65c8aabca164640c233a14962fc51c0785270c2ce1646406d437bab64fc51c018721184d0164640c643296b65fc51c0963d096cce164640fbdd85f766fc51c0e9abf58fcf164640b90265ae67fc51c0d8ea1791cd164640a3b899c063fc51c0e65c8aabca164640",-71.94367245,44.178169233333335)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-7.3,7.3,-6.1,6.1,0,6.3); s.roof_hip(-7.3,7.3,-6.1,6.1,6.3,8.8,4.0,over=.4)
    s.walls(-7.3,.6,6.1,13.0,0,5.7); s.roof_hip(-7.3,.6,6.1,13.0,5.7,7.9,2.4,over=.35)
    s.chimney(0,-3.4,6.8,9.7,1.0,mat='accent'); s.chimney(0,3.4,6.8,9.7,1.0,mat='accent'); s.chimney(-3.4,9.5,6.2,8.7,.95,mat='accent')

    F=((-7.3,-6.1),(7.3,-6.1))
    for u in (-5.6,-2.9,2.9,5.6): s.win(F,(u+7.3)/14.6,1.1,1.25,3.35); s.win(F,(u+7.3)/14.6,1.1,4.05,5.95)
    s.win(F,.5,1.35,.3,3.15,'door'); s.win(F,.5,1.1,4.05,5.95)
    S=((-7.3,-6.1),(-7.3,13.0))
    for v in (-4.6,-2.3,2.3,4.6,8.2,11.6): s.win(S,(v+6.1)/19.1,1.05,1.25,3.35)
    s.win(S,6.1/19.1,1.2,.3,3.0,'door')
    for v in (-4.6,-2.3,0,2.3,4.6): s.win(S,(v+6.1)/19.1,1.05,4.05,5.95)
    for u in (-5.6,-2.9,0,2.9,5.6): s.win(((7.3,6.1),(-7.3,6.1)),(u+7.3)/14.6,1.05,1.25,3.35); s.win(((7.3,6.1),(-7.3,6.1)),(u+7.3)/14.6,1.05,4.05,5.95)

    s.band(-7.3,7.3,-6.1,6.1,5.9,6.3,mat='trim',off=.12); s.band(-7.3,7.3,-6.1,6.1,0,.55,mat='accent',off=.06)
    s.box(-1.05,1.05,-6.75,-6.05,3.25,3.5,mat='trim'); s.steps(F,.5,w=2.2,top=.35,n=3)
    s.dormer(0,5.2,'N',6.75,w=1.1,h=1.25,depth=1.5)
    s.box(-1.3,1.3,6.05,6.75,2.2,5.2,mat='trim'); s.win(((-1.3,6.78),(1.3,6.78)),.5,1.5,2.7,4.8)
    for u in (-6.2,-4.9,4.9,6.2): s.box(u-.28,u+.28,-6.28,-6.12,1.2,3.4,mat='accent')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.3m/total 8.8m from nomination form + photo proportion; Overture height not used as identity.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
