#!/usr/bin/env python3
"""Kelly's Hotel (85002155), 112 Main, Gooding, Idaho.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF. c.1907-08 two-story hotel of frame/brick sections, square plan: left two-bay brick section (common bond, flat roof, denticulated cornice, segmental arches), centre three-bay frame section (shiplap, gabled roof, false front, two-story frame porch c.1981 approximating original), right one-third one-story frame section; 2/1 double-hung sash, transomed front doors. Photo viewed from southwest.
MATCH: Chosen 040b6242 v2 score21.8 dist18.2m area792.4m2, nearest <=25m assumptive flagged; outline is merged block larger than hotel, modelled at photo scale inside it, placement approximate. Rejected 27ce158c (782m2 north block), 3c927273 (198m2 fragment), 3d68181d.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u width 18.0m at 90deg, v depth 17.0m.
STAGE-5 RE-ROOT (match-bug correction): corrected top candidate 39d25079 v4 score39.1 dist0.9m area319.9m2 replaces wrong footprint ~60-150m from NRHP point. Identity check: outline 20.8m E-W x 15.4m N-S, square-plan hotel, front west. Anchor=vertex-mean [-114.71262165, 42.944588675].
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="85002155"; NAME="Kelly's Hotel"; GERS="39d25079-047b-4200-91bb-672edf6dc5a2"
ANG=90; EAVE=6.5; TOTAL=7.9; W=15.4; D=20.8
WALL=[0.82, 0.78, 0.7, 1]; ROOF=[0.4, 0.36, 0.32, 1]; ACCENT=[0.55, 0.3, 0.24, 1]; TEXTURE="clapboard"
ANCHOR=(-114.71262165,42.944588675)
FOOTPRINTS=[
 {'gersId': '39d25079-047b-4200-91bb-672edf6dc5a2', 'version': 4, 'outline': [[-114.7127508, 42.9446566], [-114.7127473, 42.9445173], [-114.7124925, 42.9445207], [-114.712496, 42.9446601], [-114.7127508, 42.9446566]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000a90c88b59dad5cc0ac79e981ea784540fdf3d9a69dad5cc0cc0061f1e57845404c89247a99ad5cc09072e60de6784540f9a1d28899ad5cc005ab459fea784540a90c88b59dad5cc0ac79e981ea784540",-114.71262165,42.944588675)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
def build():
    s=UVSculptor(PTS,T,_th)
    # W=15.4 N-S frontage, D=20.8 depth, front v=+D2 (west)
    s.walls(2.6,W2,-D2,D2,0,EAVE,mat='accent')  # two-bay BRICK section (accent=brick)
    s.box(2.6,W2+0.15,-D2-0.15,D2+0.15,EAVE,TOTAL-0.9,mat='roof')
    s.walls(-3.9,2.6,-D2,D2,0,EAVE)  # centre frame section
    s.roof_gable(-3.9,2.6,-D2,D2,EAVE,TOTAL,axis='v',over=0.3)
    s.box(-3.9,2.6,D2-0.1,D2+0.18,EAVE,TOTAL-0.35,mat='wall')  # false front
    s.walls(-W2,-3.9,-D2,D2,0,3.5)  # one-story frame section
    s.roof_shed_u(-W2,-3.9,-D2,D2,4.15,3.55,over=0.25)
    F=((-W2,D2),(W2,D2))
    for u in (3.9,6.4):
     s.win(F,(u+W2)/W,1.0,1.1,3.2,'arch',mat='roof'); s.win(F,(u+W2)/W,1.0,4.1,6.0,'arch',mat='roof')
    for u in (-2.7,-0.65,1.4): s.win(F,(u+W2)/W,1.0,4.1,6.0,mat='roof')
    s.win(F,(-0.65+W2)/W,1.15,0.25,3.15,'door')
    for u in (-6.5,-4.8): s.win(F,(u+W2)/W,1.0,1.1,3.0,mat='roof')
    for t in (0.3,0.6):
     s.win(((-W2,D2),(-W2,-D2)),t,1.0,1.2,3.1,mat='roof')
     s.win(((W2,-D2),(W2,D2)),t,1.0,4.1,6.0,'arch',mat='roof')
    s.box(-3.8,2.5,D2,D2+1.9,3.25,3.5,mat='trim')  # two-story porch
    s.box(-3.8,2.5,D2,D2+1.9,6.25,6.55,mat='roof')
    for u in (-3.55,-1.4,0.75,2.25):
     s.column(u,D2+1.7,0.25,3.25,0.11); s.column(u,D2+1.7,3.5,6.25,0.11)
    s.rail(((-3.8,D2+1.85),(2.5,D2+1.85)),3.5,4.45,n=14)
    s.band(2.6,W2,-D2,D2,6.05,6.5,mat='trim',off=0.14)  # denticulated cornice band
    s.chimney(-0.5,-2.0,7.0,8.6,0.75,mat='accent')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.5m/total 7.9m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
