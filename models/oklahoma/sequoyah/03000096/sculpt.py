#!/usr/bin/env python3
"""First Presbyterian Church (03000096), 120 S. Oak St., Sallisaw.
Evidence read/viewed: 1918 Classical Revival/Greek Revival church, main facade west on S Oak St, secondary facades north/south, rear east alley; symmetrical monumental west front with portico, brick pilasters with stone bases/egg-and-dart capitals, ribbed metal-clad dome with skylight on raised octagonal base above three pediments, gabled roofs + rear pediment, wide wood frieze/raking cornices, blended rough brick deep purple-gray to terra-cotta with stone lintels, concrete foundation/water table, major + four secondary chimneys. Photos 1-4 viewed (west front, portico, south, rear/north-east).
MATCH: REJECTED named cand0 'First Presbyterian Church' score25.0 dist171.2m area1088m2 57.6m long (later campus/merged, north); chosen nearest cand1 15.1m score24.9 (<=25m, 120 S Oak, facade west, Creek St south) area399m2 with west portico protrusion in outline; identity_held. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0deg from east, v perpendicular. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="03000096"; NAME='First Presbyterian Church'; GERS="c72b263e-9571-4f0f-aa4b-69f39b3ba7d3"
ANG=0; EAVE=6.8; TOTAL=13.0
WALL=[0.5, 0.3, 0.26, 1]; ROOF=[0.38, 0.4, 0.42, 1]; ACCENT=[0.2, 0.22, 0.25, 1]; TEXTURE="brick"
ANCHOR=(-94.78830548,35.45788951)
FOOTPRINTS=[{'gersId': 'c72b263e-9571-4f0f-aa4b-69f39b3ba7d3', 'version': 4, 'outline': [[-94.7883423, 35.4578404], [-94.7883418, 35.4578185], [-94.7881165, 35.4578218], [-94.7881198, 35.4579725], [-94.7883585, 35.457969], [-94.7883576, 35.4579275], [-94.7884046, 35.4579269], [-94.7884027, 35.4578395], [-94.7883423, 35.4578404]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000090000006b23433374b257c0cf64a4839aba414077442a3174b257c07c80eecb99ba4140083c308070b257c0ab329de799ba41402095078e70b257c0d2fbc6d79eba414083c1357774b257c079ca6aba9eba414065636f7374b257c032384a5e9dba41400641913875b257c0b5ba41599dba41400025993075b257c093a8177c9aba41406b23433374b257c0cf64a4839aba4140",-94.78830548,35.45788951)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-4.8,16.9,-7.6,8.9,0,6.8); s.roof_gable(-4.8,16.9,-7.6,8.9,6.8,9.0,axis='u',over=0.4)  # main block, rear gable
    s.walls(-9.0,-4.8,-4.2,3.6,0,6.8); s.roof_gable(-9.2,-4.6,-4.6,4.0,6.8,8.9,axis='u',over=0.3)  # west portico/pediment projection in footprint
    s.cyl(6.0,0.6,5.6,7.6,9.2,mat='wall',seg=8); s.cone(6.0,0.6,5.9,9.2,11.8,mat='roof',seg=16)  # octagonal dome base + ribbed metal dome (cone approx)
    W=((-9.0,3.6),(-9.0,-4.2))  # west front
    s.win(W,0.5,1.9,0.7,3.9,'door')
    for t in (0.16,0.84): s.win(W,t,1.15,1.6,4.6)
    for seg in (((16.9,8.9),(-4.8,8.9)),((-4.8,-7.6),(16.9,-7.6))):  # north/south secondary facades
        for t in (0.14,0.32,0.5,0.68,0.86): s.win(seg,t,1.35,1.7,5.2); s.win(seg,t,1.1,0.35,1.35)
    E=((16.9,-7.6),(16.9,8.9))
    for t in (0.25,0.5,0.75): s.win(E,t,1.15,1.7,4.8)
    for v in (-3.4,-1.15,1.15,3.4): s.column(-9.45,v,0.7,6.7,0.34,mat='trim')  # portico columns
    s.roof_gable(-1.0,5.0,6.2,9.3,6.8,8.6,axis='v',over=0.25); s.roof_gable(-1.0,5.0,-8.0,-4.9,6.8,8.6,axis='v',over=0.25)  # north/south pediments
    s.band(-4.8,16.9,-7.6,8.9,6.35,6.8,mat='trim',off=0.09)  # wide frieze/cornice
    s.box(-9.2,17.1,-7.85,9.15,0,0.75,mat='trim')  # concrete foundation/water table
    s.chimney(14.8,5.5,7.6,10.4,0.9); s.chimney(14.8,-4.5,7.6,10.0,0.7); s.chimney(-2.5,7.2,7.2,9.6,0.7); s.chimney(-2.5,-6.0,7.2,9.6,0.7)  # major + secondary chimneys
    s.steps(W,0.5,w=4.6,top=0.7,n=4)
    # Stage 5 fix (judge largest discrepancy)
    for v in (-3.6,-1.2,1.2,3.6): s.column(-9.85,v,0.55,6.75,0.46,mat='trim'); s.box(-10.35,-9.35,v-0.55,v+0.55,6.25,6.8,mat='trim')
    s.roof_gable(-10.3,-4.4,-4.9,4.3,6.75,9.25,axis='u',over=0.25,gable='trim')
    s.box(-9.55,-9.3,-4.3,3.7,5.95,6.55,mat='trim')  # portico frieze
    s.cyl(6.0,0.6,5.75,7.4,9.9,mat='trim',seg=8); s.cone(6.0,0.6,6.05,9.9,12.55,mat='roof',seg=8)
    s.cyl(6.0,0.6,1.05,12.35,13.0,mat='trim',seg=8)  # dome skylight
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.8m/total 11.8m from nomination storeys/dimensions + photo proportion; Overture height not used as truth.",photo_credit="NRHP nomination Photos PDF (see README for substitute/not-digitized cases)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
