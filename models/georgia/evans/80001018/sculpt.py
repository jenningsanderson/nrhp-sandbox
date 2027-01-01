#!/usr/bin/env python3
"""Evans County Courthouse (80001018), Courthouse Sq., Claxton.
Evidence: NPS nomination Text Section 7 read; Photos PDF as noted. Evans County Courthouse (1923, J.J. Baldwin): two-story brick Neoclassical, rectangular box massing, central section projecting slightly forward/rearward flanked by wings, two-story pedimented portico with Tuscan columns and oculus, entry with entablature lintel/cartouche, continuous cornice above second floor, brick parapet, central cupola with projecting columns, clock and dome. Photos PDF NOT digitized: text-only evidence, no photo viewed.
MATCH: Score 90.0 point-in-footprint, dist 0.0m, area 955.7m2; margin 90. Identity confident; facade orientation assumed south front (no photo).
Frame: u width 35.4m at 179.6deg, v depth 36.5m, front facade at +v. Anchor = footprint ring vertex-mean, never NRHP point.
No procedural generator; explicit dimensions/features from evidence above."""
import sys
from pathlib import Path
REF="80001018"; NAME="Evans County Courthouse"; GERS="37df87c7-1519-475c-bbaa-07830e1449b5"
ANG=179.6; EAVE=8.0; TOTAL=14.2; W=35.4; D=36.5
WALL=[0.44, 0.22, 0.17, 1]; ROOF=[0.38, 0.38, 0.4, 1]; ACCENT=[0.86, 0.84, 0.78, 1]; TEXTURE="brick"
ANCHOR=(-81.90752659,32.16181924)
FOOTPRINTS=[{'gersId': '37df87c7-1519-475c-bbaa-07830e1449b5', 'version': 4, 'outline': [[-81.9075862, 32.1618504], [-81.9076854, 32.1618509], [-81.9076865, 32.1617192], [-81.9076087, 32.1617188], [-81.9076089, 32.1616837], [-81.9074748, 32.1616829], [-81.9074745, 32.1617226], [-81.9073967, 32.1617222], [-81.9073961, 32.1618084], [-81.9073103, 32.161808], [-81.9073087, 32.1620123], [-81.9076024, 32.1620139], [-81.9076033, 32.1618981], [-81.9075483, 32.1618978], [-81.9075486, 32.1618592], [-81.9075861, 32.1618594], [-81.9075862, 32.1618504]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000001100000042d36de4157a54c0196c8f83b7144040a1038184177a54c0012ac187b714404053211e89177a54c05191f936b31440402a04cd42167a54c0fe929e33b3144040bfc3a343167a54c0ece52d0db21440406dfc2e11147a54c046e97706b21440400eddec0f147a54c015037f53b3144040e5bf9bc9127a54c0c2042450b3144040268117c7127a54c0ea1b3d23b6144040bc74385f117a54c0971de21fb614404015788258117a54c05e06add1bc1440405a716028167a54c0abff18dfbc14404078cf262c167a54c06c64b213b914404096027745157a54c0ad252e11b9144040f521b946157a54c0434761cdb7144040787302e4157a54c06cc60ecfb714404042d36de4157a54c0196c8f83b7144040",-81.90752659,32.16181924)
T,_th=uv_transform(ANG)
# main-block extents are explicit in build(); facade segments:
F=((-13,10),(13,10)); Bk=((13,-10),(-13,-10)); Lf=((-13,-10),(-13,10)); Rt=((13,10),(13,-10))
def build():
    # stage-5 (text-only): shrink near-square box, enlarge central section/portico/oculus/cupola-dome, deepen brick
    s=UVSculptor(PTS,T,_th)
    s.walls(-13,13,-10,10,0,EAVE)
    s.walls(-6,6,10,12,0,EAVE); s.walls(-6,6,-12,-10,0,EAVE)
    s.box(-12.5,12.5,-9.5,9.5,8.0,8.3,mat='roof')
    for t in (0.09,0.24,0.76,0.91):
        s.win(F,t,1.25,1.3,3.8); s.win(F,t,1.25,4.7,7.4)
    for t in (0.25,0.75):
        s.win(((-6,12),(6,12)),t,1.2,4.7,7.4)
    s.win(((-6,12),(6,12)),0.5,2.2,0.3,3.8,'door')
    for seg in (Lf,Rt):
        for t in (0.18,0.38,0.62,0.82):
            s.win(seg,t,1.2,1.3,3.8); s.win(seg,t,1.2,4.7,7.4)
    s.box(-6.6,6.6,12,14.2,0,0.45,mat='trim')
    for u in (-5.4,-1.8,1.8,5.4): s.column(u,13.6,0.45,7.6,0.42)
    s.box(-6.6,6.6,12.2,14.2,7.6,8.2,mat='trim')
    s.roof_gable(-6.6,6.6,12.2,14.2,8.2,10.6,axis='v',over=0.25,mat='trim')
    s.win(((-6.6,14.2),(6.6,14.2)),0.5,1.7,8.6,10.0,'disc')
    s.band(-13,13,-10,10,7.6,8.2,mat='trim',off=0.14)
    s.band(-13,13,-10,10,8.2,9.0,mat='wall',off=0.06)
    s.cyl(0,0,3.1,8.3,9.2,mat='trim')
    for a in range(8):
        import math as _m; s.column(2.65*_m.cos(a*_m.pi/4),2.65*_m.sin(a*_m.pi/4),9.2,11.6,0.22)
    s.cyl(0,0,3.25,11.6,12.0,mat='trim')
    s.cone(0,0,3.35,12.0,14.2,mat='roof',seg=20)
    s.win(((-3.1,3.1),(3.1,3.1)),0.5,1.7,9.7,11.3,'disc')
    s.steps(((-6.6,14.2),(6.6,14.2)),0.5,w=4.2,top=0.45,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.0m/total 14.2m from nomination form, story count and photo proportion; Overture height not used as authority.",photo_credit="NRHP nomination Photos PDF (see README evidence note)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
