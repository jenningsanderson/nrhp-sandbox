#!/usr/bin/env python3
"""St. John's Lutheran Church (80002072), Co. Hwy. 5, Isanti, Minnesota.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (see README for text-only/not-digitized labels). 1882 one-story frame Greek Revival church, white clapboard, shingled gable roof, chimney at south end, gable returns, small central gable-end doorway (modelled west per footprint long axis; nomination says north facade/east-west sides, footprint is EW-long — orientation discrepancy flagged) with steps, round 1882 plaque in north gable, three evenly spaced segmental-arch windows each east/west side with closed wooden shutters (photo).
MATCH: score 37.7 dist 2.3m, margin 17.9; 7.5x14.8m fits small church, rejecting larger 247.8m2 building 20.2m north. Identity confident. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u east width 14.8m, v north depth 7.5m, rooted in Overture footprint bbox 14.8x7.5m.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="80002072"; NAME="St. John's Lutheran Church"; GERS="a54635f5-8acb-4a73-9fce-058a87fe3c4b"
ANG=0.0; EAVE=3.6; TOTAL=5.8; W=14.83; D=7.46
U0=-7.42; U1=7.42; V0=-3.73; V1=3.73
WALL=[0.92, 0.9, 0.84, 1]; ROOF=[0.42, 0.38, 0.34, 1]; ACCENT=[0.18, 0.2, 0.24, 1]; TEXTURE="clapboard"
ANCHOR=(-93.28742575,45.49970985)
FOOTPRINTS=[
 {'gersId': 'a54635f5-8acb-4a73-9fce-058a87fe3c4b', 'version': 4, 'outline': [[-93.2875183, 45.4996761], [-93.2873307, 45.4996797], [-93.2873332, 45.4997436], [-93.2875208, 45.49974], [-93.2875183, 45.4996761]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000019e027b3665257c0e20bee62f5bf4640c1e84da0635257c0d0fc2081f5bf46408643caaa635257c052312999f7bf4640dd3aa4bd665257c06440f67af7bf464019e027b3665257c0e20bee62f5bf4640",-93.28742575,45.49970985)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(U0,U1,V0,V1,0,EAVE); s.roof_gable(U0,U1,V0,V1,EAVE,TOTAL,axis='u',over=0.35)
    # STAGE2 openings/features
    Wf=((U0,V1),(U0,V0)); Nf=((U1,V1),(U0,V1)); Sf=((U0,V0),(U1,V0))
    s.win(Wf,0.5,1.05,0.25,2.45,'door')
    for f in (Nf,Sf):
     for t in (0.25,0.5,0.75): s.win(f,t,0.95,1.15,2.85,'arch')
    # STAGE3 materials/refinement
    s.win(Wf,0.5,0.65,4.15,4.8,'disc')
    s.chimney(U1-0.8,0,4.6,6.4,0.6)
    s.steps(Wf,0.5,w=1.5,top=0.3,n=2)
    s.band(U0,U1,V0,V1,3.35,3.6,mat='trim',off=0.07)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.6m/total 5.8m from nomination form, photo proportion and footprint scale.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
