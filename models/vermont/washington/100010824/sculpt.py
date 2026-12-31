#!/usr/bin/env python3
"""Trow & Holden Stone Tool Manufacturing Complex (100010824), Barre City, Washington County, VT.
Evidence: Nomination PDFs placeholders; substitute VT SHPO minutes + trade press via web search 2026-12-30.
Evidence: Stone-tool manufacturing complex at 45 South Main St, period 1877-1974, rambling century-old brick factory on Winooski River; forge, warehouse and machine-shop sections accreted over time.
Evidence: Footprint is a long merged industrial complex (108m bounding); modelled as three brick gabled sections of decreasing height with central tower/chimney mass. Fenestration regular industrial sash, inferred and flagged.
Match: confident (point-in-footprint, named 'Trow & Holden Co', score 90). Chosen 6d52f2ef-6049-4101-b28d-ea176c777cf7 score 90.0 dist 0.0m.
Footprint problem: severely merged complex footprint; section partition inferred from plan breaks, flagged
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at -80.6 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement, stage-5 judge fix (candidate)."""
import sys
from pathlib import Path
REF="100010824"; NAME='Trow & Holden Stone Tool Manufacturing Complex'; GERS="6d52f2ef-6049-4101-b28d-ea176c777cf7"
ANG=-80.6; EAVE=8.6; TOTAL=11.4
WALL=[0.47, 0.24, 0.18]; ROOF=[0.32, 0.31, 0.3]; ACCENT=[0.13, 0.16, 0.19]; TEXTURE="brick"
ANCHOR=(-72.50122605499999, 44.1942046)
FOOTPRINTS=[
 {'gersId': '6d52f2ef-6049-4101-b28d-ea176c777cf7', 'version': 1, 'outline': [[-72.5013587, 44.1943737], [-72.5013386, 44.1943774], [-72.5012917, 44.1942014], [-72.5013635, 44.1941921], [-72.5013229, 44.1940559], [-72.5012577, 44.1940572], [-72.5011715, 44.1936825], [-72.5009144, 44.193716], [-72.5009544, 44.1938673], [-72.5010367, 44.1938583], [-72.5011084, 44.1941169], [-72.5010453, 44.194126], [-72.5010637, 44.194191], [-72.5011214, 44.1941834], [-72.5011812, 44.1944007], [-72.50125, 44.1943905], [-72.5013503, 44.1945304], [-72.5014149, 44.1946448], [-72.5015197, 44.1946196], [-72.5014561, 44.1945069], [-72.5013587, 44.1943737]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000150000002a04cd42162052c0ec59c63ce11846403cce7eee152052c06f0ad05be11846406650c829152052c030eb6a97db1846401efaee56162052c01f526749db184640190fa5ac152052c0450ce0d2d618464090172d9b142052c0d4c6c7ddd6184640fc8ba031132052c05da79196ca1846401c8645fb0e2052c0215b96afcb18464063320ba30f2052c0c5a1c8a4d018464021263cfc102052c072474959d01846400f70f728122052c0ea8c94d2d818464021544e20112052c0d2a6ea1ed91846409e2d7b6d112052c0b9162d40db184640d9147e5f122052c08a366c00db184640afd74f5a132052c0e668441fe2184640ae47e17a142052c09813b4c9e1184640bf95911f162052c0f509455fe6184640894e852e172052c0112bed1eea1846402f7315e6182052c08f94884be91846404d7853db172052c0552c239ae51846402a04cd42162052c0ec59c63ce1184640",-72.50122605499999,44.1942046)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def BX(u0,u1,v0,v1,h0,h1,mat='trim'):
        s.prism([(u0,v0),(u1,v0),(u1,v1),(u0,v1)],h0,h1,mat=mat,cap=mat)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # stage-1 massing/footprint lock
    s.walls(-20,15,-11,13,0,8.6)
    s.roof_gable(-20,15,-11,13,8.6,11.4,axis='u')
    s.walls(15,57.6,-5.2,15.7,0,6.8)
    s.roof_gable(15,57.6,-5.2,15.7,6.8,9.6,axis='u')
    s.walls(-50,-20,-15,7,0,5.4)
    s.roof_gable(-50,-20,-15,7,5.4,8.0,axis='u')
    # stage-2 identity/openings
    W(((-20,-11),(15,-11)),[0.05, 0.15, 0.25, 0.35, 0.45, 0.55, 0.65, 0.75, 0.85, 0.95],1.6,1.0,3.4)
    W(((15,13),(-20,13)),[0.05, 0.15, 0.25, 0.35, 0.45, 0.55, 0.65, 0.75, 0.85, 0.95],1.6,1.0,3.4)
    W(((-20,13),(-20,-11)),[0.1, 0.3, 0.5, 0.7, 0.9],1.6,1.0,3.4)
    W(((15,-11),(15,13)),[0.1, 0.3, 0.5, 0.7, 0.9],1.6,1.0,3.4)
    W(((-20,-11),(15,-11)),[0.05, 0.15, 0.25, 0.35, 0.45, 0.55, 0.65, 0.75, 0.85, 0.95],1.6,4.6,7.0)
    W(((15,13),(-20,13)),[0.05, 0.15, 0.25, 0.35, 0.45, 0.55, 0.65, 0.75, 0.85, 0.95],1.6,4.6,7.0)
    W(((-20,13),(-20,-11)),[0.1, 0.3, 0.5, 0.7, 0.9],1.6,4.6,7.0)
    W(((15,-11),(15,13)),[0.1, 0.3, 0.5, 0.7, 0.9],1.6,4.6,7.0)
    W(((15,-5.2),(57.6,-5.2)),[0.042, 0.125, 0.208, 0.292, 0.375, 0.458, 0.542, 0.625, 0.708, 0.792, 0.875, 0.958],1.6,1.0,3.2)
    W(((57.6,15.7),(15,15.7)),[0.042, 0.125, 0.208, 0.292, 0.375, 0.458, 0.542, 0.625, 0.708, 0.792, 0.875, 0.958],1.6,1.0,3.2)
    W(((15,15.7),(15,-5.2)),[0.1, 0.3, 0.5, 0.7, 0.9],1.6,1.0,3.2)
    W(((57.6,-5.2),(57.6,15.7)),[0.1, 0.3, 0.5, 0.7, 0.9],1.6,1.0,3.2)
    W(((15,-5.2),(57.6,-5.2)),[0.042, 0.125, 0.208, 0.292, 0.375, 0.458, 0.542, 0.625, 0.708, 0.792, 0.875, 0.958],1.6,4.2,6.4)
    W(((57.6,15.7),(15,15.7)),[0.042, 0.125, 0.208, 0.292, 0.375, 0.458, 0.542, 0.625, 0.708, 0.792, 0.875, 0.958],1.6,4.2,6.4)
    W(((15,15.7),(15,-5.2)),[0.1, 0.3, 0.5, 0.7, 0.9],1.6,4.2,6.4)
    W(((57.6,-5.2),(57.6,15.7)),[0.1, 0.3, 0.5, 0.7, 0.9],1.6,4.2,6.4)
    W(((-50,-15),(-20,-15)),[0.062, 0.188, 0.312, 0.438, 0.562, 0.688, 0.812, 0.938],1.6,1.0,3.0)
    W(((-20,7),(-50,7)),[0.062, 0.188, 0.312, 0.438, 0.562, 0.688, 0.812, 0.938],1.6,1.0,3.0)
    W(((-50,7),(-50,-15)),[0.125, 0.375, 0.625, 0.875],1.6,1.0,3.0)
    W(((-20,-15),(-20,7)),[0.125, 0.375, 0.625, 0.875],1.6,1.0,3.0)
    s.win(((-20,-11),(15,-11)),0.5,1.25,0.25,2.85,'door')
    BX(-4,2,-6,2,11.2,14.6,mat='wall'); BX(-4.4,2.4,-6.4,2.4,14.6,15.0,mat='roof')
    for t in (0.2,0.5,0.8): s.win(((15,-5.2),(57.6,-5.2)),t,4.3,0.15,4.2,'door')
    # stage-3 materials/refinement
    s.band(-20,15,-11,13,8.2,8.6,mat='trim',off=0.1); s.chimney(34,5,8.8,11.2,w=1.1,mat='wall'); s.chimney(-34,-4,7.2,9.6,w=1.0,mat='wall')
    # stage-5 judge fix: central tower + tall forge chimney, monitor
    # clerestory, section divisions, industrial sash rhythm
    BX(-4.55,2.55,-6.55,2.55,14.25,14.8,mat='trim')
    for _seg in (((-4,-6),(2,-6)),((2,2),(-4,2)),((-4,2),(-4,-6)),((2,-6),(2,2))):
        for t in (0.3,0.7): s.win(_seg,t,1.25,11.9,13.9,'arch')
    s.cyl(-1,-2,1.05,14.6,19.2,mat='wall',seg=12)
    s.cone(-1,-2,1.3,19.2,20.0,mat='roof',seg=12)
    s.cyl(34,5,0.95,9.5,15.6,mat='wall',seg=12)
    s.walls(-13,9,-3.2,5.2,10.55,12.15); s.roof_gable(-13,9,-3.2,5.2,12.15,13.25,axis='u')
    for i in range(7):
        s.win(((-13,-3.2),(9,-3.2)),(i+0.5)/7,1.7,10.8,11.95)
        s.win(((9,5.2),(-13,5.2)),(i+0.5)/7,1.7,10.8,11.95)
    for u in (-20,15):
        s.seg((u,-11.2),(u,13.2),0,8.6,'trim',off=0.1)
    s.band(15,57.6,-5.2,15.7,6.45,6.8,mat='trim',off=0.09)
    s.band(-50,-20,-15,7,5.05,5.4,mat='trim',off=0.09)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Main eave 8.6m/ridge 11.4m from 2-3 story mill mass; Overture height 8.9m.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
