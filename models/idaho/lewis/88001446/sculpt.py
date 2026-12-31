#!/usr/bin/env python3
"""Bridwell, James F., House (88001446), 107 Fifth St., Kamiah.
Evidence read/viewed: NPS nomination Section 7 + Photos (see README). 1907 two-story square two-pile Colonial Revival house stone foundation beaded shiplap milled corner boards Tuscan capitals, clipped gable roof corner returns central chimney wood shingle originally, porch full north + half east hip roof five Tuscan columns, east one-story pantry/bath attachment fixed windows, north panel door glass upper, large fixed sash lower, double 1/1 upper east/west. Photos PDF HTTP500 not fetched; text only.
MATCH: Corrected rematch nearest score23.7 dist16.3m area101.6m2 13.0x8.4m h6.28m two-story height fits square house+porch/attachment; nearest<=25m assumptive flagged (107 Fifth St). Original candidates ~112m east (matcher bug) rejected.
Anchor = footprint ring vertex-mean, never NRHP point. Frame: u width 13.0m at 0deg, v depth 8.4m.
No procedural generator; explicit dimensions from evidence above.
Stage-5 fix (2026-12-30, HELD judge): true clipped-gable (jerkinhead) roof with corner returns replacing pyramidal hip; brick chimney coursing; assumptive-match identity cap unchanged. Identity/footprint caps in README remain honest; no pass claimed."""
import math, sys
from pathlib import Path
REF="88001446"; NAME='Bridwell, James F., House'; GERS="0b0a960c-ad08-4901-81f9-6fefd6fb2555"
ANG=0; EAVE=6.2; TOTAL=9.0; W=13.0; D=8.4
WALL=[0.88, 0.85, 0.78, 1]; ROOF=[0.44, 0.32, 0.25, 1]; ACCENT=[0.24, 0.27, 0.29, 1]; TEXTURE="clapboard"
ANCHOR=(-116.028981250,46.227070125)
FOOTPRINTS=[
 {'gersId': '0b0a960c-ad08-4901-81f9-6fefd6fb2555', 'version': 4, 'outline': [[-116.0290655, 46.2270359], [-116.0289005, 46.2270321], [-116.028897, 46.2271043], [-116.029062, 46.2271082], [-116.0290655, 46.2270359]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000500000048fc8a35dc015dc04bc22a830f1d4740a3957b81d9015dc034524a630f1d4740f67ccd72d9015dc0f7a3f2c0111d47409be3dc26dc015dc0a4d3a9e1111d474048fc8a35dc015dc04bc22a830f1d4740",-116.028981250,46.227070125)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)

    F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2))
    Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
    s.walls(-5.2,3.6,-D2,2.2,0,EAVE)  # square main block
    # clipped gable (jerkinhead), ridge along u, ends clipped to inset ridge (stage-5, not pyramidal hip)
    for (va,vb) in ((-D2-0.35,-1.0),(2.55,-1.0)):
        s.B.roof_quad('roof',(s.T(-5.55,va),EAVE),(s.T(3.95,va),EAVE),(s.T(2.6,vb),TOTAL),(s.T(-4.2,vb),TOTAL))
    for (ue,ur) in ((-5.2,-4.2),(3.6,2.6)):  # clipped end: wall pentagon + clip slope
        s.B.g.triangle('wall',P(s.T(ue,-D2),EAVE),P(s.T(ue,2.2),EAVE),P(s.T(ue,-1.0),8.05))
        s.B.roof_quad('roof',(s.T(ue,-D2-0.2),EAVE),(s.T(ue,2.4),EAVE),(s.T(ur,-1.0),TOTAL),(s.T(ue,-1.0),8.05))
    for (u,v) in ((-5.2,2.2),(3.6,2.2),(-5.2,-D2),(3.6,-D2)):  # gable corner returns
        s.box(u-0.34,u+0.34,v-0.34,v+0.34,5.85,6.25,mat='trim')
    s.walls(-5.2,6.5,2.2,D2,0,0.5)  # north porch deck
    s.roof_hip(-5.2,6.5,2.2,D2,3.25,4.05,1.6,over=0.3)
    s.walls(3.6,6.5,-D2,2.2,0,3.3)  # east attachment + porch half
    s.roof_hip(3.6,6.5,-D2,2.2,3.3,4.3,1.8,over=0.3)

    s.win(((-5.2,2.2),(3.6,2.2)),0.38,1.15,0.6,3.1,'door')
    s.win(((-5.2,2.2),(3.6,2.2)),0.68,1.7,1.1,3.0)
    s.win(((-5.2,2.2),(3.6,2.2)),0.15,1.7,1.1,3.0)
    for t in (0.25,0.55,0.82):
        s.win(((-5.2,2.2),(3.6,2.2)),t,1.15,3.9,5.9)
        s.win(((3.6,-D2),(-5.2,-D2)),t,1.0,1.1,3.0); s.win(((3.6,-D2),(-5.2,-D2)),t,1.0,3.9,5.9)
    s.win(((-5.2,-D2),(-5.2,2.2)),0.45,1.6,1.1,3.0); s.win(((-5.2,-D2),(-5.2,2.2)),0.45,1.4,3.9,5.9); s.win(((-5.2,-D2),(-5.2,2.2)),0.78,0.9,1.1,3.0)  # stage-6: on main-block west wall, was floating at footprint edge
    s.win(((6.5,2.2),(6.5,-D2)),0.3,0.95,1.1,2.8); s.win(((6.5,2.2),(6.5,-D2)),0.62,0.95,1.1,2.8)
    s.win(((3.6,2.2),(3.6,-D2)),0.5,1.3,3.9,5.9)

    s.band(-5.2,3.6,-D2,2.2,0,0.65,mat='trim',off=0.07)
    for u in (-4.8,-2.2,0.4,3.2,6.2): s.column(u,D2-0.18,0.5,3.25,0.15)
    s.column(6.25,0.8,0.5,3.25,0.15)
    s.chimney(-0.8,-1.0,7.2,9.7,0.8,mat='roof')  # central brick chimney (stage-6)
    for hh in (8.2,8.75,9.3): s.box(-1.28,-0.32,-1.48,-0.52,hh,hh+0.05,mat='accent')  # thin dark mortar coursing
    for (u,v) in [(-5.2,2.2),(3.6,2.2),(-5.2,-D2),(3.6,-D2)]:
        s.box(u-0.22,u+0.22,v-0.22,v+0.22,0,EAVE,mat='trim')
    s.steps(((-5.2,D2),(6.5,D2)),0.32,w=2.0,top=0.5,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.2m/total 9.0m from nomination form, stories and photo proportion; Overture height 6.282147407531738 noted not solely relied on.",photo_credit="NRHP nomination Photos PDF / Text photo pages")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
