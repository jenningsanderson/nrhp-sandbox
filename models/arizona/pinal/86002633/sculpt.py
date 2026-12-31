#!/usr/bin/env python3
"""Warner, P. C., First House (86002633), 310 Third St., Florence.
Evidence read/viewed: c.1879 Sonoran house, inventory form in Photos PDF (Text not digitized): 1 story, 24x24 ft, adobe with stucco, flat roof sheet metal, parapet eaves, 6/1 wood double-hung windows, center entry wood panel with transom, no porch, stone foundation. Photo: long low parapeted stucco facade under trees, flat roof.
MATCH: chosen GERS score 32.6 dist 7.4m area 135m2 margin 22.8 over next candidate; awaiting judge; identity_held - score 32.6 below 34, nearest footprint 7.4m with large margin, assumptive match; footprint 135m2 vs 24x24ft (53m2) suggests additions/ML overreach.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at -1.4deg, modelled extent 13.5x11.6m, front -v.
Openings are placed on modelled sub-rectangle walls, never on a bounding box.
Stage 5 fix (az4-3): shrank 135 m2 L outline to documented 24x24 ft parapeted flat-roof block, centre entry with transom legible, dense regular 6/1 windows; identity_held retained. Awaiting re-judge; held flags in README retained where identity/footprint remain in doubt.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="86002633"; NAME="Warner, P. C., First House"; GERS="4df3c464-fbcb-4836-9f03-b56e1cc34b6a"
ANG=-1.36; EAVE=3.4; TOTAL=3.9; W=7.3; D=7.3
WALL=[0.85, 0.76, 0.62, 1]; ROOF=[0.58, 0.6, 0.6, 1]; ACCENT=[0.22, 0.26, 0.22, 1]; TEXTURE="stucco"
ANCHOR=(-111.3854997,33.0371543)
FOOTPRINTS=[
 {'gersId': '4df3c464-fbcb-4836-9f03-b56e1cc34b6a', 'version': 4, 'outline': [[-111.3855063, 33.0371727], [-111.3855056, 33.0371975], [-111.3855673, 33.0371987], [-111.3855702, 33.0370942], [-111.3854254, 33.0370913], [-111.3854232, 33.0371711], [-111.3855063, 33.0371727]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000bab99d22acd85bc0ea663513c2844040311bae1facd85bc019ff3ee3c28440400dfa7722add85bc013fa4fedc2844040fbd3a12eadd85bc086efb380bf8440400e034ccfaad85bc0aa3b6068bf844040a9c711c6aad85bc09d6dc905c2844040bab99d22acd85bc0ea663513c2844040",-111.3854997,33.0371543)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 5 fix: documented 24x24 ft (7.3x7.3 m) Sonoran block centred on
    # anchor, not the 135 m2 L outline. Front -v. Identity still held.
    s.box(-3.85,3.85,-3.85,3.85,0,0.35,mat='trim')  # stone foundation
    s.walls(-3.65,3.65,-3.65,3.65,0.25,EAVE)
    s.band(-3.65,3.65,-3.65,3.65,3.4,3.9,mat='wall',off=0.1)  # parapet eaves
    s.box(-3.55,3.55,-3.55,3.55,3.62,3.78,mat='roof')  # flat sheet-metal roof inside parapet
    for t in (0.2,0.8): s.win(((-3.65,-3.65),(3.65,-3.65)),t,1.05,1.05,2.9)
    s.win(((-3.65,-3.65),(3.65,-3.65)),0.5,1.2,0.25,2.85,'door')  # centre entry + transom
    for t in (0.22,0.5,0.78): s.win(((-3.65,3.65),(3.65,3.65)),t,1.05,1.05,2.9)
    for t in (0.25,0.55,0.85):
        s.win(((-3.65,-3.65),(-3.65,3.65)),t,1.05,1.05,2.9)
        s.win(((3.65,-3.65),(3.65,3.65)),t,1.05,1.05,2.9)
    s.box(-0.9,0.9,-4.25,-3.65,0,0.22,mat='trim')  # entry step slab, no porch
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.4m/total 3.9m from nomination form, photo proportion and Overture height 2.668274164199829.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
