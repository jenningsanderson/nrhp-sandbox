#!/usr/bin/env python3
"""Svenska Mission Kyrka i Sodre Maple Ridge (80002077), Co. Hwy. 1, Brahm, Minnesota.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (see README for text-only/not-digitized labels). 1897 simple Gothic Revival Swedish Mission church, one story white narrow clapboard, gable roof with central chimney, double-hung pointed-upper-sash windows evenly spaced east/west/south, pointed motif above double four-panel doors, three steps with metal railing (photo). Front north gable end inferred from window elevations.
MATCH: score 31.1 dist 8.9m nearest by far (next 99.3m), 6.9x9.9m small church; assumptive nearest<=25m on Co Hwy 1, identity_held. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u east width 6.9m, v north depth 9.9m, rooted in Overture footprint bbox 6.9x9.9m.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="80002077"; NAME='Svenska Mission Kyrka i Sodre Maple Ridge'; GERS="b9c8e5b8-aad4-4724-810a-facd791667bd"
ANG=0.0; EAVE=3.9; TOTAL=6.6; W=6.88; D=9.88
U0=-3.44; U1=3.44; V0=-4.94; V1=4.94
WALL=[0.92, 0.9, 0.84, 1]; ROOF=[0.3, 0.3, 0.32, 1]; ACCENT=[0.18, 0.2, 0.24, 1]; TEXTURE="clapboard"
ANCHOR=(-93.32793143,45.66615058)
FOOTPRINTS=[
 {'gersId': 'b9c8e5b8-aad4-4724-810a-facd791667bd', 'version': 4, 'outline': [[-93.3279757, 45.6661939], [-93.3279729, 45.6661059], [-93.3278872, 45.6661072], [-93.3278899, 45.6661953], [-93.3279757, 45.6661939]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000007e58ca8dfd5457c0b9a57ad745d546405bde0b82fd5457c0191648f542d54640bb31981afc5457c0a8d02f0043d54640144ceb25fc5457c0dc1f39e345d546407e58ca8dfd5457c0b9a57ad745d54640",-93.32793143,45.66615058)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0,U1,V0,V1,0,EAVE); s.roof_gable(U0,U1,V0,V1,EAVE,TOTAL,axis='v',over=0.35)
    # STAGE2 openings/features
    Nf=((U1,V1),(U0,V1)); Sf=((U0,V0),(U1,V0)); Ef=((U1,V0),(U1,V1)); Wf=((U0,V1),(U0,V0))
    s.win(Nf,0.5,1.55,0.35,2.9,'gothic')
    for f in (Ef,Wf):
     for t in (0.25,0.5,0.75): s.win(f,t,0.85,1.25,3.25,'gothic')
    for t in (0.3,0.7): s.win(Sf,t,0.85,1.25,3.25,'gothic')
    # STAGE3 materials/refinement
    s.chimney(0,0,5.9,7.5,0.6)
    s.steps(Nf,0.5,w=2.0,top=0.5,n=3)
    s.band(U0,U1,V0,V1,3.6,3.9,mat='trim',off=0.06)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.9m/total 6.6m from nomination form, photo proportion and footprint scale.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
