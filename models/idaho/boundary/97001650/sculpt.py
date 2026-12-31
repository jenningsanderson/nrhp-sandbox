#!/usr/bin/env python3
"""Soderling, Russell and Pearl, House (97001650), 217 W. Madison St., Bonners Ferry.
Evidence read/viewed: NPS nomination Section 7 + Photos (see README). One-story Minimal Traditional frame house south side W Madison, clapboard, steeply pitched cross-gabled asphalt roof, two full-height gabled ells + large front gable irregular T plan, smaller side-gable east garage wing, small front-gable entry vestibule, 3/1 sash singly/pairs, oriel east, bulls-eye window east of entry, gabled entry hood, large river-rock chimney center primary elevation, molded cornice gable returns. Photo 1 viewed from north.
MATCH: Corrected rematch score34.3 dist5.7m area173.0m2 9.9x17.5m margin over 12.4m candidate. Original candidates ~112m east rejected (matcher bug).
Anchor = footprint ring vertex-mean, never NRHP point. Frame: u width 9.9m at 0deg, v depth 17.5m.
No procedural generator; explicit dimensions from evidence above.
Stage-5 fix (2026-12-30, HELD judge): bull's-eye seated on vestibule wall, river-rock chimney as light coursed stone, stronger oriel, per-mass foundation, regular 3/1 sash. Identity/footprint caps in README remain honest; no pass claimed."""
import math, sys
from pathlib import Path
REF="97001650"; NAME='Soderling, Russell and Pearl, House'; GERS="44c41335-1d5a-4bc9-8c38-7ef0217cfdab"
ANG=0; EAVE=3.2; TOTAL=6.8; W=9.9; D=17.5
WALL=[0.86, 0.84, 0.78, 1]; ROOF=[0.34, 0.31, 0.29, 1]; ACCENT=[0.24, 0.27, 0.29, 1]; TEXTURE="clapboard"
ANCHOR=(-116.318843950,48.691136550)
FOOTPRINTS=[
 {'gersId': '44c41335-1d5a-4bc9-8c38-7ef0217cfdab', 'version': 2, 'outline': [[-116.3187745, 48.691215], [-116.3189087, 48.6912167], [-116.3189134, 48.6910581], [-116.3187792, 48.6910564], [-116.3187745, 48.691215]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000001f1329cd66145dc098c0adbb795848403b3a090069145dc07a79f0c97958484065d0bf1369145dc0659181977458484048a9dfe066145dc083d83e89745848401f1329cd66145dc098c0adbb79584840",-116.318843950,48.691136550)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)

    F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2))
    Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
    s.walls(-W2,1.8,-D2,3.5,0,EAVE)  # main body
    s.roof_gable(-W2,1.8,-D2,3.5,EAVE,TOTAL,axis='v',over=0.4)
    s.walls(-3.6,1.8,3.5,D2,0,EAVE)  # large front gable ell
    s.roof_gable(-3.6,1.8,3.5,D2,EAVE,TOTAL-0.6,axis='v',over=0.32)  # stage-6: subordinate front-gable ridge, calmer intersections
    s.walls(1.8,W2,-3.5,6.5,0,2.9)  # east former-garage wing
    s.roof_gable(1.8,W2,-3.5,6.5,2.9,4.7,axis='v',over=0.3)  # garage wing demoted (stage-6)
    s.walls(1.8,4.2,6.5,D2,0,2.9)  # entry vestibule
    s.roof_gable(1.8,4.2,6.5,D2,2.9,4.5,axis='v',over=0.3)

    # stage-6: removed wide front sash overlapping the paired 3/1 below
    s.win(((1.8,D2),(4.2,D2)),0.5,1.05,0.35,2.55,'door')
    s.win(((1.8,D2),(4.2,D2)),0.82,0.58,1.55,2.15,'disc')  # bull's-eye on vestibule front, east of entry (not floating)
    for cv in (-6.5,-2.5,1.5): s.win(((-W2,-D2),(-W2,3.5)),(cv+D2)/(D2+3.5),0.85,1.0,2.7)  # 3/1 on actual main-body wall (stage-6: was floating past ell)
    for cv in (-1.5,5.2): s.win(((W2,6.5),(W2,-3.5)),(6.5-cv)/10.0,0.85,1.0,2.6)  # garage-wing sash on its own wall
    for cu in (-2.9,0.9): s.win(((-3.6,D2),(1.8,D2)),(cu+3.6)/5.4,0.8,1.0,2.7)
    s.win(Bk,0.3,0.9,1.0,2.7); s.win(Bk,0.65,1.0,0.35,2.5,'door')
    s.walls(W2,W2+0.68,1.0,3.4,0.85,2.95)  # oriel east, deeper with brackets
    s.roof_hip(W2,W2+0.68,1.0,3.4,2.95,3.7,0.7,over=0.12)
    for cv in (1.55,2.2,2.85): s.win(((W2+0.68,3.4),(W2+0.68,1.0)),(3.4-cv)/2.4,0.55,1.15,2.65)
    for cv in (1.3,2.2,3.1): s.box(W2,W2+0.62,cv-0.1,cv+0.1,0.35,0.88,mat='trim')
    s.win(((-3.6,D2),(1.8,D2)),0.5,0.7,3.9,5.2)

    s.band(-W2,1.8,-D2,3.5,0,0.55,mat='trim',off=0.06)  # foundation per T-plan mass, no oversize slab
    s.band(-3.6,1.8,3.5,D2,0,0.55,mat='trim',off=0.06)
    s.band(1.8,W2,-3.5,6.5,0,0.5,mat='trim',off=0.06)
    s.chimney(-0.9,8.35,0,7.3,1.25,mat='trim')  # river-rock chimney: light stone mass
    for hh in (0.9,1.7,2.5,3.3,4.1,4.9,5.7,6.5):  # irregular rock coursing
        s.box(-1.58,-0.22,7.68,9.02,hh,hh+0.13,mat='accent')
    s.roof_gable(1.9,4.1,D2-0.2,D2+0.75,2.95,3.85,axis='v',over=0.15)  # entry hood
    s.steps(((1.8,D2),(4.2,D2)),0.5,w=1.7,top=0.35,n=2)
    s.band(-3.6,1.8,3.5,D2,2.95,3.25,mat='trim',off=0.07)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.2m/total 6.8m from nomination form, stories and photo proportion; Overture height 4.309689998626709 noted not solely relied on.",photo_credit="NRHP nomination Photos PDF / Text photo pages")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
