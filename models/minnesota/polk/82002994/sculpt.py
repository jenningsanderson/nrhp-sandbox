#!/usr/bin/env python3
"""Church of St. Peter--Catholic (82002994), Off US 2, Crookston.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF. 1914-15 brick Neo-Gothic church, rectangular central-aisle plan, apsidal rear, simple gable roof, symmetrical front with central entry in prominent tower flanked by lancet windows with quatrefoil tracery, tower double-tier tripartite stained glass with quatrefoil, engaged buttresses at tower/corner tourelles defining four longitudinal side bays, octagonal belfry and spire, corbelled gable/eave detail; adjacent 1902 two-story frame rectory, cubiform, low truncated hip, full-front porch with paired Doric columns. Photo 1 (looking northwest) viewed: tall spire, white-capped tourelles, four side lancets, rear chimney/annex.
MATCH: score 33.6, dist 6.4m, area 577.3m2, margin 28.7 over next; nearest <=25m assumptive (identity_held). Footprint merges church nave (15x26.4m south) with rectory block NE (NumCBldg=2), matching nomination complex; church modelled as principal, rectory as documented secondary mass. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at -6.4deg from east, coordinates in metres about anchor; explicit sub-masses in build().
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="82002994"; NAME="Church of St. Peter--Catholic"; GERS="bd7cb0f6-f8db-4f6f-92a3-40ec55bf0ed1"
ANG=-6.4; EAVE=7.5; TOTAL=26.0
WALL=[0.48, 0.24, 0.18, 1]; ROOF=[0.32, 0.33, 0.36, 1]; ACCENT=[0.85, 0.82, 0.75, 1]; TEXTURE="brick"
ANCHOR=(-96.44833960,47.79247682)
FOOTPRINTS=[
 {'gersId': 'bd7cb0f6-f8db-4f6f-92a3-40ec55bf0ed1', 'version': 2, 'outline': [[-96.448485, 47.7924963], [-96.4484417, 47.7924931], [-96.4484795, 47.792266], [-96.4482798, 47.7922511], [-96.4482402, 47.7924888], [-96.448198, 47.7924857], [-96.4481799, 47.7925943], [-96.4483026, 47.7926035], [-96.4483134, 47.7925386], [-96.4484759, 47.7925508], [-96.448485, 47.7924963]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b000000c8ef6dfab31c58c0bb59cd8470e5474069ead044b31c58c02067f56970e547404b5b5ce3b31c58c0cadde7f868e54740461dc29db01c58c02a5cea7b68e5474029f0a9f7af1c58c02039e34570e547407d08aa46af1c58c01a06e22b70e547405f4ebffaae1c58c07dbfe2ba73e547408e6d63fdb01c58c0fa980f0874e54740f3d6af2ab11c58c0a8e8a3e771e54740d4e242d4b31c58c09635fb4d72e54740c8ef6dfab31c58c0bb59cd8470e54740",-96.44833960,47.79247682)
T,_th=uv_transform(ANG)
def S(u0,v0,u1,v1): return ((u0,v0),(u1,v1))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-7.8,7.2,-24.3,2.1,0,EAVE)
    s.roof_gable(-7.8,7.2,-24.3,2.1,EAVE,11.0,axis='v',over=0.35)
    s.walls(-2.6,2.0,-26.2,-22.6,0,13.5)  # central front tower
    s.cyl(-0.3,-24.4,2.5,13.5,16.5,mat='wall',seg=8)  # octagonal belfry
    s.cone(-0.3,-24.4,2.7,16.5,TOTAL,mat='roof',seg=8)  # octagonal spire
    s.walls(1.2,10.4,2.2,14.2,0,6.4)  # rectory (documented secondary)
    s.roof_hip(1.2,10.4,2.2,14.2,6.4,8.6,2.6,over=0.4)
    # Stage 2: openings/features
    for t in (0.18,0.38,0.58,0.78):
        s.win(((-7.8,-20),(-7.8,0)),t,1.15,2.2,6.2,'gothic')
        s.win(((7.2,0),(7.2,-20)),t,1.15,2.2,6.2,'gothic')
    s.win(((-7.8,-24.3),(-2.6,-24.3)),0.5,1.15,2.2,6.2,'gothic')
    s.win(((2.0,-24.3),(7.2,-24.3)),0.5,1.15,2.2,6.2,'gothic')
    s.win(((-2.6,-26.2),(2.0,-26.2)),0.5,1.9,0.9,4.6,'gothic')
    s.win(((-2.6,-26.2),(2.0,-26.2)),0.5,2.2,6.0,11.8,'gothic')
    for t in (0.3,0.7):
        s.win(((1.2,2.2),(10.4,2.2)),t,0.95,1.1,2.7); s.win(((1.2,2.2),(10.4,2.2)),t,0.95,3.9,5.7)
    s.win(((1.2,2.2),(10.4,2.2)),0.5,1.1,0.2,2.6,'door')
    # Stage 3: materials/refinement
    for u in (-7.8,7.2):
        s.cyl(u,-24.3,0.65,0,8.6,mat='wall',seg=8); s.cone(u,-24.3,0.8,8.6,10.4,mat='trim',seg=8)
    for v in (-20,-14.5,-9,-3.5,1.5):
        s.box(-8.25,-7.55,v-0.35,v+0.35,0,7.0,mat='wall'); s.box(6.95,7.65,v-0.35,v+0.35,0,7.0,mat='wall')
    s.band(-7.8,7.2,-24.3,2.1,7.05,7.5,mat='trim',off=0.09)
    s.column(-0.3,-24.4,TOTAL-0.4,TOTAL+1.1,0.05,mat='trim')
    s.chimney(4.5,0.5,9.0,12.6,0.9)
    s.box(1.6,10.0,0.4,2.2,2.9,3.15,mat='roof')  # rectory porch roof
    for u in (2.2,4.4,7.2,9.4): s.column(u,0.7,0,2.9,0.13,mat='trim')
    s.steps(((-2.6,-26.2),(2.0,-26.2)),0.5,w=3.0,top=0.9,n=4)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.5m/total 26.0m from nomination form, documented dimensions where given, and photo proportion; Overture height not used as authority.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
