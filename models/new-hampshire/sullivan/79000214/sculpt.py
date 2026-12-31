#!/usr/bin/env python3
"""Gunnison, Capt. John, House (79000214), E of Goshen on Goshen Center Rd., Goshen.
Evidence read/viewed: NPS nomination Text (Section 7) + Photos PDF. 1812 two-story frame house 40x20ft facing highway set back ~50ft, hipped roof, two chimneys on rear slope, two windows each side of wide central door flanked by narrow sidelights, false fanlight, five upstairs windows, 32ft front porch with roof on four columns added after 1890, each end one window down/one up (extra east first-floor), 12/8 upstairs sash, two-story rear ell 32x24ft gable roof one chimney, shed at back of ell. Photo viewed: red clapboard, white trim, full-width columned porch. Footprint compresses porch+main+ell depth.
MATCH: All candidates polygon-overlap 1.00 in 80-acre parcel, point 228-325m away. REJECTED 984eb5a7/c0c184c5 shed-sized and 0e805021/92d2e56d as neighbouring houses. Chosen 444e5972 (133.4m2,11.5x11.6m,class house) at published coordinates 43.29333,-72.12694, north side of Goshen Center Rd; area matches main 40x20 + ell 32x24ft. identity_held assumptive (polygon census).
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 20deg.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="79000214"; NAME="Gunnison, Capt. John, House"; GERS="444e5972-f0b6-4f49-8075-59ff24cd05ab"
ANG=20; EAVE=6.2; TOTAL=8.6
WALL=[0.58, 0.2, 0.16, 1]; ROOF=[0.32, 0.3, 0.3, 1]; ACCENT=[0.93, 0.91, 0.86, 1]; TEXTURE="clapboard"
ANCHOR=(-72.12693085,43.2931213)
FOOTPRINTS=[
 {'gersId': '444e5972-f0b6-4f49-8075-59ff24cd05ab', 'version': 2, 'outline': [[-72.1268883, 43.2931884], [-72.1270223, 43.2931533], [-72.1269734, 43.2930542], [-72.1268394, 43.2930893], [-72.1268883, 43.2931884]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000afaf1af01e0852c085c88e3287a5454036172422210852c0741b1e0c86a54540901d0a55200852c04c7acecc82a5454008b600231e0852c05d273ff383a54540afaf1af01e0852c085c88e3287a54540",-72.12693085,43.2931213)
T,_th=uv_transform(ANG)
W=11.6; D=11.7
F=((-W/2,-D/2),(W/2,-D/2)); Bk=((W/2,D/2),(-W/2,D/2)); Lf=((-W/2,D/2),(-W/2,-D/2)); Rt=((W/2,-D/2),(W/2,D/2))
def build():
    s=UVSculptor(PTS,T,_th)
    # stage6: depth pulled back toward footprint (stage-5 nomination depth ~19.9m >> 11.6m footprint, fit scored 2):
    # porch 1.6m + main 5.6m (20ft=6.1) + ell 4.6m + shed 0.7m = 12.5m walls; proportions kept, ell depth compressed honestly
    s.walls(-W/2,W/2,-4.6,1.0,0,EAVE)
    s.roof_hip(-W/2,W/2,-4.6,1.0,EAVE,8.6,2.6,over=0.35)
    s.walls(-3.65,3.65,1.0,5.6,0,5.6)  # rear ell 24ft wide, depth compressed to footprint
    s.roof_gable(-3.65,3.65,1.0,5.6,5.6,7.8,axis='v',over=0.3)
    s.walls(-3.0,3.0,5.6,6.3,0,3.2)  # shed at back of ell
    s.roof_shed_v(-3.0,3.0,5.6,6.3,3.8,3.2,over=0.2)
    for u in (-4.4,-2.2,2.2,4.4): s.win(((-W/2,-4.6),(W/2,-4.6)),(u+W/2)/W,1.05,0.95,3.05)
    for u in (-4.4,-2.2,0,2.2,4.4): s.win(((-W/2,-4.6),(W/2,-4.6)),(u+W/2)/W,1.05,3.85,5.9)
    s.win(((-W/2,-4.6),(W/2,-4.6)),0.5,1.5,0.2,3.15,'door')
    for u in (-1.05,1.05): s.win(((-W/2,-4.6),(W/2,-4.6)),(u+W/2)/W,0.42,0.7,2.9)  # sidelights
    s.win(((-W/2,-4.6),(W/2,-4.6)),0.5,1.3,3.25,3.75,'disc')  # false fanlight
    for seg in (((-W/2,1.0),(-W/2,-4.6)),((W/2,-4.6),(W/2,1.0))):
     s.win(seg,0.5,1.0,1.0,3.0); s.win(seg,0.5,1.0,3.9,5.9)
    for seg in (((-3.65,5.6),(-3.65,1.0)),((3.65,1.0),(3.65,5.6))):
     for t in (0.25,0.55,0.85): s.win(seg,t,0.9,0.95,2.8); s.win(seg,t,0.9,3.5,5.2)
    for u in (-1.8,1.8): s.win(((-3.65,5.6),(3.65,5.6)),(u+3.65)/7.3,0.9,0.95,2.8)  # stage6: ell rear rhythm
    s.box(-4.9,4.9,-6.2,-4.6,3.25,3.55,mat='roof')  # 32ft porch roof
    for u in (-4.55,-1.55,1.55,4.55): s.column(u,-5.9,0.25,3.25,0.13)
    s.box(-4.9,4.9,-6.2,-5.6,0,0.28,mat='trim')  # porch deck
    s.band(-W/2,W/2,-4.6,1.0,5.85,6.2,mat='trim',off=0.09)
    s.chimney(-2.6,-0.2,7.4,9.2,0.75); s.chimney(2.6,-0.2,7.4,9.2,0.75); s.chimney(0,4.6,6.8,8.4,0.7)  # rear-slope pair + ell chimney, moved with compressed depth
    s.steps(((-W/2,-6.2),(W/2,-6.2)),0.5,w=2.0,top=0.35,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.2m/hip top 8.6m from two-story 40x20ft main block and photo proportions.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
