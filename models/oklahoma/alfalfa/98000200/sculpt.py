#!/usr/bin/env python3
"""Hotel Cherokee (98000200), 117 W. Main, Cherokee.
Evidence: 1929 four-story brick Commercial hotel 39x84ft, south main facade five bays pilasters, central lobby entry + dining entry east, upper single 3x1 windows ranked, west eight bays paired windows, north three bays fire-escape doors, red/black brick corbelling bands, flat roof, sidewalk canopy in photo. Photos 1-4 viewed.
MATCH: score90 point-in-footprint 288m2 12x25.4m vs documented 11.9x25.6m; confident. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0deg from east. No procedural generator; explicit dimensions from evidence."""
import sys
from pathlib import Path
REF="98000200"; NAME="Hotel Cherokee"; GERS="49e8e9e6-baf8-40ec-9938-03e8206df03e"
ANG=0; EAVE=13.2; TOTAL=13.9
WALL=[0.54, 0.3, 0.24, 1]; ROOF=[0.42, 0.4, 0.38, 1]; ACCENT=[0.25, 0.22, 0.2, 1]; TEXTURE="brick"
ANCHOR=(-98.35807485,36.75803420)
FOOTPRINTS=[
 {'gersId': '49e8e9e6-baf8-40ec-9938-03e8206df03e', 'version': 2, 'outline': [[-98.3580074, 36.7579215], [-98.3580141, 36.7581493], [-98.3581423, 36.7581469], [-98.3581356, 36.7579191], [-98.3580074, 36.7579215]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000077aede97e99658c0b7b75b920361424071c0f8b3e99658c01e7e48090b6142401c74aecdeb9658c02a8826f50a614240226294b1eb9658c0c3c1397e0361424077aede97e99658c0b7b75b9203614240",-98.35807485,36.75803420)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # stage1 massing: four-story rectangular brick hotel, flat roof parapet
    s.walls(-6,6,-12.7,12.7,0,EAVE)
    s.box(-6.35,6.35,-13.05,13.05,EAVE,TOTAL,mat='wall')
    # stage2 openings: south five bays x4 floors, west eight bays, east/north ranks
    F=((-6,-12.7),(6,-12.7)); W=((-6,12.7),(-6,-12.7)); E=((6,-12.7),(6,12.7)); N=((6,12.7),(-6,12.7))
    for h0,h1 in ((1.1,3.1),(4.4,6.4),(7.7,9.7),(11.0,12.9)):
        for t in (0.12,0.31,0.5,0.69,0.88): s.win(F,t,1.05,h0,h1)
    s.win(F,0.5,1.4,0.2,3.0,'door'); s.win(F,0.69,1.25,0.2,3.0,'door')
    for seg in (W,E):
        for h0,h1 in ((1.1,3.1),(4.4,6.4),(7.7,9.7),(11.0,12.9)):
            for t in (0.08,0.2,0.32,0.44,0.56,0.68,0.8,0.92): s.win(seg,t,1.35,h0,h1)
    for h0,h1 in ((1.1,3.1),(4.4,6.4),(7.7,9.7),(11.0,12.9)):
        for t in (0.2,0.5,0.8): s.win(N,t,1.5,h0,h1)
    # stage3 canopy, corbel bands, pilasters, fire escape hint north
    s.box(-6,6,-15.2,-12.7,3.45,3.75,mat='accent')
    for h in (3.7,7.0,10.3): s.band(-6,6,-12.7,12.7,h,h+0.32,mat='accent',off=0.09)
    for u in (-4.8,-2.4,0,2.4,4.8): s.box(u-0.28,u+0.28,-13.0,-12.65,0,EAVE,mat='wall')
    for h in (3.4,6.7,10.0): s.box(-1.6,1.6,12.7,13.9,h,h+0.14,mat='accent')
    s.rail(((-1.6,13.85),(1.6,13.85)),10.14,11.0,n=6)

    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 13.2m/total 13.9m from nomination form + photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
