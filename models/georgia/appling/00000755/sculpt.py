#!/usr/bin/env python3
"""United States Post Office--Baxley, Georgia (00000755), 124 Tippins St., Baxley.
Evidence: 1935-36 one-story Colonial Revival brick post office, flat roof with brick parapet, white marble coping/beltcourse, five-bay main facade with four large 12/12 sash, central double door flanked by fluted pilasters under broken pediment inscribed Baxley Ga., seven granite steps, six-bay sides, rear mailing platform/vestibule and tall exterior brick chimney west/rear. Photos 1-2 viewed (front and corner).
MATCH: Chosen nearest candidate score 28.5, dist 11.5m, area 348.8m2; assumptive <=25m rule, identity_held. Rejected named 'Baxley Post Office' candidate 37.2m/1401.7m2 as the later larger facility south, and courthouse/church neighbours. Outline notch + rear central projection match mailing vestibule/platform. Anchor = footprint ring vertex-mean, never NRHP point [-82.34986173099998, 31.778236720000052].
Frame: u at -21.2deg (front-facade direction), v depth; main rect u -8.5..8.5, v -14.5..3.0 m from outline.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="00000755"; NAME='United States Post Office--Baxley, Georgia'; GERS="a65977dc-b9c6-46d3-b154-b022d217bc06"
ANG=-21.2; EAVE=5.2; TOTAL=7.6
WALL=[0.55, 0.3, 0.24, 1]; ROOF=[0.35, 0.33, 0.32, 1]; ACCENT=[0.85, 0.83, 0.78, 1]; TEXTURE="brick"
ANCHOR=(-82.35005775,31.77830390)
FOOTPRINTS=[{'gersId': 'a65977dc-b9c6-46d3-b154-b022d217bc06', 'version': 2, 'outline': [[-82.350197, 31.7782091], [-82.3500309, 31.7781539], [-82.3499641, 31.7782991], [-82.3500002, 31.7783111], [-82.3499776, 31.7783603], [-82.3500719, 31.7783916], [-82.3500923, 31.7783471], [-82.350128, 31.778359], [-82.350197, 31.7782091]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000118aada0699654c019f329b638c73f40b90501e8669654c03ec10f1835c73f408a11d3cf659654c099011d9c3ec73f40fb253d67669654c0219d70653fc73f4049957208669654c03701e19e42c73f40e96ff893679654c02a7b01ac44c73f4036c588e9679654c0bb6f6bc141c73f407d5a457f689654c0198c118942c73f40118aada0699654c019f329b638c73f40",-82.35005775,31.77830390)
T,_th=uv_transform(ANG)
F=((-8.5, -14.5), (8.5, -14.5)); Bk=((8.5, 3.0), (-8.5, 3.0)); Lf=((-8.5, -14.5), (-8.5, 3.0)); Rt=((8.5, 3.0), (8.5, -14.5))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-8.5,8.5,-14.5,3.0,0,EAVE); s.box(-8.3,8.3,-14.3,2.8,EAVE,5.38,mat='roof')  # flat roof (stage-5)
    s.walls(-4.8,4.8,3.0,8.6,0,4.2); s.box(-4.8,4.8,3.0,8.6,4.2,4.45,mat='roof')
    # Stage 2: openings/features
    for t in (0.12,0.31,0.69,0.88): s.win(F,t,1.65,1.1,4.0)
    s.win(F,0.5,1.8,0.7,3.4,'door')
    for t in (0.10,0.26,0.42,0.58,0.74,0.90): s.win(Lf,t,1.3,1.1,4.0); s.win(Rt,t,1.3,1.1,4.0)  # regular six-bay sides
    s.win(Bk,0.3,2.6,0.4,3.2,'door'); s.win(Bk,0.72,1.2,1.2,3.6)
    # Stage 3: materials/refinement
    s.band(-8.5,8.5,-14.5,3.0,4.55,4.85,mat='trim',off=0.09)  # marble beltcourse
    s.band(-8.5,8.5,-14.5,3.0,5.2,5.78,mat='wall',off=0.04); s.band(-8.5,8.5,-14.5,3.0,5.78,5.94,mat='trim',off=0.12)  # brick parapet + white coping
    for u in (-1.55,1.55): s.box(u-0.22,u+0.22,-14.72,-14.42,0.7,3.6,mat='trim')  # fluted pilasters (plain approx.)
    s.box(-1.9,1.9,-15.05,-14.45,3.55,4.15,mat='trim'); s.box(-1.9,-0.25,-15.05,-14.45,4.15,4.75,mat='trim'); s.box(0.25,1.9,-15.05,-14.45,4.15,4.75,mat='trim')
    s.column(-1.35,-14.85,0.7,3.55,0.16); s.column(1.35,-14.85,0.7,3.55,0.16)
    s.steps(F,0.5,w=3.0,top=0.7,n=5); s.chimney(-6.8,5.5,4.0,7.6,0.9)
    s.box(-4.8,4.8,8.6,10.4,3.2,3.45,mat='roof')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.2m/total 7.6m from nomination form, photo proportion and footprint height 4.934009075164795; see README.",photo_credit="NRHP nomination Photos PDF" if "00000755" not in ("80000965","80000984") else "NRHP nomination Text PDF (photos not digitized)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
