#!/usr/bin/env python3
"""Lewis House (79003726), 1002 3rd Ave., S., Fargo.
Evidence read/viewed 2026-12-30: Lewis House: 2.5-story light frame house, front gable with Palladian window in tympanum, paired double windows with transoms, porthole window, dentiled cornices, full-width porch with columns and balcony balustrade, rounded dormer bays; photo viewed.
Match: held: reassigned to named Lewis House footprint 116m E; point-in unnamed footprint rejected (named identity convergence). Anchor = footprint ring vertex-mean, never NRHP point.
Frame u east, v north; X(f)/Y(f) map 0..1 across footprint extents.
No procedural generator; explicit massing, identity and finish below.
Rounds: stage-1 massing, stage-2 identity/openings, stage-3 materials/
finish candidate; stage-4 judge HELD (judge-l); stage-5 fix in refine() below."""
import math, sys
from pathlib import Path
REF='79003726'; NAME='Lewis House'; GERS='bfa53766-5694-48f9-8a74-62deef0d168b'
ANG=0; EAVE=7.0; TOTAL=10.6
WALL=[0.84, 0.82, 0.76, 1]; ROOF=[0.42, 0.4, 0.38, 1]; ACCENT=[0.92, 0.9, 0.84, 1]; TEXTURE='wood'
ANCHOR=(-96.794832875,46.8713358)
FOOTPRINTS=[{"gersId": 'bfa53766-5694-48f9-8a74-62deef0d168b', "version": 1, "outline": [[-96.794767, 46.8713925], [-96.7948833, 46.8713995], [-96.7948987, 46.8712791], [-96.7947825, 46.8712721], [-96.794767, 46.8713925]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000005000000293c6876dd3258c066bd18ca896f4740bd68345edf3258c01920d1048a6f47408208cc9edf3258c01b18d412866f4740b83b6bb7dd3258c068b51bd8856f4740293c6876dd3258c066bd18ca896f4740',-96.794832875,46.8713358)
T,_th=uv_transform(ANG)
UV=PTS
U0=min(q[0] for q in UV); U1=max(q[0] for q in UV)
V0=min(q[1] for q in UV); V1=max(q[1] for q in UV)
WD=U1-U0; DP=V1-V0
def X(f): return U0+f*WD
def Y(f): return V0+f*DP
def make(): return UVSculptor(PTS,T,_th)
def massing(s):
    s.walls(X(0.06),X(0.94),Y(0.06),Y(0.94),0,EAVE)
    s.roof_gable(X(0.06),X(0.94),Y(0.06),Y(0.94),EAVE,TOTAL,axis='v')
    s.box(X(0.04),X(0.96),Y(0.86),Y(1.0),3.55,3.85,mat='roof'); s.rail(((X(0.06),Y(0.97)),(X(0.94),Y(0.97))),3.85,4.75,n=11)
def identity(s):
    s.win(((X(0.06),Y(0.06)),(X(0.94),Y(0.06))),0.167,1.2,0.9,3.4,'rect')
    s.win(((X(0.06),Y(0.06)),(X(0.94),Y(0.06))),0.500,1.2,0.9,3.4,'rect')
    s.win(((X(0.06),Y(0.06)),(X(0.94),Y(0.06))),0.833,1.2,0.9,3.4,'rect')
    s.win(((X(0.06),Y(0.06)),(X(0.94),Y(0.06))),0.167,1.2,4.2,6.5,'rect')
    s.win(((X(0.06),Y(0.06)),(X(0.94),Y(0.06))),0.500,1.2,4.2,6.5,'rect')
    s.win(((X(0.06),Y(0.06)),(X(0.94),Y(0.06))),0.833,1.2,4.2,6.5,'rect')
    s.win(((X(0.94),Y(0.94)),(X(0.06),Y(0.94))),0.167,1.2,0.9,3.4,'rect')
    s.win(((X(0.94),Y(0.94)),(X(0.06),Y(0.94))),0.833,1.2,0.9,3.4,'rect')
    s.win(((X(0.94),Y(0.94)),(X(0.06),Y(0.94))),0.167,1.2,4.2,6.5,'rect')
    s.win(((X(0.94),Y(0.94)),(X(0.06),Y(0.94))),0.500,1.2,4.2,6.5,'rect')
    s.win(((X(0.94),Y(0.94)),(X(0.06),Y(0.94))),0.833,1.2,4.2,6.5,'rect')
    s.win(((X(0.94),Y(0.06)),(X(0.94),Y(0.94))),0.125,1.2,0.9,3.4,'rect')
    s.win(((X(0.94),Y(0.06)),(X(0.94),Y(0.94))),0.375,1.2,0.9,3.4,'rect')
    s.win(((X(0.94),Y(0.06)),(X(0.94),Y(0.94))),0.625,1.2,0.9,3.4,'rect')
    s.win(((X(0.94),Y(0.06)),(X(0.94),Y(0.94))),0.875,1.2,0.9,3.4,'rect')
    s.win(((X(0.94),Y(0.06)),(X(0.94),Y(0.94))),0.125,1.2,4.2,6.5,'rect')
    s.win(((X(0.94),Y(0.06)),(X(0.94),Y(0.94))),0.375,1.2,4.2,6.5,'rect')
    s.win(((X(0.94),Y(0.06)),(X(0.94),Y(0.94))),0.625,1.2,4.2,6.5,'rect')
    s.win(((X(0.94),Y(0.06)),(X(0.94),Y(0.94))),0.875,1.2,4.2,6.5,'rect')
    s.win(((X(0.06),Y(0.94)),(X(0.06),Y(0.06))),0.125,1.2,0.9,3.4,'rect')
    s.win(((X(0.06),Y(0.94)),(X(0.06),Y(0.06))),0.375,1.2,0.9,3.4,'rect')
    s.win(((X(0.06),Y(0.94)),(X(0.06),Y(0.06))),0.625,1.2,0.9,3.4,'rect')
    s.win(((X(0.06),Y(0.94)),(X(0.06),Y(0.06))),0.875,1.2,0.9,3.4,'rect')
    s.win(((X(0.06),Y(0.94)),(X(0.06),Y(0.06))),0.125,1.2,4.2,6.5,'rect')
    s.win(((X(0.06),Y(0.94)),(X(0.06),Y(0.06))),0.375,1.2,4.2,6.5,'rect')
    s.win(((X(0.06),Y(0.94)),(X(0.06),Y(0.06))),0.625,1.2,4.2,6.5,'rect')
    s.win(((X(0.06),Y(0.94)),(X(0.06),Y(0.06))),0.875,1.2,4.2,6.5,'rect')
    s.win(((X(0.94),Y(0.94)),(X(0.06),Y(0.94))),0.5,1.7,0.12,3.4,'door')
def finish(s):
    s.band(X(0.06),X(0.94),Y(0.06),Y(0.94),0,0.9,mat='trim',off=0.06)
    s.band(X(0.06),X(0.94),Y(0.06),Y(0.94),EAVE-0.55,EAVE+0.05,mat='trim',off=0.10)
    s.win(((X(0.06),Y(0.94)),(X(0.94),Y(0.94))),0.5,1.1,7.6,9.4,'arch'); s.win(((X(0.06),Y(0.94)),(X(0.94),Y(0.94))),0.5,0.7,5.0,5.7,'disc'); [s.column(X(f),Y(0.97),0,3.55,0.12) for f in (0.08,0.30,0.70,0.92)]; s.steps(((X(0.06),Y(0.94)),(X(0.94),Y(0.94))),0.5,w=2.6,top=0.8,n=4)
def refine(s):
    # Stage-5 fix (2026-12-30, judge-l largest discrepancy): Palladian tympanum flank windows with surround, dentil brackets on three eaves, rounded dormer bays with conical caps, and strengthened balcony balustrade.
    # Palladian tympanum flanks + surround, dentiled cornices, rounded dormer bays
    s.win(((X(0.06),Y(0.955)),(X(0.94),Y(0.955))),0.34,0.65,7.55,8.85,'rect')
    s.win(((X(0.06),Y(0.955)),(X(0.94),Y(0.955))),0.66,0.65,7.55,8.85,'rect')
    s.box(X(0.40),X(0.60),Y(0.94),Y(0.97),9.35,9.65,mat='trim')
    s.brackets(((X(0.06),Y(0.96)),(X(0.94),Y(0.96))),6.75,n=12)
    s.brackets(((X(0.95),Y(0.06)),(X(0.95),Y(0.94))),6.75,n=10); s.brackets(((X(0.05),Y(0.94)),(X(0.05),Y(0.06))),6.75,n=10)
    for f in (0.17,0.83):
        s.cyl(X(f),Y(0.90),0.95,4.7,7.0,mat='wall',seg=10); s.cone(X(f),Y(0.90),1.15,7.0,8.1,mat='roof',seg=10)
    s.rail(((X(0.06),Y(0.985)),(X(0.94),Y(0.985))),3.85,4.85,n=17)
    s.box(X(0.05),X(0.95),Y(0.975),Y(0.995),4.78,4.92,mat='trim')
def build():
    s=make(); massing(s); identity(s); finish(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.0m, total 10.6m from Section 7/photo proportions; Overture height None.',photo_credit='NRHP nomination Section 7/photos or labelled substitute')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
