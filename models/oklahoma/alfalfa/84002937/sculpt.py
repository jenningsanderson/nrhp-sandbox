#!/usr/bin/env python3
"""Alfalfa County Courthouse (84002937), Grand Ave., Cherokee.
Evidence: 1921 three-story rectangular faced-gypsum-block courthouse, rusticated ground floor, four Tuscan columns front second-to-third story over recessed space, pilasters other sides alternating paired 1/1 windows, centered doorways each side triangular pediments console brackets, projecting cornice low parapet. Photo 1 viewed.
MATCH: score90 point-in-footprint 762m2 26x29m; confident. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0deg from east. No procedural generator; explicit dimensions from evidence."""
import sys
from pathlib import Path
REF="84002937"; NAME="Alfalfa County Courthouse"; GERS="f53e265f-e27f-4c60-a02b-74382d55cc6f"
ANG=0; EAVE=12.2; TOTAL=13.4
WALL=[0.8, 0.74, 0.64, 1]; ROOF=[0.48, 0.46, 0.44, 1]; ACCENT=[0.9, 0.87, 0.8, 1]; TEXTURE="stone"
ANCHOR=(-98.35666985,36.75521815)
FOOTPRINTS=[
 {'gersId': 'f53e265f-e27f-4c60-a02b-74382d55cc6f', 'version': 4, 'outline': [[-98.356817, 36.7550867], [-98.3565247, 36.7550853], [-98.3565227, 36.7553496], [-98.356815, 36.755351], [-98.356817, 36.7550867]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000000a6af816d69658c0811255aea6604240d6adf94cd19658c05d9896a2a660424006329644d19658c0fa85b24baf60424039ee940ed69658c01d007157af6042400a6af816d69658c0811255aea6604240",-98.35666985,36.75521815)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # stage1 massing: rectangular three-story block, cornice/parapet
    s.walls(-13,13,-14.5,14.5,0,EAVE)
    s.box(-13.6,13.6,-15.1,15.1,EAVE,TOTAL,mat='wall')
    # stage2 openings: paired windows three floors, centered doors
    faces=[((-13,-14.5),(13,-14.5)),((13,14.5),(-13,14.5)),((13,-14.5),(13,14.5)),((-13,14.5),(-13,-14.5))]
    for seg in faces:
        for h0,h1 in ((1.2,3.5),(5.2,7.9),(9.2,11.6)):
            for t in (0.16,0.34,0.5,0.66,0.84): s.win(seg,t,1.6,h0,h1)
        s.win(seg,0.5,2.1,0.2,3.7,'door')
    # stage3 front columns, pilaster bands, water table, pediments
    for u in (-7.5,-2.5,2.5,7.5): s.column(u,-15.4,4.3,12.2,0.42,mat='trim')
    s.band(-13,13,-14.5,14.5,4.0,4.35,mat='trim',off=0.13)
    s.band(-13,13,-14.5,14.5,11.85,12.25,mat='trim',off=0.15)
    s.box(-3.6,3.6,-15.4,-14.5,3.8,4.5,mat='trim')
    s.steps(((-13,-14.5),(13,-14.5)),0.5,w=3.6,top=0.6,n=3)

    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 12.2m/total 13.4m from nomination form + photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
