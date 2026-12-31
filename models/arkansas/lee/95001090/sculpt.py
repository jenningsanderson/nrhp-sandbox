#!/usr/bin/env python3
"""Lee County Courthouse (95001090), 15 E. Chestnut St., Marianna, Arkansas.
Evidence: 1936 two-story yellow-brick/limestone Classical Revival courthouse, flat tar roof raised panelled parapet with paterae, projecting central south bay with 3 segmental entrance arches in limestone, in-antis Ionic portico/balcony above, 8/8 windows in two bays each side with pilasters above and limestone first story, identical E/W elevations (2 windows/story), 1965 one-story rear additions and 1936 two-story jail to east, rear chimney. Section 7 read; text-led.
MATCH: aad6a852 score 60.9, dist 4.1m, name-sim 1.00 'Lee County Courthouse', 1324.2m2 complex footprint incl rear additions+jail (modelled as secondary masses). Identity confident, footprint complex.
Frame: u width 49.2m at 87.6deg, v depth 31.1m. Anchor = footprint ring vertex-mean, never NRHP point.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="95001090"; NAME="Lee County Courthouse"; GERS="aad6a852-1858-4b0e-baca-1d2a9574431d"
ANG=87.6; EAVE=8.6; TOTAL=9.3; W=49.2; D=31.1
WALL=[0.74, 0.62, 0.42, 1]; ROOF=[0.32, 0.32, 0.33, 1]; ACCENT=[0.84, 0.8, 0.72, 1]; TEXTURE="brick"
ANCHOR=(-90.75698522,34.77479958)
FOOTPRINTS=[
 {'gersId': 'aad6a852-1858-4b0e-baca-1d2a9574431d', 'version': 4, 'outline': [[-90.7571473, 34.7749833], [-90.7572202, 34.7749858], [-90.7572293, 34.7748057], [-90.7572176, 34.7748053], [-90.7572191, 34.7747769], [-90.7571859, 34.7747758], [-90.7571756, 34.7747755], [-90.7571673, 34.7747752], [-90.7571706, 34.7747108], [-90.7570629, 34.7747071], [-90.7570633, 34.7746991], [-90.7570207, 34.7746976], [-90.7569777, 34.7746961], [-90.7569194, 34.7746941], [-90.7568563, 34.7746919], [-90.7568559, 34.7746998], [-90.7567602, 34.7746965], [-90.7567571, 34.7747573], [-90.7567052, 34.7747555], [-90.7567037, 34.7747849], [-90.7566924, 34.7747845], [-90.7566831, 34.7749668], [-90.7568931, 34.774974], [-90.7568967, 34.7749033], [-90.7570193, 34.7749075], [-90.7570157, 34.7749788], [-90.7571473, 34.7749833]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000001b0000004df0f21975b056c01c391ca732634140b8b7b64b76b056c0a5ee14bc32634140acc4e17176b056c090204bd52c63414029fdce4076b056c03c22f0d12c634140059a194776b056c01f99b3e32b634140825fd9bb75b056c0ba5d79da2b63414011d5a59075b056c0fb1ef5d72b63414071c6d56d75b056c03de070d52b634140881fad7b75b056c0d3ed36b929634140f420f3b773b056c0503d2d9a296341401ea0a0b973b056c0cd5e1157296341404839f30673b056c015257c4a296341404853985272b056c05cebe63d296341404f2d115e71b056c0bbf31f2d296341406111685570b056c0f17cab1a296341403892ba5370b056c0df9bf05c29634140867a55c26eb056c0afe941412963414003e154b56eb056c02beb483f2b634140a4ada5db6db056c0b4722f302b634140c8105bd56db056c0a277cf262c6341406fc8f5a56db056c04f7974232c634140e6fbf37e6db056c02ebeb21c326341405bc4c1ef70b056c00aa0185932634140d23cdbfe70b056c0ff8705083063414036fc130173b056c06af6402b30634140bf83faf172b056c0f28b5c81326341404df0f21975b056c01c391ca732634140",-90.75698522,34.77479958)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-24,-7,-15,15,0,8.6); s.box(-24,-7,-15,15,8.6,9.3,mat='wall')
    s.walls(-7,9,-15,-6,0,3.8); s.walls(-7,9,6,15,0,3.8)
    s.walls(9,24,-15,-3,0,7.2); s.box(9,24,-15,-3,7.2,7.7,mat='wall')
    s.walls(-25.2,-24,-5,5,0,8.6)
    F=((-24,-15),(-24,15))
    for t in (0.38,0.5,0.62): s.win(((-25.2,-5),(-25.2,5)),t,1.7,0.2,3.6,'arch')
    for t in (0.1,0.24,0.76,0.9):
     s.win(F,t,1.25,1.4,4.0); s.win(F,t,1.25,5.0,7.8)
    for v in (-15,15):
     seg=((-24,v),(-7,v))
     for t in (0.3,0.7): s.win(seg,t,1.25,1.4,4.0); s.win(seg,t,1.25,5.0,7.8)
    for t in (0.35,0.5,0.65): s.win(((-24,-5),(-24,5)),t,1.1,5.0,7.8)
    for u in (12,16,20):
     s.win(((u,-15),(u,-3)),0.5,1.0,1.4,3.4); s.win(((u,-15),(u,-3)),0.5,1.0,4.6,6.6)
    s.box(-26.2,-24,-5.4,5.4,4.35,4.65,mat='trim')
    for v in (-3.4,3.4): s.column(-25.7,v,4.65,8.35,0.42)
    s.box(-26.2,-24,-5.4,5.4,8.35,8.75,mat='trim')
    s.band(-24,-7,-15,15,4.35,4.7,mat='trim',off=0.1); s.band(-24,-7,-15,15,8.15,8.6,mat='trim',off=0.1)
    for v in (-12,-8,8,12): s.box(-24.25,-24,v-0.35,v+0.35,4.7,8.15,mat='trim')
    s.chimney(-8.5,11,7.5,11.0,1.0); s.steps(((-25.2,-5),(-25.2,5)),0.5,w=5.0,top=0.4,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.6m/total 9.3m from nomination form, story count and photo/text proportion; Overture height not used as truth.",photo_credit="NRHP nomination Text PDF (Photos PDF placeholder)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
