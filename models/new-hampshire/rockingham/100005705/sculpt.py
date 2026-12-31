#!/usr/bin/env python3
"""Rye Town Hall (100005705), 10 Central Rd., Rye, NH.
Evidence: Not-digitized at NPS; Mapillary pano 140301734814212 by amidave CC BY-SA viewed + web: 1839 Greek Revival Methodist church, town hall 1873, main 38x58ft, additions 1890 15x35ft +1911 8.5x35ft rear, raised ground story, bell tower moved forward to gable front, monumental windows, white clapboard dark shutters, 2-story side elevation 5 tall upper windows.
MATCH: Confident: e446ab02 score59.0 dist6.0m area298 name 'Rye Town Hall' exact, margin clear.
Identity: confident. Frame u at 12.2deg from east, explicit dimensions rooted in Overture footprint e446ab02-d65e-4067-990a-c5cbdd6a423f v2 (2026-12-16.0). Anchor = footprint ring vertex-mean, never NRHP point. No procedural generator."""
import sys
from pathlib import Path
REF="100005705"; NAME="Rye Town Hall"; GERS="e446ab02-d65e-4067-990a-c5cbdd6a423f"
ANG=12.2; EAVE=6.8; TOTAL=13.8
WALL=[0.95, 0.94, 0.9, 1]; ROOF=[0.35, 0.34, 0.33, 1]; ACCENT=[0.13, 0.16, 0.14, 1]; TEXTURE="clapboard"
ANCHOR=(-70.773341420,43.010500400)
FOOTPRINTS=[{'gersId': 'e446ab02-d65e-4067-990a-c5cbdd6a423f', 'version': 2, 'outline': [[-70.7732388, 43.0105719], [-70.7735335, 43.010527], [-70.7735025, 43.010418], [-70.7732077, 43.0104629], [-70.7732246, 43.0105222], [-70.7732388, 43.0105719]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000006000000e47f97be7cb151c0d860866b5a8145401137a79281b151c0cd5ce0f258814540f437a11081b151c016a5846055814540fc20263c7cb151c021a92ad9568145409d5d08837cb151c0e4709cca58814540e47f97be7cb151c0d860866b5a814540",-70.773341420,43.010500400)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-13,4.5,-5.8,5.8,0,6.8)
    s.roof_gable(-13,4.5,-5.8,5.8,6.8,9.6,axis='u',over=0.35)
    s.walls(4.5,9.5,-5,5,0,5.4)
    s.roof_gable(4.5,9.5,-5,5,5.4,7.4,axis='u',over=0.3)
    s.walls(-14.6,-11,-2.1,2.1,0,10.6)
    s.pyramid(-12.8,0,2.3,2.3,10.6,13.2,mat='roof')
    # Openings/features
    for seg in (((-13,-5.8),(4.5,-5.8)),((4.5,5.8),(-13,5.8))):
        for t in (0.16,0.34,0.52,0.70,0.88):
            s.win(seg,t,1.15,3.4,6.3); s.win(seg,t,0.95,0.9,2.7)
    F=((-14.6,2.1),(-14.6,-2.1))
    s.win(F,0.5,1.4,0.2,2.9,'door')
    s.win(((-13,5.8),(-13,-5.8)),0.16,1.0,1.1,3.2); s.win(((-13,5.8),(-13,-5.8)),0.84,1.0,1.1,3.2)
    s.win(((-13,5.8),(-13,-5.8)),0.5,0.9,7.4,8.8)
    for seg in (((-14.6,-2.1),(-14.6,2.1)),((-11,2.1),(-11,-2.1)),((-14.6,2.1),(-11,2.1)),((-11,-2.1),(-14.6,-2.1))):
        s.win(seg,0.5,1.1,8.6,10.2,'arch')
    for t in (0.3,0.7): s.win(((9.5,-5),(9.5,5)),t,0.95,1.2,3.2)
    # Materials/refinement
    s.band(-13,4.5,-5.8,5.8,6.35,6.8,mat='trim',off=0.1)
    s.band(-14.6,-11,-2.1,2.1,8.2,8.55,mat='trim',off=0.09)
    s.band(-14.6,-11,-2.1,2.1,10.25,10.6,mat='trim',off=0.09)
    s.box(-12.9,-12.7,-0.1,0.1,13.2,13.8,mat='accent')
    s.steps(F,0.5,w=2.4,top=0.4,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.8m/total 13.8m from nomination/web form + photo proportion; Overture height 4.420060634613037 not sole source.",photo_credit="NRHP nomination Text PDF photos / web+Mapillary evidence in README")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
