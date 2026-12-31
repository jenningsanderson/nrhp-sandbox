#!/usr/bin/env python3
"""Ox Bow Inn (04001073), 607 W. Main St., Payson.
Evidence: Boom Town Revival log/stone/wood inn: two-story log hotel 1984 sq ft/floor, medium-pitch gable end to street, 20-square lobby window, upstairs balcony door flanked by narrow windows, conjoined one-story garage made to appear two-story by unified false-front facade, stone base/piers, shed/gable roofs. Photos viewed.
MATCH: Score 90 point-in-footprint, area 1344.3m2 merged hotel+garage complex; modelled as conjoined complex, flagged merged. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 50.1m at 179.7deg, v depth 41.1m, front facade at +v.
Stage-5 fix applied (see README). No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="04001073"; NAME="Ox Bow Inn"; GERS="691646de-386c-41c8-bfaa-2d7c6674b634"
ANG=179.7; EAVE=6.4; TOTAL=8.6; W=50.1; D=41.1
WALL=[0.55, 0.42, 0.3, 1]; ROOF=[0.4, 0.38, 0.36, 1]; ACCENT=[0.3, 0.2, 0.12, 1]; TEXTURE="wood"
ANCHOR=(-111.33701076,34.23085699)
FOOTPRINTS=[{'gersId':'691646de-386c-41c8-bfaa-2d7c6674b634','version':2,'outline':[[-111.3367214, 34.2309911], [-111.336743, 34.2310517], [-111.3371259, 34.2310535], [-111.3371262, 34.2310234], [-111.3372629, 34.231024], [-111.3372643, 34.2308311], [-111.3372295, 34.2308309], [-111.3372297, 34.2307923], [-111.33716, 34.230792], [-111.3371597, 34.2308284], [-111.3370922, 34.2308449], [-111.3370899, 34.2308449], [-111.3370905, 34.2307526], [-111.3371522, 34.2307529], [-111.3371527, 34.230682], [-111.3367209, 34.2306799], [-111.3367204, 34.2307464], [-111.3369779, 34.2307477], [-111.3369777, 34.2307849], [-111.3369993, 34.2308454], [-111.3369745, 34.2308515], [-111.3369739, 34.2309308], [-111.3368054, 34.23093], [-111.336797, 34.2309064], [-111.336722, 34.2309061], [-111.3367214, 34.2309911]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000001a0000004137ead78cd55bc06215ca1d911d41400b0a83328dd55bc0b597231a931d41409dc8827893d55bc02c103d29931d4140fce7c47993d55bc02ccebd2c921d4140dd6921b795d55bc0a94bc631921d4140efa600bd95d55bc02ab39cdf8b1d4140c66f0a2b95d55bc00034efdd8b1d41405a2fe12b95d55bc09555229a8a1d41403d61890794d55bc0d7169e978a1d4140de41470694d55bc0777ef6c88b1d414026af29eb92d55bc065f95f538c1d4140f61384e192d55bc065f95f538c1d4140b55208e492d55bc0c63b1b4d891d41409131d2e693d55bc0847a9f4f891d41408510ebe893d55bc050e3defc861d41404d58d1d58cd55bc01a2c41eb861d41405979b8d38cd55bc0bad51819891d414062fec00b91d55bc049900024891d4140ce3eea0a91d55bc090f40e5c8a1d41409811836591d55bc04db791578c1d414080457efd90d55bc0c45dbd8a8c1d4140c206fafa90d55bc0cfd1f4238f1d414070873c388ed55bc028d53e1d8f1d4140051901158ed55bc0f33746578e1d4140ff756eda8cd55bc034f9c1548e1d41404137ead78cd55bc06215ca1d911d4140",-111.33701076,34.23085699)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage-5 fix: hotel + garage differentiated inside merged footprint; rear left empty
    s.walls(-19,-6,0,14,0,EAVE)  # two-storey log hotel, ~13x14 m/floor
    s.roof_gable(-19,-6,0,14,EAVE,TOTAL,axis='v',over=0.35)  # gable end to street
    for h in (1.1,2.2,4.3,5.4):
        s.band(-19,-6,0,14,h,h+0.12,mat='accent',off=0.05)  # log courses
    s.walls(-6,12,2,14,0,3.3)    # one-storey garage
    s.roof_gable(-6,12,2,14,3.3,4.9,axis='u',over=0.3)
    # unified false front over garage (appears two-storey), hotel gable rises behind
    s.box(-6,12,13.75,14.1,3.3,6.4,mat='wall')
    s.box(-6,12,13.7,14.15,6.4,6.75,mat='trim')
    Fh=((-19,14),(-6,14)); Fg=((-6,14),(12,14))
    s.win(Fh,0.5,3.4,0.75,3.3,'rect')  # 20-square lobby window
    for du in (-1.02,-0.34,0.34,1.02):
        s.box(-12.5+du-0.05,-12.5+du+0.05,14.02,14.1,0.75,3.3,mat='trim')
    for h in (1.26,1.77,2.28,2.79):
        s.box(-14.2,-10.8,14.02,14.1,h,h+0.09,mat='trim')
    s.win(Fh,0.5,1.1,3.65,5.9,'door')  # balcony door
    s.win(Fh,0.22,0.65,3.9,5.9,'rect'); s.win(Fh,0.78,0.65,3.9,5.9,'rect')
    s.box(-14.6,-10.4,14,15.1,3.45,3.62,mat='trim')
    s.rail(((-14.6,15.05),(-10.4,15.05)),3.62,4.45,n=9)
    # garage folding doors + small false-front windows
    for cu in (-1.5,4.5,9.5):
        s.box(cu-2.1,cu+2.1,13.95,14.12,0.15,2.9,mat='accent')
        s.box(cu-0.06,cu+0.06,14.12,14.18,0.15,2.9,mat='trim')
    for t in (0.2,0.5,0.8):
        s.win(Fg,t,0.9,4.3,5.8,'rect')
    # stone base and piers, stone chimney at hotel end
    s.band(-19,12,0,14,0,0.75,mat='trim',off=0.08)
    [s.box(u-0.4,u+0.4,13.8,14.35,0,3.3,mat='trim') for u in (-18.6,-6.4,11.6)]
    s.chimney(-18.2,7,EAVE-1.0,TOTAL+0.8,1.05,mat='trim')
    s.box(0.6,5.4,14.1,14.22,5.95,6.35,mat='accent')  # small sign, no lettering
    for t in (0.3,0.65):
        s.win(((-19,0),(-19,14)),t,0.95,1.0,2.9,'rect')
        s.win(((-19,0),(-19,14)),t,0.95,4.1,5.9,'rect')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.4m/total 8.6m from nomination description + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
