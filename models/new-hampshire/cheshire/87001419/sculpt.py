#!/usr/bin/env python3
"""Winchester Town Hall (87001419), Main St., Winchester.
Evidence read/viewed: NPS Section 7 (detailed) + Photos 1-2 (NE gable+tower, NW facade). Brick Gothic Revival town hall: tall 1.5-story main block, gabled NE end with brick parapet/chimney, hipped SW end with small louvered gable, slate roof, high brick basement, stone watertable; 4-story octagonal tower at north corner, stone 4th story with paired trefoil openings, crenelated brick parapet, Tudor-arch entry. Long NW/SE facades 7 bays, shallow buttresses, tall leaded double windows; NE gable tall central 3-level window.
MATCH: CONFIDENT: 94bc415a score60.9 dist4.1m area413.0m2 name 'Winchester Town Hall' exact; next candidate Conant Library 34.3m rejected as separate building.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 45deg from east.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="87001419"; NAME='Winchester Town Hall'; GERS="94bc415a-fb37-43a9-8458-8423b4de0e57"
ANG=45; EAVE=8.0; TOTAL=11.0
WALL=[0.55, 0.32, 0.26, 1]; ROOF=[0.25, 0.26, 0.3, 1]; ACCENT=[0.8, 0.78, 0.72, 1]; TEXTURE="brick"
ANCHOR=(-72.38344411666667, 42.77289291666667)
FOOTPRINTS=[
 {'gersId': '94bc415a-fb37-43a9-8458-8423b4de0e57', 'version': 3, 'outline': [[-72.3834609, 42.7729607], [-72.3834799, 42.7729395], [-72.3834749, 42.7729202], [-72.3834618, 42.7729133], [-72.3836368, 42.7727325], [-72.3835002, 42.7726612], [-72.3832927, 42.7728756], [-72.3833384, 42.7728993], [-72.3833948, 42.7729284], [-72.3834, 42.7729555], [-72.3834281, 42.7729681], [-72.3834609, 42.7729607]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000c000000dd32969f8a1852c0f0cb4f60f0624540184b47ef8a1852c0af2479aeef6245408f954eda8a1852c07ab5920cef624540fb905ca38a1852c05c12b1d2ee624540b2625d818d1852c0350708e6e86245409b406c448b1852c0ae71ec8fe6624540ead21ade871852c02df07096ed62454043d3c89d881852c0f74c405dee62454037dd578a891852c026135c51ef624540545227a0891852c0b5e1b034f0624540847703168a1852c0f62c639ef0624540dd32969f8a1852c0f0cb4f60f0624540",-72.38344411666667,42.77289291666667)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)

    s.walls(-22.0,5.0,-13.0,1.0,0,8.0); s.roof_gable(-22.0,5.0,-13.0,1.0,8.0,11.0,axis='u',over=0.35)
    s.prism([(4.0+3.3*__import__('math').cos(__import__('math').radians(22.5+45*k)),3.4+3.3*__import__('math').sin(__import__('math').radians(22.5+45*k))) for k in range(8)],0,12.6,mat='wall',cap='roof')

    NW=((-22.0,1.0),(5.0,1.0)); SE=((5.0,-13.0),(-22.0,-13.0)); NE=((5.0,1.0),(5.0,-13.0)); SW=((-22.0,-13.0),(-22.0,1.0))
    for k in range(7):
        t=(k+0.5)/7
        if k>0: s.win(NW,t,1.9,2.2,7.2,'gothic')
        if k>0: s.win(SE,t,1.9,2.2,7.2,'gothic')
        s.win(NW,t,1.4,0.5,1.7); s.win(SE,t,1.4,0.5,1.7)
    s.win(NE,0.5,2.6,2.0,8.6,'gothic'); s.win(NE,0.82,1.6,2.2,6.4,'gothic')
    s.win(NE,0.18,1.1,0.15,2.6,'door')
    for t in (0.25,0.5,0.75): s.win(SW,t,1.3,2.4,6.2,'gothic'); s.win(SW,t,1.1,0.5,1.7)
    # tower entry (north, +v face approx) + windows + trefoil top story
    Tf=((1.2,6.35),(6.8,6.35))
    s.win(Tf,0.5,1.5,0.15,3.1,'gothic'); s.win(Tf,0.5,1.7,4.2,6.6,'gothic'); s.win(Tf,0.5,1.5,7.4,9.6,'gothic')
    for t in (0.3,0.7): s.win(Tf,t,0.75,10.6,12.2,'gothic')
    s.steps(Tf,0.5,w=2.6,top=0.5,n=3)

    s.band(-22.0,5.0,-13.0,1.0,1.85,2.1,mat='trim',off=0.08)
    s.band(-22.0,5.0,-13.0,1.0,7.55,8.0,mat='trim',off=0.1)
    for k in range(6):
        u=-22.0+27.0*(k+1)/7
        s.box(u-0.28,u+0.28,0.95,1.35,2.1,7.5,mat='wall'); s.box(u-0.28,u+0.28,-13.35,-12.95,2.1,7.5,mat='wall')
    s.chimney(4.6,-10.5,9.5,12.3,0.9,mat='wall')
    # crenellations on tower parapet
    import math as _m
    for k in range(8):
        a=_m.radians(45*k); u=4.0+3.15*_m.cos(a); v=3.4+3.15*_m.sin(a)
        s.box(u-0.55,u+0.55,v-0.3,v+0.3,12.6,13.7,mat='wall')
    s.band(-22.0,5.0,-13.0,1.0,0,0.6,mat='accent',off=0.05)

    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.0m/total 11.0m from nomination form + photo proportion; Overture height not relied on.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
