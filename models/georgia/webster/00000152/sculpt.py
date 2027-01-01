#!/usr/bin/env python3
"""Webster County Jails (00000152), Unnamed city street at the jct. of Cass St. and Old Post Office Rd., Preston.
Evidence: Old Webster County Jail c.1856: one-story rectangular hand-hewn log building, weatherboard siding, raised-seam metal gable roof, single doors on north gable side and west lateral side (thick wood, iron bars), two barred window openings on lateral sides plus small barred window near west door, brick pier foundation, brick steps. Photo 1 viewed (old jail left, new jail right). c.1910 two-story brick New Jail is second contributing building, NOT modelled (matched footprint is Old Jail).
MATCH: score90 point-in-footprint area47.9m2 (7.4x6.6m); second candidate 91m2 at 5.5m is New Jail, flagged not modelled; complex identity noted. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0deg, footprint u -3.7..3.7m v -3.3..3.3m.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="00000152"; NAME='Webster County Jails'; GERS="3cf94b8c-833f-4d9c-b530-3e8d5b05e001"
ANG=0; EAVE=3.2; TOTAL=5.1; W=7.4; D=6.6
U0=-3.71; U1=3.71; V0=-3.32; V1=3.32
WALL=[0.42, 0.34, 0.26, 1]; ROOF=[0.55, 0.56, 0.57, 1]; ACCENT=[0.18, 0.16, 0.14, 1]; TEXTURE="clapboard"
ANCHOR=(-84.53578405,32.06672210)
FOOTPRINTS=[
 {'gersId': '3cf94b8c-833f-4d9c-b530-3e8d5b05e001', 'version': 4, 'outline': [[-84.5358224, 32.0666921], [-84.5357447, 32.066693], [-84.5357457, 32.0667521], [-84.5358234, 32.0667512], [-84.5358224, 32.0666921]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000b61d09ea4a2255c06633e25d89084040576023a4492255c0a2ef6e6589084040401e55a8492255c03c3833558b0840409edb3aee4a2255c0007ca64d8b084040b61d09ea4a2255c06633e25d89084040",-84.53578405,32.06672210)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: one-story log/weatherboard block, metal gable
    s.walls(-3.6,3.6,-3.2,3.2,0.45,3.2); s.roof_gable(-3.6,3.6,-3.2,3.2,3.2,5.1,axis='v',over=0.4)
    s.box(-3.75,3.75,-3.35,3.35,0,0.45,mat='accent')
    # Stage 2: doors north + west, barred lateral windows
    N=((-3.6,3.2),(3.6,3.2)); W=((-3.6,3.2),(-3.6,-3.2)); E=((3.6,-3.2),(3.6,3.2)); S=((3.6,-3.2),(-3.6,-3.2))
    s.win(N,0.5,1.05,0.45,2.65,'door'); s.win(W,0.72,1.05,0.45,2.65,'door')
    for t in (0.3,0.7): s.win(E,t,0.85,1.25,2.55); s.win(W,t-0.12,0.85,1.25,2.55)
    s.win(W,0.88,0.55,1.65,2.35); s.win(S,0.5,0.85,1.25,2.55)
    # Stage 3: bars, piers, steps
    for u in (-3.78,3.78):
        for v in (-1.3,1.3):
            for dv in (-0.28,0,0.28): s.box(u-0.035,u+0.035,v+dv-0.035,v+dv+0.035,1.25,2.55,mat='accent')
    for u in (-3.2,0,3.2):
        s.box(u-0.35,u+0.35,2.9,3.45,0,0.5,mat='wall'); s.box(u-0.35,u+0.35,-3.45,-2.9,0,0.5,mat='wall')
    s.steps(N,0.5,w=1.6,top=0.45,n=2); s.steps(W,0.72,w=1.6,top=0.45,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.2m/total 5.1m from nomination form, photo proportion and footprint scale; Overture ML height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
