#!/usr/bin/env python3
"""Smith Meeting House (98000196), Jct. of Smith Meetinghouse, Parsonage Hill, and Joe Jones Rds., Gilmanton.
Evidence: NPS nomination Text Section 7 read + Photos PDF (see README for photo-view note). One-storey meeting house 48.5x38.5ft (14.8x11.7m; footprint 12.9x15.3m), SW facade two 5-panel doors, 3 gallery windows above (centre stained glass), wooden steps; 4 evenly spaced 6/6 windows each side, heavy eaves cornice returns; rear NE 2 first-floor windows + 6/6 gable window, two exterior brick chimneys stepped above roof at rear wall; clapboard, wood-shingle roof, split granite foundation. Photo 1 viewed: white, side 4 windows, front doors/gallery windows, rear chimney visible.
MATCH: confident: top score 36.7 dist 3.3m margin over 19.1, 195.3m2 rectangle matching stated dimensions. GERS 407a0915-47c7-44ca-afbf-f30154dcc87e v4 score 36.7 dist 3.3m area 195.3m2 sources ['Microsoft ML Buildings']. Anchor=footprint ring vertex-mean, never NRHP point [-71.36290545699995, 43.416078123000034].
Frame u at -35deg. No procedural generator; explicit dimensions from evidence."""
import math, sys
from pathlib import Path
REF="98000196"; NAME="Smith Meeting House"; GERS="407a0915-47c7-44ca-afbf-f30154dcc87e"
ANG=-35; EAVE=4.3; TOTAL=7.4
WALL=[0.93, 0.92, 0.88, 1]; ROOF=[0.45, 0.4, 0.35, 1]; ACCENT=[0.16, 0.19, 0.22, 1]; TEXTURE="clapboard"
ANCHOR=(-71.36303347500001,43.41609865)
FOOTPRINTS=[{'gersId': '407a0915-47c7-44ca-afbf-f30154dcc87e', 'version': 4, 'outline': [[-71.3629138, 43.4161219], [-71.363044, 43.4161883], [-71.3631532, 43.4160754], [-71.3630229, 43.416009], [-71.3629138, 43.4161219]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000001891cdfa39d751c01fd37f7b43b5454094c0e61c3cd751c02abd80a845b54540045cebe63dd751c0c6d56df541b54540becc66c43bd751c0bceb6cc83fb545401891cdfa39d751c01fd37f7b43b54540",-71.36303347500001,43.41609865)
T,_th=uv_transform(ANG)
F=((-6.45,-7.65),(6.45,-7.65)); Bk=((6.45,7.65),(-6.45,7.65)); Lf=((-6.45,7.65),(-6.45,-7.65)); Rt=((6.45,-7.65),(6.45,7.65))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-6.45,6.45,-7.65,7.65,0,EAVE); s.roof_gable(-6.45,6.45,-7.65,7.65,EAVE,TOTAL,axis='v',over=.35)
    s.win(F,.22,1.1,0,2.6,'door'); s.win(F,.78,1.1,0,2.6,'door')
    for t in (.22,.5,.78): s.win(F,t,1.0,3.1,4.15)
    for t in (.16,.38,.62,.84): s.win(Lf,t,1.05,1.2,3.4); s.win(Rt,t,1.05,1.2,3.4)
    s.win(Bk,.3,1.05,1.2,3.4); s.win(Bk,.7,1.05,1.2,3.4); s.win(Bk,.5,.85,5.2,6.4)
    s.band(-6.45,6.45,-7.65,7.65,3.95,EAVE,mat='trim',off=.12); s.band(-6.45,6.45,-7.65,7.65,0,.55,mat='accent',off=.05)
    s.box(-3.4,-2.5,7.65,8.35,0,7.9,mat='accent'); s.box(2.5,3.4,7.65,8.35,0,7.9,mat='accent')
    s.steps(F,.22,w=1.8,top=.55,n=3); s.steps(F,.78,w=1.8,top=.55,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.3m/total 7.4m from nomination form + photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
