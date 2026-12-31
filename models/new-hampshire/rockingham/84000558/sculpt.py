#!/usr/bin/env python3
"""Unitarian Church (84000558), Exeter Rd., Hampton Falls.
Evidence: NPS nomination Section 7 read + Photos PDF viewed. Rectangular 39x49ft 1-story white wood church, granite foundation, clapboard sides/rear flushboard west front, 3 tall 20/20 sash with black shutters each side, pilasters, 11ft apse projecting 4ft rear with shed roof, west facade two free-standing 13'8in columns supporting pediment/full entablature, recessed porch 4 full-width steps, two doorways flanking center 9/9 window with shutters. Photo 1 viewed.
MATCH: Chosen named 'First Congregational Society Unitarian Church' a14f34b8 dist24.2m 196.9m2; footprint 12.8x15.6m = 42x51ft vs text 39x49ft incl porch. Assumptive identity_held (<=25m + name + dimensions converge).
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 17.4deg.
No procedural generator; explicit dimensions from evidence above."""
import sys
from pathlib import Path
REF="84000558"; NAME="Unitarian Church"; GERS="a14f34b8-f58b-4f25-bbb1-2bb69a4be65c"
ANG=17.4; EAVE=6.1; TOTAL=10.0
WALL=[0.94, 0.93, 0.89, 1]; ROOF=[0.45, 0.43, 0.41, 1]; ACCENT=[0.18, 0.2, 0.2, 1]; TEXTURE="clapboard"
ANCHOR=(-70.88974616,42.93365066)
FOOTPRINTS=[{'gersId': 'a14f34b8-f58b-4f25-bbb1-2bb69a4be65c', 'version': 2, 'outline': [[-70.8898382, 42.9336779], [-70.8897905, 42.9335676], [-70.8896081, 42.9336098], [-70.8896558, 42.9337201], [-70.8898382, 42.9336779]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000d1eeeb1bf3b851c0bdbfe6c182774540a872da53f2b851c0784da3247f7745406ef0cf56efb851c0d01ca38680774540976ce11ef0b851c0168fe62384774540d1eeeb1bf3b851c0bdbfe6c182774540",-70.88974616,42.93365066)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)

    s.walls(-4.4,9.4,-7.7,5.1,0,EAVE)  # nave, west front u=-4.4, portico to u=-6.3
    s.roof_gable(-6.3,9.4,-7.7,5.1,EAVE,TOTAL,axis='u',over=0.3)
    s.walls(9.4,10.6,-3.2,0.6,0,4.2)  # rear apse (text; slightly beyond footprint, flagged)
    s.roof_shed_u(9.4,10.6,-3.2,0.6,5.0,4.2,over=0.2)
#STAGE2
    for seg in [((-4.4,-7.7),(9.4,-7.7)),((9.4,5.1),(-4.4,5.1))]:
        for t in (0.22,0.5,0.78): s.win(seg,t,1.15,1.7,5.0,'rect')
    F=((-4.4,5.1),(-4.4,-7.7))  # west front, t from north
    s.win(F,0.28,1.15,0.5,3.3,'door'); s.win(F,0.72,1.15,0.5,3.3,'door')
    s.win(F,0.5,0.85,2.6,4.9,'rect')
    s.win(((9.4,-7.7),(9.4,5.1)),0.5,1.0,2.0,4.4,'rect')
#STAGE3
    for v in (-6.9,-1.3,4.3): s.column(-6.0,v,0.5,4.7,0.38)  # free-standing columns (2 + corner pilaster line)
    s.box(-6.45,-4.3,-7.85,5.25,4.7,5.45,mat='trim')  # entablature
    s.band(-4.4,9.4,-7.7,5.1,5.45,EAVE,mat='trim',off=0.1)
    s.box(-6.5,-4.3,-7.9,5.3,0,0.5,mat='trim')  # porch platform/steps base
    for seg,t in [(((-4.4,-7.7),(9.4,-7.7)),0.22),(((-4.4,-7.7),(9.4,-7.7)),0.5),(((-4.4,-7.7),(9.4,-7.7)),0.78)]:
        u=-4.4+t*13.8
        s.box(u-1.05,u-0.62,-7.85,-7.68,1.7,5.0,mat='accent'); s.box(u+0.62,u+1.05,-7.85,-7.68,1.7,5.0,mat='accent')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.1m/total 10.0m from nomination form, story count and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
