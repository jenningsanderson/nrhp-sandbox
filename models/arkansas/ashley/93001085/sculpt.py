#!/usr/bin/env python3
"""Crossett Experimental Forest Building No. 6 (93001085), AR 133 S of Crossett, Crossett.
Evidence: c.1940 CCC Plain Traditional/Craftsman, 1.5-story rectangular, gable composition roof, novelty siding, continuous cast concrete foundation, no chimney. North pair six-pane casements + small porch two columns gabled roof single door, central fan-shaped louvered vent half-story. West pair casements, garage door, casement, door, stationary + casement. South glass enclosed greenhouse. East pair casements front/rear, double door to modern building via covered walkway + casement. Photo viewed north: dark novelty siding, huge louver vent, paired casements, porch right. Photos PDF placeholder; plate in Text viewed.
MATCH: score 34.1, dist 5.9m, area 59.1m2, margin only 4.0 over 208m2 east building; that larger east footprint is rejected as the documented more-modern building reached by covered walkway, small 7.2x9.8m fits storage/office + greenhouse; identity_held=true (low margin). Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0deg from east, v 90deg CCW. No procedural generator; explicit dimensions from evidence."""
import math, sys
from pathlib import Path
REF="93001085"; NAME='Crossett Experimental Forest Building No. 6'; GERS="a9bd0c7c-09f1-4692-b49d-5f29b799c03d"
ANG=0; EAVE=3.2; TOTAL=5.8
WALL=[0.42, 0.36, 0.28, 1]; ROOF=[0.3, 0.29, 0.27, 1]; ACCENT=[0.55, 0.65, 0.62, 1]; TEXTURE="wood"
ANCHOR=(-91.93889156,33.03282234)
FOOTPRINTS=[{'gersId': 'a9bd0c7c-09f1-4692-b49d-5f29b799c03d', 'version': 4, 'outline': [[-91.938915, 33.0328579], [-91.9389243, 33.0327743], [-91.9388564, 33.032769], [-91.9388471, 33.0328526], [-91.938915, 33.0328579]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000053aef02e17fc56c027f50ab034844040dc7af25517fc56c01c53c1f231844040fb68273916fc56c04ca94bc631844040729c251216fc56c0564b95833484404053aef02e17fc56c027f50ab034844040",-91.93889156,33.03282234)
T,_th=uv_transform(ANG)
def massing(s):
    s.walls(-3.5,3.5,-1.8,4.8,0,EAVE)
    s.roof_gable(-3.5,3.5,-1.8,4.8,EAVE,TOTAL,axis='v',over=0.4)
    s.walls(-3.5,3.5,-4.8,-1.8,0,2.7,mat='accent')  # south greenhouse glass
    s.roof_shed_v(-3.5,3.5,-4.8,-1.8,2.7,3.25,over=0.3)
    s.box(0.4,3.3,4.8,6.0,2.55,2.8,mat='roof')  # north porch roof
    s.roof_gable(0.4,3.3,4.8,6.0,2.8,3.7,axis='v',over=0.25)
def openings(s):
    N=((-3.5,4.8),(3.5,4.8)); W=((-3.5,4.8),(-3.5,-1.8)); E=((3.5,-1.8),(3.5,4.8)); S=((3.5,-4.8),(-3.5,-4.8))
    s.win(N,0.28,1.9,1.15,2.25); s.win(N,0.74,1.05,0.2,2.45,'door')
    s.win(N,0.5,2.3,3.75,5.15)  # fan/louver vent (rectangular read, photo scale)
    s.win(W,0.22,1.5,1.15,2.25); s.win(W,0.55,1.9,0.15,2.5,'door'); s.win(W,0.85,0.95,1.15,2.25)
    s.win(E,0.22,1.5,1.15,2.25); s.win(E,0.55,1.5,0.2,2.45,'door'); s.win(E,0.86,1.5,1.15,2.25)
    for t in (0.2,0.5,0.8): s.win(S,t,1.7,0.45,2.45)
    s.column(0.7,5.8,0,2.8,0.11); s.column(3.0,5.8,0,2.8,0.11)
def refine(s):
    s.band(-3.5,3.5,-4.8,4.8,0,0.35,mat='trim',off=0.05)  # concrete foundation
    s.box(3.5,5.2,-0.6,0.6,2.45,2.65,mat='roof')  # covered walkway stub east
def build():
    s=UVSculptor(PTS,T,_th)
    massing(s); openings(s); refine(s)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.2m/total 5.8m from nomination form, story count and photo proportion; Overture height None not used as eave.",photo_credit="NRHP nomination Text PDF photo plates")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
