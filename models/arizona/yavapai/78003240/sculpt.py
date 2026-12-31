#!/usr/bin/env python3
"""Martin/Ling House (78003240), 125 N. Pleasant, Prescott, Arizona.
Evidence read/viewed: NPS nomination inventory Text PDF (physical description) + Photos PDF viewed in cache-az5-1. 1892-95 Victorian melange, two-story wood frame asymmetrical, truncated hip roof with gable extensions, irregular plan approx 30ft wide x 50ft long to outer limits, shingles + horizontal siding, bell-shaped corner turret and lightly detailed front porch. Photo viewed: wrap porch, cross gable, turret behind.
MATCH: Chosen e97b60e9 (score 26.0, dist 14.0m, area 183.6m2, 10.9m front x 16.8m deep vs 30x50ft=9.1x15.2m outer limits, east side N Pleasant = odd 125). Duplicate claims by Clark 109/Otis 113 resolved by address order south-to-north (d7292ae9 L-shaped to Otis, this to Martin). identity_held. Anchor = footprint ring vertex-mean (-112.46430250,34.54225950), never NRHP point [-112.46454421399994, 34.542330863000075].
Frame: u along front facade (W=10.94m), v depth (D=16.78m), front facade at +v, ANG=90deg. Openings placed on modelled walls (porch/main-block walls inset from footprint bbox where noted), porches attached to those walls.
No procedural generator; explicit dimensions/features from evidence above. Unseen elevations follow documented rhythm; inference flagged in README."""
import math, sys
from pathlib import Path
REF="78003240"; NAME="Martin/Ling House"; GERS="e97b60e9-ee35-479c-9b99-51ea7c4d8ed1"
ANG=90; EAVE=6.2; TOTAL=10.35; W=10.943; D=16.780
U0=-5.472; U1=5.472; V0=-8.390; V1=8.390
WALL=[0.92, 0.9, 0.84, 1]; ROOF=[0.38, 0.3, 0.24, 1]; ACCENT=[0.16, 0.2, 0.24, 1]; TEXTURE="clapboard"
ANCHOR=(-112.46430250,34.54225950)
FOOTPRINTS=[
 {'gersId': 'e97b60e9-ee35-479c-9b99-51ea7c4d8ed1', 'version': 2, 'outline': [[-112.464211, 34.54221], [-112.464211, 34.542309], [-112.464394, 34.542309], [-112.464394, 34.54221], [-112.464211, 34.54221]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000062dc0da2b51d5cc036c824236745414062dc0da2b51d5cc0caa99d616a4541405a9d9ca1b81d5cc0caa99d616a4541405a9d9ca1b81d5cc036c824236745414062dc0da2b51d5cc036c8242367454140",-112.46430250,34.54225950)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 5 fix: bell-profile turret (stacked flare + two-stage cap), truncated hip with flat
    # cap + gable extensions, wrap porch front+side, side openings on modelled walls. Front west=+v.
    s.walls(U0,U1-2.4,V0,V1-2.1,0,EAVE)
    s.roof_hip(U0,U1-2.4,V0,V1-2.1,EAVE,8.35,3.1,over=0.5)  # truncated hip
    s.box(U0+2.2,U1-4.6,V0+3.2,V1-4.4,8.3,8.62,mat='roof')  # flat truncation cap
    s.roof_gable(U0,U0+5.8,V0+2.2,V1-2.1,EAVE-0.25,TOTAL,axis='v',over=0.38)
    s.roof_gable(U0+1.0,U1-2.4,V0,V0+5.4,EAVE-0.25,8.9,axis='u',over=0.35)
    # bell turret: wide base, flare band, narrower upper drum, flared skirt + steep cap
    tu,tv=U1-1.85,V1-2.15
    s.cyl(tu,tv,2.0,0,4.4,mat='wall',seg=14)
    s.cyl(tu,tv,2.22,4.4,4.85,mat='trim',seg=14)
    s.cyl(tu,tv,1.78,4.85,7.55,mat='wall',seg=14)
    s.cone(tu,tv,2.55,7.55,8.55,mat='roof',seg=14)
    s.cone(tu,tv,1.95,8.45,10.35,mat='roof',seg=14)
    s.cyl(tu,tv,0.14,10.3,10.75,mat='trim',seg=8)
    Tf=((tu-1.0,tv+1.92),(tu+1.0,tv+1.92))
    s.win(Tf,0.5,0.95,1.1,3.1); s.win(Tf,0.5,0.9,5.15,7.15)
    s.box(U0,U1-2.4,V1-2.1,V1,0,0.4,mat='trim')
    s.box(U0-0.02,U0+1.75,V0+3.0,V1-2.1,0,0.4,mat='trim')  # wrap porch deck, u-low side
    Fm=((U0,V1-2.1),(U1-2.4,V1-2.1))
    s.win(Fm,0.55,1.25,0.4,2.75,'door')
    s.win(Fm,0.18,1.25,0.95,2.9); s.win(Fm,0.85,1.15,0.95,2.9)
    for t in (0.18,0.55,0.85):
        s.win(Fm,t,1.1,4.0,6.05)
    s.win(Fm,0.18,0.95,6.85,8.5)
    for seg in (((U0,V0),(U0,V1-2.1)),((U1-2.4,V1-2.1),(U1-2.4,V0))):
        for t in (0.2,0.48,0.76):
            s.win(seg,t,0.98,1.0,2.85); s.win(seg,t,0.98,4.0,6.0)
    BkM=((U1-2.4,V0),(U0,V0))
    s.win(BkM,0.3,0.98,4.0,6.0); s.win(BkM,0.62,1.1,0.35,2.55,'door'); s.win(BkM,0.85,0.98,1.0,2.85)
    for u in (U0+0.4,U0+3.4,U0+6.2,U1-2.9):
        s.column(u,V1-0.3,0.4,3.35,0.13)
    s.box(U0-0.15,U1-2.25,V1-2.3,V1+0.15,3.35,3.62,mat='roof')
    for v in (V0+3.6,V0+7.2,V1-3.0):
        s.column(U0+1.45,v,0.4,3.35,0.13)
    s.box(U0-0.15,U0+1.9,V0+2.85,V1-2.0,3.35,3.62,mat='roof')
    s.rail(((U0+0.2,V1-0.15),(U1-2.7,V1-0.15)),0.4,1.22,n=10)
    s.rail(((U0+1.6,V0+3.2),(U0+1.6,V1-2.3)),0.4,1.22,n=8)
    s.band(U0,U1-2.4,V0,V1-2.1,5.92,6.2,mat='trim',off=0.1)
    s.steps(((U0,V1),(U1,V1)),0.42,w=2.1,top=0.4,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.2m/total 10.35m from nomination stories/form + photo proportion; Overture height not used as eave.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
