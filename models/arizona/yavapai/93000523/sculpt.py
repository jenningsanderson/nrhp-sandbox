#!/usr/bin/env python3
"""Sycamore Ranger Station (93000523), Forest Rd. 68F SW of Camp Verde, Prescott NF, Camp Verde.
Evidence: 1940 Sycamore Ranger Station residence (CCC, plan B-8102): rectangular frame house, horizontal weatherboard siding, concrete foundation, gabled asphalt roof, two projecting porches front and rear, 2 bedrooms/living/kitchen/bath. Photo p.1 viewed: white weatherboard, screened front porch along long side, one chimney.
MATCH: named candidate 'Sycamore Cabin' 36.6m, 109m2, name+size convergence over nearer unnamed 118m2 candidate; L outline includes porch projection. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 46deg from east; openings placed on modelled sub-block walls, never bbox.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="93000523"; NAME='Sycamore Ranger Station'; GERS="dd6f7308-5def-4bc0-8528-f113b5088391"
ANG=46; EAVE=3.2; TOTAL=5.3
WALL=[0.93, 0.91, 0.86, 1]; ROOF=[0.36, 0.34, 0.32, 1]; ACCENT=[0.25, 0.28, 0.24, 1]; TEXTURE="clapboard"
ANCHOR=(-111.97003103333333,34.351783866666665)
FOOTPRINTS=[{'gersId': 'dd6f7308-5def-4bc0-8528-f113b5088391', 'version': 2, 'outline': [[-111.9700405, 34.3518517], [-111.9701256, 34.3517781], [-111.9700397, 34.3517104], [-111.9699791, 34.3517628], [-111.9700129, 34.3517895], [-111.9699884, 34.3518107], [-111.9700405, 34.3518517]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000e9d2bf2415fe5bc06045fc79092d4140cb40af8916fe5bc079799510072d414096d4642115fe5bc0e0d4acd8042d41406d13382314fe5bc086f93c90062d4140ae8cfcb014fe5bc0c1c93670072d4140f6df394a14fe5bc002710d22082d4140e9d2bf2415fe5bc06045fc79092d4140",-111.97003103333333,34.351783866666665)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-6.4,1.6,-5.1,5.8,0,EAVE); s.roof_gable(-6.4,1.6,-5.1,5.8,EAVE,TOTAL,axis='v',over=0.45)
    E=((1.6,-5.1),(1.6,5.8)); W=((-6.4,5.8),(-6.4,-5.1)); N=((-6.4,5.8),(1.6,5.8)); Sth=((1.6,-5.1),(-6.4,-5.1))
    s.win(E,0.55,1.0,0.15,2.45,'door')
    for t in (0.2,0.85): s.win(E,t,0.9,1.0,2.5)
    for t in (0.25,0.55,0.85): s.win(W,t,0.9,1.0,2.5)
    s.win(N,0.5,0.85,1.0,2.5); s.win(N,0.5,0.6,3.7,4.5); s.win(Sth,0.5,0.85,1.0,2.5)
    # screened front porch attached to east long wall, inside L projection
    s.box(1.6,4.7,-0.8,5.6,0,0.25,mat='trim'); s.box(1.6,4.9,-1.0,5.8,2.65,2.9,mat='roof')
    for v in (-0.6,1.4,3.4,5.4): s.column(4.55,v,0.25,2.65,0.08)
    s.rail(((4.6,-0.7),(4.6,5.5)),0.3,1.0,n=12)
    # rear projecting porch attached to west wall
    s.box(-8.2,-6.4,-1.5,2.5,0,0.25,mat='trim'); s.box(-8.4,-6.4,-1.7,2.7,2.55,2.8,mat='roof')
    for v in (-1.3,2.3): s.column(-8.05,v,0.25,2.55,0.08)
    s.chimney(-2.4,2.8,4.4,6.1,0.55)
    s.steps(((4.7,-0.8),(4.7,5.6)),0.55,w=1.5,top=0.3,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.2m/total 5.3m from nomination stories/dimensions + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
