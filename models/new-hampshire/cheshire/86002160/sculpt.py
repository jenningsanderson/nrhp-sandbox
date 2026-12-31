#!/usr/bin/env python3
"""Veterans' Memorial Hall (86002160), NH 32, Richmond.
Evidence read/seen: NPS Text Section 7 + Photos p.1 viewed. 1837 Universalist meeting house, 1.5 stories, 40x52ft frame, clapboard, slate low-pitch gable, granite foundation, shed-roofed 17x39ft rear (west) addition asphalt shingles, two chimneys (front ridge + through addition at rear wall). Front (east, NH32): two Greek Revival doors with sidelights up wide granite steps, three 12/8 gallery windows (center louvered), three 12/12 gable windows, entablature/pediment. Sides identical: three 12/16 windows with blind Gothic arch tympana, water table, entablature. Rear addition: 5 2/2 west windows, south door+window. Photo: white, sign lettering not modelled, bell tower removed (not modelled).
MATCH confident: top candidate ef1c84cd score52.3 dist12.7m name-sim 1.00 'Veterans Memorial Hall', 223.6m2 19.2x11.9m vs documented 40ft width and 52+17ft length compressed inside footprint (main u-4.4..9.6, addition u-9.6..-4.4). Anchor=footprint ring vertex-mean.
Frame: u at -10.1deg (east-ish), v north-ish. No procedural generator; explicit dimensions from evidence above."""
import sys
from pathlib import Path
REF="86002160"; NAME="Veterans' Memorial Hall"; GERS="ef1c84cd-6a97-4955-9a50-664d76e27416"
ANG=-10.1; EAVE=5.4; TOTAL=8.1
WALL=[0.93, 0.92, 0.88, 1]; ROOF=[0.32, 0.35, 0.38, 1]; ACCENT=[0.3, 0.3, 0.28, 1]; TEXTURE="clapboard"
ANCHOR=(-72.2688863,42.765011924999996)
FOOTPRINTS=[
 {'gersId': 'ef1c84cd-6a97-4955-9a50-664d76e27416', 'version': 2, 'outline': [[-72.2690146, 42.7649744], [-72.268784, 42.7649439], [-72.268758, 42.7650494], [-72.2689886, 42.76508], [-72.2690146, 42.7649744]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000061490389371152c07c235faeea614540096ccec1331152c029e384aee96145407522c154331152c087698423ed614540ccfff51b371152c06e693524ee61454061490389371152c07c235faeea614540",-72.2688863,42.765011924999996)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # MASSING
    s.walls(-4.4,9.6,-5.94,5.94,0,5.4)
    s.roof_gable(-4.4,9.6,-5.94,5.94,5.4,8.1,axis='u',over=0.35)
    s.walls(-9.6,-4.4,-5.2,5.2,0,3.4)
    s.roof_shed_u(-9.6,-4.4,-5.2,5.2,3.2,4.4,over=0.25)
    # OPENINGS
    F=((9.6,-5.94),(9.6,5.94))
    for t in (0.28,0.72): s.win(F,t,1.15,0.6,2.9,'door')
    for t in (0.25,0.5,0.75): s.win(F,t,0.95,3.6,5.0)
    for t in (0.3,0.5,0.7): s.win(F,t,0.85,5.9,7.2)
    for seg in (((-4.4,5.94),(9.6,5.94)),((9.6,-5.94),(-4.4,-5.94))):
        for t in (0.2,0.5,0.8): s.win(seg,t,1.1,1.6,4.6,'gothic')
    W=((-9.6,5.2),(-9.6,-5.2))
    for t in (0.15,0.32,0.5,0.68,0.85): s.win(W,t,0.8,1.4,2.7)
    s.win(((-4.4,-5.2),(-9.6,-5.2)),0.35,0.95,0.2,2.4,'door')
    s.win(((-4.4,-5.2),(-9.6,-5.2)),0.75,0.8,1.4,2.7)
    for t in (0.35,0.65): s.win(((-4.4,5.94),(-4.4,-5.94)),t,0.85,5.9,7.1)
    # REFINEMENT
    s.band(-4.4,9.6,-5.94,5.94,4.95,5.4,mat='trim',off=0.12)
    s.band(-4.4,9.6,-5.94,5.94,0,0.55,mat='accent',off=0.08)
    s.band(-9.6,-4.4,-5.2,5.2,0,0.45,mat='accent',off=0.06)
    s.chimney(8.6,0,7.2,9.0,w=0.85,mat='accent')
    s.chimney(-4.7,0,4.0,6.2,w=0.8,mat='accent')
    for v in (-2.61,2.61): s.box(9.6,9.8,v-0.8,v+0.8,2.9,3.15,mat='trim')
    s.steps(F,0.5,w=7.0,top=0.6,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.4m/total 8.1m from 1.5-story form, 40ft width and photo proportion; Overture height 5.2m corroborates eave.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
