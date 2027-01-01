#!/usr/bin/env python3
"""Cusseta Industrial High School (11000184), 113 Sandy Rd, Cusseta, Georgia.
Evidence: 1930 Rosenwald 'Two-Teacher Community School': one-story frame, weatherboard, brick piers, T plan - two classrooms in side-gable main block, industrial classroom in cross-gable front room, recessed entrance each side of front gable (small porches), sash-window bank across front, two banks of six windows across back, asphalt-shingle side-gable roof, exposed rafter ends/brackets, brick chimney venting classroom stoves. Photos PDF not digitized (1.9KB placeholder) - text-only.
MATCH: Chosen d59cfe58 score 38.1, dist 1.9m, area 184.8m2, 20.3x9.5m, Overture height 5.7m. Nearest bb38d702 (score 39.5, 0.5m) explicitly REJECTED: 41.6m2 is far too small for the documented three-room school. identity_held: margin is negative vs rejected nearest; footprint rectangle lacks the T projection, modelled as cross-gable front room within footprint depth.
Frame: u at -90.3deg, explicit dimensions/features from evidence; no generator."""
import sys
from pathlib import Path
REF="11000184"; NAME="Cusseta Industrial High School"; GERS="d59cfe58-2227-4b0d-8e95-8e15481e2585"
ANG=-90.3; EAVE=3.6; TOTAL=5.7
WALL=[0.88, 0.86, 0.8, 1]; ROOF=[0.3, 0.3, 0.32, 1]; ACCENT=[0.25, 0.28, 0.3, 1]; TEXTURE="wood"
ANCHOR=(-84.77234670,32.30170272)
FOOTPRINTS=[{'gersId': 'd59cfe58-2227-4b0d-8e95-8e15481e2585', 'version': 2, 'outline': [[-84.7723019, 32.3017937], [-84.7723948, 32.3017945], [-84.7723958, 32.3016109], [-84.7722943, 32.3016118], [-84.7723019, 32.3017937]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000e0c8f2646d3155c0c5d10b2da12640406e6699ea6e3155c06ccec133a12640405624cbee6e3155c0fece9b2f9b264040c85812456d3155c03a8b28379b264040e0c8f2646d3155c0c5d10b2da1264040",-84.77234670,32.30170272)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)

    s.walls(-10.1,10.2,-4.75,4.75,0.45,EAVE)
    for pu in range(-10,11,2):                        # brick piers, not a solid slab
        s.box(pu-0.22,pu+0.22,4.45,4.9,0,0.45,mat='accent'); s.box(pu-0.22,pu+0.22,-4.9,-4.45,0,0.45,mat='accent')
    for pv in (-3,-1,1,3):
        s.box(-10.35,-9.9,pv-0.22,pv+0.22,0,0.45,mat='accent'); s.box(9.95,10.4,pv-0.22,pv+0.22,0,0.45,mat='accent')
    s.roof_gable(-10.1,10.2,-4.75,4.75,EAVE,TOTAL,axis='u',over=0.35)
    # stage-5: documented T plan - industrial room projects 1.55m at front
    # (footprint rectangle lacks the projection; departure flagged in README)
    s.walls(-3.2,3.2,2.0,6.3,0.45,3.9)
    for pu in (-3,-1,1,3): s.box(pu-0.22,pu+0.22,5.95,6.4,0,0.45,mat='accent')
    s.roof_gable(-3.2,3.2,1.6,6.6,3.9,5.5,axis='v',over=0.25)

    F=((-3.2,6.3),(3.2,6.3)); Bk=((10.2,-4.75),(-10.2,-4.75))
    for t in (0.18,0.38,0.62,0.82): s.win(F,t,1.15,1.25,3.15)   # front sash bank
    for t in (0.06,0.13,0.2,0.27,0.34,0.41,0.59,0.66,0.73,0.8,0.87,0.94):
        s.win(Bk,t,1.05,1.2,3.2)                                # two banks of six, back
    for u in (-5.2,5.2):
        s.win(((u-0.6,4.75),(u+0.6,4.75)),0.5,1.1,0.45,2.75,'door')  # recessed entrances
    for seg in (((-10.1,-4.75),(-10.1,4.75)),((10.2,4.75),(10.2,-4.75))):
        s.win(seg,0.5,1.1,1.3,3.0)

    for u in (-5.2,5.2):  # small entrance porches
        s.box(u-1.1,u+1.1,4.75,6.0,2.95,3.12,mat='roof')
        s.column(u-0.95,5.85,0.45,2.95,0.07); s.column(u+0.95,5.85,0.45,2.95,0.07)
        s.steps(((u-0.8,5.9),(u+0.8,5.9)),0.5,w=1.6,top=0.45,n=2)
    s.chimney(0,-0.5,4.6,6.5,0.75,mat='accent')      # brick stove chimney (dark, not weatherboard)
    s.brackets(((-10,4.85),(10,4.85)),3.55,n=14)     # exposed rafter ends/brackets
    s.brackets(((10,-4.85),(-10,-4.85)),3.55,n=14)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.6m/total 5.7m from nomination/photo proportion; Overture height 5.6935529708862305.",photo_credit="NRHP nomination Text/Photos PDFs (cache-ga2)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
