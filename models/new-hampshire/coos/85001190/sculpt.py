#!/usr/bin/env python3
"""Weeks Estate (85001190), NH 3, Lancaster, Coos County NH.
Evidence read/viewed: NPS nomination Section 7 text + Photos PDF (cache-coos-1). Weeks Estate lodge 1912: rectangular ~48x88ft 2-story, clipped-gable red terra-cotta tile roof exposed rafter feet, stucco walls half-timber gable decoration, large fieldstone chimneys east+west ends, fieldstone terrace retaining walls, symmetrical south front central stone-column portico+balustraded deck, picture windows in half-timber enframements with undulating eaves, west 2-story porch stone+wood columns, north irregular fenestration + central 3-window bank, east 1-story wing/porch with deck. South front photo viewed (snow). Tower/garage/cottage are separate complex buildings, not modelled.
MATCH: Chosen f480af94 'Summit Lodge' dist26.7m area400.6, 26.2x15.2m = nomination 88x48ft (26.8x14.6m) exact-size + lodge name convergence on Mt Prospect summit; score low only from point offset. REJECT f7e4cfe7 144.5m2 SE ancillary. Confident identity, distance flagged. Anchor = footprint ring vertex-mean, never NRHP point [-71.57033022899998, 44.45146818200004].
Frame: u width 26.5m at 9deg, v depth 15.2m. Heights eave 7.0m/total 10.2m from nomination form/photo proportion (Overture height None not used as total).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="85001190"; NAME="Weeks Estate"; GERS="f480af94-5bdf-4796-9624-8ac4eeaddd0b"
ANG=9; EAVE=7.0; TOTAL=10.2; W=26.5; D=15.2
WALL=[0.88, 0.84, 0.76, 1]; ROOF=[0.62, 0.3, 0.22, 1]; ACCENT=[0.42, 0.38, 0.34, 1]; TEXTURE="stucco"
ANCHOR=(-71.570815325,44.451612275)
FOOTPRINTS=[
 {'gersId': 'f480af94-5bdf-4796-9624-8ac4eeaddd0b', 'version': 1, 'outline': [[-71.5709952, 44.4516615], [-71.5709597, 44.4515262], [-71.5706347, 44.4515636], [-71.5706717, 44.4516978], [-71.5709952, 44.4516615]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000128b732f8be451c060ae450bd039464060b58d9a8ae451c0c2244b9ccb3946409e9d674785e451c0320807d6cc3946402d1098e285e451c06b56c73bd1394640128b732f8be451c060ae450bd0394640",-71.570815325,44.451612275)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-13.3,13.3,-7.6,7.6,0,7.0)  # lodge main block
    s.roof_hip(-13.3,13.3,-7.6,7.6,7.0,10.2,4.2,over=0.55)  # clipped gable approx
    s.walls(-13.3,-10.2,-7.6,7.6,0,6.4)  # west 2-story porch zone
    s.walls(10.4,13.3,2.0,7.6,0,3.4)  # east 1-story wing/deck zone
    s.walls(-2.2,2.2,-9.3,-7.6,0,3.6,mat='accent')  # central stone portico
    s.box(-2.7,2.7,-9.7,-7.4,3.6,3.95,mat='trim')  # portico deck

    s.win(((-2.2,-9.3),(2.2,-9.3)),0.5,1.5,0.2,3.0,'door')
    for u in (-7.5,7.5):  # south picture windows + lower windows
        s.win(((u-2.2,-7.6),(u+2.2,-7.6)),0.5,3.4,4.1,6.4,'rect')
        for du in (-1.6,1.6): s.win(((u+du-0.7,-7.6),(u+du+0.7,-7.6)),0.5,1.05,1.1,2.8,'rect')
    s.win(((-1.8,-7.6),(1.8,-7.6)),0.5,2.6,4.3,6.5,'door')  # balcony door bank
    for u in (-9,-6,-1.8,0,1.8,6,9): s.win(((u-0.9,7.6),(u+0.9,7.6)),0.5,1.3,1.2,3.0,'rect')  # north irregular
    for u in (-7.5,0,7.5): s.win(((u-1.9,7.6),(u+1.9,7.6)),0.5,3.0,4.2,6.4,'rect')
    for v in (-4.5,4.5):  # end French doors/windows beside chimneys
        s.win(((-13.3,v-1),(-13.3,v+1)),0.5,1.4,3.9,6.3,'door')
        s.win(((13.3,v+1),(13.3,v-1)),0.5,1.3,4.0,6.2,'rect')

    s.chimney(-13.0,0,0,11.0,w=1.7,mat='accent'); s.chimney(13.0,0,0,11.0,w=1.7,mat='accent')  # fieldstone end chimneys
    s.band(-13.3,13.3,-7.6,7.6,0,1.15,mat='accent',off=0.09)  # terrace/fieldstone base
    for u in (-9.7,-5.3,5.3,9.7): s.box(u-0.18,u+0.18,-7.85,-7.55,3.8,6.7,mat='accent')  # half-timber enframement uprights
    s.box(-9.9,-5.1,-7.85,-7.55,6.55,6.85,mat='accent'); s.box(5.1,9.9,-7.85,-7.55,6.55,6.85,mat='accent')
    s.rail(((-2.7,-9.65),(2.7,-9.65)),3.95,4.75,n=9)  # balustraded deck
    for v in (-7.0,-2.4,2.4,7.0): s.column(-13.1,v,0,3.4,0.28,mat='accent')  # west porch stone columns
    s.steps(((-2.2,-9.3),(2.2,-9.3)),0.5,w=2.4,top=0.7,n=4)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.0m/total 10.2m from nomination + photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
