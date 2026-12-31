#!/usr/bin/env python3
"""Spur House (83004075), Off Old Common Rd. Dublin.
Evidence read/viewed: NPS nomination Text (Dublin MRA inventory description/history) + Photos PDF viewed in cache-cheshire-8. 1901 Charles A. Platt Georgian Revival, hipped-roof frame house with end chimneys, addition to north in sympathetic proportions, Doric triangular-pedimented doorway, pergola porch and terracing, 6/6 windows incl. large round-arched stair-hall window on facade, paved walled terraces south and west. Photo front facing south: dark 2-story facade, white pedimented entry centre-left, arched stair window right of entry, lower wing right, pergola left.
MATCH: ASSUMPTIVE identity_held: nearest f40bfd43 307.9m2 dist19.8m score20.2, next candidates 257m+ named Monadnock Dorm/Whitney Gymnasium/Perkin Observatory rejected by name/distance; long outline converges with main+wing+pergola/terraces. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at -37.9deg from east, front facade at -v unless noted in build comments.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="83004075"; NAME='Spur House'; GERS="f40bfd43-98b0-4625-a131-afdd38c8d3cc"
ANG=-37.9; EAVE=6.2; TOTAL=8.4
WALL=[0.32, 0.3, 0.28, 1]; ROOF=[0.22, 0.21, 0.2, 1]; ACCENT=[0.9, 0.88, 0.82, 1]; TEXTURE="clapboard"
ANCHOR=(-72.0675138,42.9086508)
FOOTPRINTS=[
 {'gersId': 'f40bfd43-98b0-4625-a131-afdd38c8d3cc', 'version': 4, 'outline': [[-72.067384, 42.908585], [-72.06743, 42.908611], [-72.067401, 42.908638], [-72.067682, 42.908799], [-72.067756, 42.90873], [-72.06743, 42.908542], [-72.067384, 42.908585]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000070000008411fb04500452c06e5166834c7445403c31ebc5500452c097e4805d4d744540efad484c500452c091f3fe3f4e744540c921e2e6540452c09ad18f8653744540e606431d560452c07172bf43517445403c31ebc5500452c06e85b01a4b7445408411fb04500452c06e5166834c744540",-72.0675138,42.9086508)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-8,9,-4.8,4.8,0,6.2)
    s.roof_hip(-8,9,-4.8,4.8,6.2,8.4,4.5,over=0.35)
    s.walls(9,12.8,-4.2,4.2,0,5.2)
    s.roof_hip(9,12.8,-4.2,4.2,5.2,7.0,2.2,over=0.3)
    F=((-8,-4.8),(9,-4.8)); Bk=((9,4.8),(-8,4.8))
    for u in (-6,-3.5,5.5,7.8): s.win(F,(u+8)/17,0.95,1.0,2.9); s.win(F,(u+8)/17,0.95,3.9,5.7)
    s.win(F,(3.2+8)/17,1.1,3.6,5.9,'arch')  # round-arched stair-hall window
    s.win(F,(0.5+8)/17,1.15,0.15,2.9,'door'); s.win(F,(0.5+8)/17,1.6,4.1,5.6)
    for t in (0.15,0.35,0.55,0.75,0.92): s.win(Bk,t,0.95,1.0,2.9); s.win(Bk,t,0.95,3.9,5.7)
    for u in (10.2,12.0): s.win(((9,-4.2),(12.8,-4.2)),(u-9)/3.8,0.9,1.0,2.8); s.win(((9,-4.2),(12.8,-4.2)),(u-9)/3.8,0.9,3.6,5.0)
    s.chimney(-7.2,0,7.4,9.3,w=0.9,mat='wall'); s.chimney(8.2,0,7.4,9.3,w=0.9,mat='wall')
    # Stage 5: true triangular Doric pediment on entablature + paired columns (was flat slab)
    s.box(-0.7,1.7,-5.65,-4.8,3.02,3.28,mat='trim')  # entablature
    s.roof_gable(-0.7,1.7,-5.65,-4.8,3.28,4.08,axis='v',over=0.07,mat='trim',gable='trim')  # triangular pediment facing front
    for u in (-0.42,1.42):
        s.column(u,-5.42,0.15,3.02,0.16,mat='trim')
        s.box(u-0.2,u+0.2,-5.62,-5.22,2.82,3.02,mat='trim')  # Doric capital
        s.box(u-0.2,u+0.2,-5.62,-5.22,0.15,0.35,mat='trim')  # base
    # Stage 5: open pergola frame west (was solid roof slab): columns, longitudinal beams, spaced rafters
    for u in (-15.5,-13,-10.5): s.column(u,-4.4,0,3.0,0.11,mat='trim'); s.column(u,4.4,0,3.0,0.11,mat='trim')
    for v in (-4.4,4.4): s.box(-16,-8,v-0.1,v+0.1,3.0,3.2,mat='trim')
    for i in range(9):
        u=-15.8+i*0.95; s.box(u-0.07,u+0.07,-4.95,4.95,3.2,3.34,mat='trim')  # open rafters
    s.box(-16,-8,-4.9,-4.7,0,0.55,mat='accent'); s.box(-16,-8,4.7,4.9,0,0.55,mat='accent')  # terrace walls
    s.band(-8,9,-4.8,4.8,0,0.5,mat='accent',off=0.05)
    s.steps(((-8,-4.8),(9,-4.8)),(0.5+8)/17,w=2.0,top=0.3,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.2m/total 8.4m from nomination storeys + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
