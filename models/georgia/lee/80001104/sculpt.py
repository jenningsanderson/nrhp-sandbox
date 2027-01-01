#!/usr/bin/env python3
"""Lee County Courthouse (80001104), Courthouse Sq., Leesburg.
Evidence: 1917-18 Neoclassical brick courthouse, stone trim, Doric tetrastyle projecting entrance, brick quoins on entrance/end pavilions, emphasized keystones on 2nd-floor windows, bracketed entablature+cartouche over entry, small square domed clock tower in three stages center of hipped roof (clocks 2nd stage, pediment, coupled pilasters), cross plan, rear annex/additions. Photos PDF NOT digitized - text-only.
MATCH: chosen GERS afd7b456-de9d-47f9-bc9f-d2c35dfacca7 v2, score 79.6, dist 0.4m, area 1136.7m2. Margin 62.4 over next candidate; evidence ['dist 0.4m', "name-sim 1.00 'Lee County Courthouse'", 'house-number in building name']; name=Lee County Courthouse.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u=37.1m at 18.8deg, v=30.6m, front +v.
No procedural generator; explicit dimensions/features from evidence above. Gaps: Text-only; footprint includes rear annex so main rectangle scaled to footprint area; tower height from text proportion."""
import math, sys
from pathlib import Path
REF="80001104"; NAME="Lee County Courthouse"; GERS="afd7b456-de9d-47f9-bc9f-d2c35dfacca7"
ANG=18.83; EAVE=7.6; TOTAL=14.5; W=37.14; D=30.61
WALL=[0.58, 0.36, 0.3, 1]; ROOF=[0.38, 0.4, 0.42, 1]; ACCENT=[0.2, 0.24, 0.28, 1]; TEXTURE="brick"
ANCHOR=(-84.17085857,31.73268136)
FOOTPRINTS=[{'gersId': 'afd7b456-de9d-47f9-bc9f-d2c35dfacca7', 'version': 2, 'outline': [[-84.170914, 31.732868], [-84.171185, 31.732789], [-84.171073, 31.73251], [-84.170897, 31.732561], [-84.170908, 31.732589], [-84.17084, 31.732609], [-84.170825, 31.732573], [-84.170712, 31.732606], [-84.170723, 31.732634], [-84.170674, 31.732648], [-84.170728, 31.732781], [-84.170815, 31.732755], [-84.170839, 31.732815], [-84.170887, 31.732801], [-84.170914, 31.732868]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000f0000006d1b4641f00a55c0f148bc3c9dbb3f403524eeb1f40a55c059de550f98bb3f40a20e2bdcf20a55c033fe7dc685bb3f40027ff8f9ef0a55c03753211e89bb3f40fca71b28f00a55c0cb68e4f38abb3f405036e50aef0a55c059c16f438cbb3f40b515fbcbee0a55c0bfee74e789bb3f40394206f2ec0a55c077da1a118cbb3f40336b2920ed0a55c00bf0dde68dbb3f40c311a452ec0a55c0d57abfd18ebb3f40bc202235ed0a55c053211e8997bb3f40a4aa09a2ee0a55c001fbe8d495bb3f406878b306ef0a55c0ab048bc399bb3f40f01307d0ef0a55c0e179a9d898bb3f406d1b4641f00a55c0f148bc3c9dbb3f40",-84.17085857,31.73268136)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    # Stage 5 fix: main block inset from footprint (rear annex separate, pavilions flush not added outside)
    s.walls(-W2,W2,-D2*0.82,D2,0,EAVE); s.roof_hip(-W2,W2,-D2*0.82,D2,EAVE,10.2,4.5,over=0.5)
    s.walls(-4.6,4.6,D2,D2+2.2,0,EAVE); s.walls(-W*0.28,W*0.28,-D2,-D2*0.82,0,EAVE*0.72)
    # Stage 2: openings/features
    for t in (0.08,0.20,0.32,0.68,0.80,0.92):  # rect 2nd floor (keystones, not arches, in text)
        s.win(F,t,1.15,1.2,3.3); s.win(F,t,1.15,4.5,6.9)
    s.win(F,0.5,2.0,0.2,3.5,'door'); s.win(F,0.5,1.4,4.5,6.9)
    Lm=((-W2,-D2*0.82),(-W2,D2)); Rm=((W2,D2),(W2,-D2*0.82))
    for t in (0.18,0.38,0.62,0.82):
        s.win(Lm,t,1.1,1.2,3.3); s.win(Lm,t,1.1,4.5,6.9); s.win(Rm,t,1.1,1.2,3.3); s.win(Rm,t,1.1,4.5,6.9)
    s.win(((-W*0.28,-D2),(W*0.28,-D2)),0.5,1.8,0.2,3.3,'door')
    # Stage 3: materials/refinement
    for u in (-3.6,-1.2,1.2,3.6): s.column(u,D2+1.9,0.3,EAVE-0.7,0.30)
    s.box(-4.8,4.8,D2+0.2,D2+2.4,EAVE-0.7,EAVE-0.1,mat='trim'); s.pyramid(0,D2+1.3,4.8,1.1,EAVE-0.1,EAVE+1.15,mat='trim')
    s.win(((-4.8,D2+2.41),(4.8,D2+2.41)),0.5,0.85,EAVE-0.55,EAVE+0.35,'disc')  # cartouche on portico entablature
    s.box(-1.7,1.7,-1.7,1.7,9.2,11.0,mat='wall'); s.box(-1.35,1.35,-1.35,1.35,11.0,12.7,mat='trim')
    s.cyl(0,0,1.35,12.7,13.15,mat='trim'); s.cone(0,0,1.55,13.15,TOTAL,mat='roof',seg=16)  # domed cap, not pyramid
    for seg in (((-1.35,1.36),(1.35,1.36)),((1.35,-1.36),(-1.35,-1.36)),((-1.36,-1.35),(-1.36,1.35)),((1.36,1.35),(1.36,-1.35))):
        s.win(seg,0.5,0.95,11.4,12.4,'disc')  # clock faces on tower 2nd stage
    s.band(-W2,W2,-D2*0.82,D2,EAVE-0.4,EAVE,mat='trim',off=0.09); s.steps(F,0.5,w=3.4,top=0.4,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.6m/total 14.5m from stories + nomination/photo proportion; Overture height 6.283558368682861 not used as eave.",photo_credit="NRHP nomination Text/Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
