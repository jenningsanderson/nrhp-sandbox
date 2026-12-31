#!/usr/bin/env python3
"""Settlement School (99000418), Settlement Rd., 0.5 E of jct. with E. Side Rd., Priest River, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-tranche2-2).
One-story Classical Revival school on tall raised basement, symmetrical facade, outset gabled entry bay with round-arched entry and round pediment window, hollow clay tile walls with stucco quoins/lintels, hipped metal roof wide boxed eaves, banks of six multipaned windows with transoms on east/west sides, basement windows below. Photos: views NE and NW.
MATCH: Point-in-footprint score 90, area 253m2; outhouses (NumCBldg 3) not modelled. Rejected distant unnamed blocks.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at -14deg.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="99000418"; NAME='Settlement School'; GERS="32457f92-c52b-4507-92c7-819adbda69ad"
ANG=-14; EAVE=5.4; TOTAL=7.6
x0,x1,y0,y1=(-8.5, 8.7, -5.5, 6)
WALL=[0.62, 0.42, 0.34, 1]; ROOF=[0.45, 0.42, 0.4, 1]; ACCENT=[0.85, 0.8, 0.7, 1]; TEXTURE="brick"
ANCHOR=(-116.8745388125,48.181999225)
FOOTPRINTS=[
 {'gersId': '32457f92-c52b-4507-92c7-819adbda69ad', 'version': 2, 'outline': [[-116.8745079, 48.1819656], [-116.8744344, 48.1819537], [-116.8743895, 48.182077], [-116.8746149, 48.1821135], [-116.8746586, 48.1819936], [-116.8745913, 48.1819827], [-116.8745993, 48.1819607], [-116.8745146, 48.181947], [-116.8745079, 48.1819656]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000fea5fbeff7375dc09e7f16a64a174840d59fb3bbf6375dc06f7143424a174840d09d60fff5375dc0492d944c4e1748400906c6b0f9375dc07e54c37e4f174840928a1068fa375dc0680af8904b1748406fb7c94df9375dc0097888354b174840b0a6576ff9375dc021d4fb7c4a174840f8b7150cf8375dc07b4d0f0a4a174840fea5fbeff7375dc09e7f16a64a174840",-116.8745388125,48.181999225)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(x0,x1,y0,y1,0,1.8,mat='accent')
    s.walls(x0,x1,y0,y1,1.8,EAVE)
    s.roof_hip(x0,x1,y0,y1,EAVE,TOTAL,4.2,over=0.6)
    s.walls(-2.2,2.2,y1,y1+2.0,0,5.6); s.roof_gable(-2.2,2.2,y1,y1+2.0,5.6,7.0,axis='v',over=0.35)
    F=((x1,y1),(x0,y1))
    s.win(((-2.2,y1+2.0),(2.2,y1+2.0)),0.5,1.8,1.9,4.6,'arch')
    for t in (0.16,0.84):
     s.win(F,t,1.3,2.6,4.9); s.win(F,t,1.1,0.5,1.6)
    for seg in (((x0,y1),(x0,y0)),((x1,y0),(x1,y1))):
     for t in (0.2,0.38,0.56,0.74,0.9):
      s.win(seg,t,1.15,2.5,5.0); s.win(seg,t,1.0,0.5,1.6)
    s.win(((-2.2,y1+2.0),(2.2,y1+2.0)),0.5,0.85,5.75,6.6,'disc')
    for u,v in ((-2.2,y1+2.0),(2.2,y1+2.0),(x0,y1),(x1,y1)):
     s.box(u-0.28,u+0.28,v-0.28,v+0.28,1.8,EAVE,mat='trim')
    s.band(x0,x1,y0,y1,1.65,1.95,mat='trim')
    s.steps(((-2.2,y1+2.0),(2.2,y1+2.0)),0.5,2.6,1.9,6)
    s.chimney(4.5,0,6.6,8.3,0.7)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.4m/total 7.6m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
