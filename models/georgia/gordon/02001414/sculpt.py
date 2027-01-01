#!/usr/bin/env python3
"""Taylor, William, House (02001414), 3032 Battlefield Parkway, Resaca.
Evidence: c.1913 one-and-half-story frame central-hall house, side-gable main roof + rear ell gable, raised-seam metal roof, weatherboard, brick pier foundation, two interior brick chimneys in main block + one in ell, symmetrical three-bay front with three gabled dormers, front wrap-around porch, mixed 1/1,2/2,6/6,9/9 double-hung sash. Photos 1-2 viewed (front/side, porch, dormers).
MATCH: Chosen nearest score 30.1, dist 9.9m, area 72.9m2; assumptive <=25m, identity_held. Rectangle 9.0x8.0m fits main block only; porch/ell excluded from ML footprint and modelled projecting, flagged. Anchor = footprint ring vertex-mean, never NRHP point [-84.94326350499995, 34.58149020900004].
Frame: u at -67.6deg (front-facade direction), v depth; main rect u -4.5..4.5, v -4..4 m from outline.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="02001414"; NAME='Taylor, William, House'; GERS="6e6bf292-9b1e-4644-a99f-c3664bf0b53a"
ANG=-67.6; EAVE=3.7; TOTAL=7.6
WALL=[0.9, 0.88, 0.82, 1]; ROOF=[0.55, 0.57, 0.58, 1]; ACCENT=[0.3, 0.32, 0.34, 1]; TEXTURE="wood"
ANCHOR=(-84.94334245,34.58136297)
FOOTPRINTS=[{'gersId': '6e6bf292-9b1e-4644-a99f-c3664bf0b53a', 'version': 4, 'outline': [[-84.943402, 34.5813871], [-84.9433643, 34.5813114], [-84.9432829, 34.5813389], [-84.9433206, 34.5814145], [-84.943402, 34.5813871]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000c93ec8b2603c55c07c687ae46a4a4140b12da814603c55c05fe57569684a414011983dbf5e3c55c041b22550694a414029a95d5d5f3c55c0c97553ca6b4a4140c93ec8b2603c55c07c687ae46a4a4140",-84.94334245,34.58136297)
T,_th=uv_transform(ANG)
F=((-4.5, 4), (4.5, 4)); Bk=((4.5, -4), (-4.5, -4)); Lf=((-4.5, -4), (-4.5, 4)); Rt=((4.5, 4), (4.5, -4))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-4.5,4.5,-4,4,0,EAVE); s.roof_gable(-4.5,4.5,-4,4,EAVE,6.65,axis='u',over=0.35)  # reduced roof bulk (stage-5)
    s.walls(-2.6,1.8,-8.3,-4,0,3.3); s.roof_gable(-2.6,1.8,-8.3,-4,3.3,5.45,axis='v',over=0.3)  # ell pulled in
    # Stage 2: openings/features
    s.win(F,0.5,1.25,0.45,2.85,'door'); s.win(F,0.18,1.05,1.05,2.9); s.win(F,0.82,1.05,1.05,2.9)
    for t in (0.3,0.7): s.win(Lf,t,1.0,1.05,2.9); s.win(Rt,t,1.0,1.05,2.9); s.win(Bk,t,1.0,1.05,2.9)
    # Stage 3: materials/refinement
    s.box(-4.7,5.55,4.0,5.65,2.85,3.10,mat='roof'); s.box(4.5,5.55,-3.5,5.65,2.85,3.10,mat='roof')  # porch pulled toward main block
    for u in (-4.3,-1.5,1.5,4.3,5.3): s.column(u,5.4,0.4,2.85,0.11)
    for v in (-2.5,0.5,3.5): s.column(5.3,v,0.4,2.85,0.11)
    s.rail(((-4.5,5.45),(5.35,5.45)),0.5,1.25,n=12)
    for u in (-2.8,0.0,2.8): s.dormer(u,3.9,'N',3.95,w=1.4,h=1.6,depth=1.65)  # three clear gabled dormers
    s.chimney(-3.4,0,5.7,7.6,0.65); s.chimney(3.4,0,5.7,7.6,0.65); s.chimney(-0.4,-6.8,4.7,6.3,0.6)
    s.steps(F,0.5,w=2.2,top=0.45,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.7m/total 7.6m from nomination form, photo proportion and footprint height 3.423227071762085; see README.",photo_credit="NRHP nomination Photos PDF" if "02001414" not in ("80000965","80000984") else "NRHP nomination Text PDF (photos not digitized)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
