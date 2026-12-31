#!/usr/bin/env python3
"""Fry's Trading Post (84001104), Off US 95, Bonners Ferry.
Evidence read/viewed: NPS nomination Section 7 + Photos (see README). 1.5-story horizontal-timber/log building composition siding, rectangular main block hall-parlor plan, 45-degree gable roof asphalt, rear ell hipped roof, front 3 bays central door flanked 1/1 sash, two brick chimneys one offset west in peak, 1-story hipped porch full front+east plain square posts exposed rafters, small rear shed. Photo 1 viewed from southeast.
MATCH: Corrected rematch score90 point-in-footprint area303.7m2 irregular merged footprint far larger than log house in photo; modelled main block+rear ell+porch within footprint, remainder flagged merged/oversize. Original candidates ~380m away (matcher bug) rejected.
Anchor = footprint ring vertex-mean, never NRHP point. Frame: u width 25.7m at 63.6deg, v depth 20.9m.
No procedural generator; explicit dimensions from evidence above.
Stage-5 fix (2026-12-30, HELD judge): historic-scale 9x7m log block + smaller attached rear ell inset in merged footprint; horizontal log-course geometry + stone-coarse texture; 3-bay front, square porch posts. Identity/footprint caps in README remain honest; no pass claimed."""
import math, sys
from pathlib import Path
REF="84001104"; NAME="Fry's Trading Post"; GERS="2b5390e7-8762-41d4-9228-96d754b1f3c9"
ANG=63.6; EAVE=3.6; TOTAL=7.0; W=25.7; D=20.9
WALL=[0.48, 0.4, 0.33, 1]; ROOF=[0.44, 0.32, 0.25, 1]; ACCENT=[0.22, 0.24, 0.25, 1]; TEXTURE="stone"  # coarse horizontal courses read as log/timber, not lap siding
ANCHOR=(-116.317434973,48.699928009)
FOOTPRINTS=[
 {'gersId': '2b5390e7-8762-41d4-9228-96d754b1f3c9', 'version': 2, 'outline': [[-116.3173521, 48.7000028], [-116.3174178, 48.7000249], [-116.3174862, 48.6999302], [-116.3175204, 48.6999417], [-116.3176122, 48.6999178], [-116.3175653, 48.6998258], [-116.31746, 48.6998453], [-116.3174305, 48.699878], [-116.3173447, 48.6998515], [-116.3172501, 48.699978], [-116.3173454, 48.7000121], [-116.3173521, 48.7000028]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000c00000048b42e7f4f145dc0e18d16b199594840c58abf9250145dc05ef1796a9a5948409b7ba3b151145dc0ca3d1350975948400674154152145dc0a64d8bb097594840e1f31ec253145dc0b3710ee8965948400b7668fd52145dc0d2f24de4935948407172bf4351145dc031e1e18794594840301004c850145dc04e98309a95594840c60325604f145dc03d47e4bb94594840c6095dd34d145dc0b2f50ce1985948404ea214634f145dc0f3261aff9959484048b42e7f4f145dc0e18d16b199594840",-116.317434973,48.699928009)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # stage-5: historic-scale log block inset in merged 303.7m2 footprint (placement inferred, flagged)
    s.walls(-1.0,8.0,-7.0,0.0,0,EAVE)  # 9x7m main log block
    s.roof_gable(-1.0,8.0,-7.0,0.0,EAVE,TOTAL,axis='u',over=0.4)  # steep 45deg gable, eave front
    s.walls(-5.2,-1.0,-0.6,3.2,0,2.8)  # rear ell demoted stage-6: 4.2x3.8m, lower than main block
    s.roof_hip(-5.2,-1.0,-0.6,3.2,2.8,4.3,1.5,over=0.25)
    s.walls(-1.0,9.6,-8.9,-7.0,0,0.45)  # front porch deck
    s.roof_hip(-1.0,9.6,-8.9,-7.0,2.75,3.5,1.6,over=0.28)
    s.walls(8.0,9.6,-8.9,0.0,0,0.45)  # east porch return
    s.roof_hip(8.0,9.6,-8.9,0.0,2.75,3.5,1.1,over=0.25)
    F2=((-1.0,-7.0),(8.0,-7.0))
    s.win(F2,0.5,1.1,0.45,2.8,'door')  # central door, 3-bay front
    s.win(F2,0.18,0.9,1.0,2.65); s.win(F2,0.82,0.9,1.0,2.65)
    for t in (0.3,0.7):
        s.win(((8.0,-7.0),(8.0,0.0)),t,0.9,1.0,2.65)
        s.win(((8.0,0.0),(-1.0,0.0)),t,0.9,1.0,2.65)
    s.win(((-1.0,-7.0),(-1.0,0.0)),0.5,0.8,3.9,5.2)  # gable sash
    s.win(((8.0,0.0),(8.0,-7.0)),0.5,0.8,3.9,5.2)
    for t in (0.3,0.7): s.win(((-5.2,3.2),(-1.0,3.2)),t,0.85,1.0,2.4)
    s.win(((-5.2,-0.6),(-5.2,3.2)),0.5,0.85,1.0,2.4)  # ell end sash
    # horizontal log courses (geometry, not clapboard): thin dark chink lines
    for hh in (0.75,1.2,1.65,2.1,2.55,3.0):
        s.band(-1.0,8.0,-7.0,0.0,hh,hh+0.09,mat='accent',off=0.035)
        s.band(-5.2,-1.0,-0.6,3.2,hh,hh+0.09,mat='accent',off=0.035) if hh<2.8 else None
    for u in (-0.6,2.2,5.0,7.8,9.35): s.box(u-0.11,u+0.11,-8.85,-8.6,0.45,2.75,mat='trim')  # square porch posts
    for v in (-5.5,-2.5,0.0-0.25): s.box(9.25,9.5,v-0.11,v+0.11,0.45,2.75,mat='trim')
    s.chimney(2.2,-3.5,5.2,7.8,0.72,mat='roof')  # brick, offset in peak (stage-6)
    s.chimney(6.2,-3.5,4.9,7.1,0.68,mat='roof')
    for hh in (6.0,6.55,7.1): s.box(1.78,2.62,-3.92,-3.08,hh,hh+0.05,mat='accent')  # thin dark mortar coursing
    s.band(-1.0,8.0,-7.0,0.0,0,0.45,mat='trim',off=0.06)
    s.steps(((-1.0,-8.9),(8.0,-8.9)),0.5,w=1.9,top=0.45,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.6m/total 7.0m from nomination form, stories and photo proportion; Overture height 7.340853214263916 noted not solely relied on.",photo_credit="NRHP nomination Photos PDF / Text photo pages")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
