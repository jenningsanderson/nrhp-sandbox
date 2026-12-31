#!/usr/bin/env python3
"""Chamberlin House (82001688), 44 Pleasant St., Concord.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (text+photos). 1886 Queen Anne/Shingle 2.5-storey hip-roofed frame dwelling, projecting gables/wings/bays/towers/porches; clapboard first storey, flared shingled second storey, fieldstone/granite foundation, green slate roof; south facade: deep balustraded porch left with three-sided bay above under bracketed gable, centre rectangular windows, circular corner tower right with curved sash, moulded cornice, ogee slate dome; east two-storey three-sided bay + patterned-shingle gable + dormer; west large arched stair window, splayed wing, cantilevered attic bay; rear porch + hip-roofed wing; three corbelled chimneys; 9/2 sash. Photo 1 (south+east) viewed.
MATCH: confident: score 62.1, dist 2.2m, name-sim 0.97 'Chamberlain House', area 252m2, 12.2x20.9m; next Langmaid-Stratton House 18.6m rejected by name. Tower/porch/bays inset within rectangular outline. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at -149deg from east, v = u+90deg. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="82001688"; NAME="Chamberlin House"; GERS="384c40b3-c213-4b97-b4fa-1b02a76bb873"
ANG=-149; EAVE=7.6; TOTAL=11.8
WALL=[0.78, 0.72, 0.62, 1]; ROOF=[0.4, 0.46, 0.42, 1]; ACCENT=[0.55, 0.48, 0.4, 1]; TEXTURE="shingle"
ANCHOR=(-71.538123, 43.20351125)
FOOTPRINTS=[
 {'gersId': '384c40b3-c213-4b97-b4fa-1b02a76bb873', 'version': 2, 'outline': [[-71.538254, 43.203564], [-71.538121, 43.203402], [-71.537992, 43.203459], [-71.538125, 43.20362], [-71.538254, 43.203564]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000003cbce7c072e251c04c5299620e9a45409d12109370e251c072f8a413099a45409e60ff756ee251c0d789cbf10a9a45403d0ad7a370e251c0e0675c38109a45403cbce7c072e251c04c5299620e9a4540",-71.538123,43.20351125)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 5: clapboard first storey (wall) vs flared shingled second
    # storey (accent) with flare moulding at the junction.
    s.walls(-6.1,6.1,-7.5,9.2,0,3.7,mat='wall')
    s.walls(-6.1,6.1,-7.5,9.2,3.7,7.6,mat='accent')
    s.roof_hip(-6.1,6.1,-7.5,9.2,7.6,11.0,4.2,over=0.45)
    s.walls(-3.6,3.6,-10.4,-7.5,0,3.2,mat='wall')
    s.walls(-3.6,3.6,-10.4,-7.5,3.2,5.6,mat='accent')
    s.roof_hip(-3.6,3.6,-10.4,-7.5,5.6,7.8,2.0,over=0.35)
    s.cyl(-4.55,8.65,1.75,0,3.7,mat='wall',seg=16)
    s.cyl(-4.55,8.65,1.75,3.7,7.6,mat='accent',seg=16)
    s.cone(-4.55,8.65,2.0,7.6,11.8,mat='roof',seg=16)
    F=((-6.1,9.2),(6.1,9.2)); E=((-6.1,9.2),(-6.1,-7.5)); W=((6.1,-7.5),(6.1,9.2))
    s.walls(2.6,5.9,9.2,10.35,3.4,7.0,mat='accent')  # bay above porch
    s.roof_gable(2.6,5.9,9.2,10.35,7.0,8.7,axis='v',over=0.3)
    for u in (3.45,4.25,5.05): s.win(((2.6,10.35),(5.9,10.35)),(u-2.6)/3.3,0.68,4.0,6.5)
    s.win(F,0.5,1.15,0.4,3.2,'door')
    for u in (-1.2,0.6):
        s.win(F,(u+6.1)/12.2,0.95,1.15,3.5); s.win(F,(u+6.1)/12.2,0.95,4.35,6.8)
    # Stage 5: east (-u) two-storey three-sided projecting bay
    bay=[(-6.1,-0.6),(-7.35,0.35),(-7.35,3.05),(-6.1,4.0)]
    s.prism(bay,0,3.7,mat='wall'); s.prism(bay,3.7,7.0,mat='accent')
    s.prism([(-6.0,-0.75),(-7.5,0.25),(-7.5,3.15),(-6.0,4.15)],7.0,7.25,mat='trim',cap='trim')
    s.roof_gable(-7.35,-6.1,0.2,3.2,7.25,8.6,axis='u',over=0.18)  # shingle gable over bay
    for h0,h1 in ((1.15,3.5),(4.35,6.8)):
        s.win(((-7.35,0.35),(-7.35,3.05)),0.5,0.95,h0,h1)
        s.win(((-6.1,-0.6),(-7.35,0.35)),0.5,0.7,h0,h1)
        s.win(((-7.35,3.05),(-6.1,4.0)),0.5,0.7,h0,h1)
    # remaining east flat-wall windows, clear of the bay, regular rhythm
    for v in (-5.5,6.2):
        s.win(E,(9.2-v)/16.7,0.95,1.15,3.5); s.win(E,(9.2-v)/16.7,0.95,4.35,6.8)
    # Stage 5: west (+u) splayed wing below + cantilevered attic bay above
    wing=[(6.1,-3.4),(7.25,-2.4),(7.25,0.6),(6.1,1.6)]
    s.prism(wing,0,3.7,mat='wall')
    s.prism([(6.1,-3.6),(7.45,-2.5),(7.45,0.7),(6.1,1.8)],3.7,7.0,mat='accent')
    s.prism([(6.0,-3.75),(7.6,-2.6),(7.6,0.8),(6.0,1.95)],7.0,7.25,mat='trim',cap='roof')
    for v in (-2.2,-0.9,0.4):  # brackets under cantilever
        s.box(6.15,7.3,v-0.11,v+0.11,3.3,3.72,mat='trim')
    s.win(((7.45,-2.5),(7.45,0.7)),0.5,1.5,4.1,6.9,'arch')  # arched stair window in bay
    s.win(((7.25,-2.4),(7.25,0.6)),0.5,0.95,1.15,3.4)
    for v in (4.5,):
        s.win(W,(v+7.5)/16.7,0.9,1.15,3.4); s.win(W,(v+7.5)/16.7,0.9,4.35,6.8)
    s.dormer(-6.25,5.8,'W',7.75,w=1.5,h=1.6,depth=1.5)
    s.dormer(6.25,5.2,'E',7.75,w=1.5,h=1.6,depth=1.5)
    s.box(2.35,6.1,9.2,10.45,3.15,3.42,mat='trim')
    for u in (2.65,6.0): s.column(u,10.3,0.4,3.15,0.13)
    s.rail(((2.4,10.42),(6.05,10.42)),3.42,4.15,n=9)
    s.band(-6.1,6.1,-7.5,9.2,3.55,3.9,mat='trim',off=0.18)  # flared juncture
    s.band(-6.1,6.1,-7.5,9.2,7.25,7.6,mat='trim',off=0.13)
    s.band(-6.1,6.1,-7.5,9.2,0,0.7,mat='accent',off=0.07)
    # chimneys capped at/below stated 11.8m total
    s.chimney(1.8,6.2,9.4,11.7,w=1.0,mat='accent'); s.chimney(4.9,-5.8,8.8,11.4,w=0.95,mat='accent'); s.chimney(-1.5,-6.4,8.6,11.1,w=0.8,mat='accent')
    s.steps(F,0.5,w=2.2,top=0.4,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.6m/total 11.8m: 2.5 storeys + hip roof/tower dome from Photo 1; Overture height 7.48m corroborates eave.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
